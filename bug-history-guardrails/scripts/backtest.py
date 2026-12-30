#!/usr/bin/env python3
"""Measure which past bugs a set of checks would have caught.

For each bug in the ledger, the check runs on the commit before the fix and on
the fix itself. The bug counts as CAUGHT only if the check fails before the fix
and passes after it. Work happens in a temporary clone, so the repository and
its working tree are not changed.

The ledger's commands and the project's old code are executed. Run this only on
a repository and a ledger that you trust.

Exit code: 0 every assigned check catches its bug, 1 some do not, 2 bad input.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import signal
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

CAUGHT, FEWER, MISSED, NOISY, ERROR, NONE = "CAUGHT", "FEWER", "MISSED", "NOISY", "ERROR", "NONE"


class LedgerError(Exception):
    """The ledger or the repository cannot be used."""


@dataclass
class Check:
    name: str
    run: str
    fail_codes: tuple[int, ...]


@dataclass
class Outcome:
    state: str  # "pass", "fail" or "error"
    detail: str
    lines: int = 0  # non-empty lines of output when the check fails


class Sandbox:
    """A temporary clone in which old commits are checked out."""

    def __init__(self, repo: Path, clone: Path, setup: str | None, timeout: int):
        self.repo, self.clone = repo, clone
        self.setup, self.timeout = setup, timeout
        git(repo, "clone", "--quiet", "--shared", "--no-checkout", str(repo), str(clone))

    def run(self, check: Check, commit: str, files: list[str]) -> Outcome:
        git(self.clone, "checkout", "--quiet", "--force", "--detach", commit)
        git(self.clone, "clean", "-ffdq")
        if self.setup:
            code, output = self._shell(self.setup, files)
            if code != 0:
                return Outcome("error", f"setup failed: {last_line(output)}")
        code, output = self._shell(check.run, files)
        if code == 0:
            return Outcome("pass", "")
        if code in check.fail_codes:
            lines = sum(1 for line in output.splitlines() if line.strip())
            return Outcome("fail", first_line(output), lines)
        return Outcome("error", f"exit code {code}: {last_line(output)}")

    def _shell(self, template: str, files: list[str]) -> tuple[int | str, str]:
        command = template.replace("{repo}", shlex.quote(str(self.repo)))
        command = command.replace("{files}", " ".join(shlex.quote(f"./{f}") for f in files))
        process = subprocess.Popen(
            command, shell=True, cwd=self.clone, start_new_session=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL, text=True, errors="replace",
        )
        try:
            output, _ = process.communicate(timeout=self.timeout)
        except subprocess.TimeoutExpired:
            # The shell's children keep the pipe open, so stop the whole group.
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate()
            return "timeout", f"no result after {self.timeout} s"
        return process.returncode, output


def git(repo: Path, *args: str) -> str:
    env = {**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"}
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True,
        errors="replace", env=env,
    )
    if done.returncode != 0:
        raise LedgerError(f"git {args[0]}: {last_line(done.stderr)}")
    return done.stdout


def first_line(text: str) -> str:
    return next((line.strip() for line in text.splitlines() if line.strip()), "")[:160]


def last_line(text: str) -> str:
    return first_line("\n".join(reversed(text.splitlines())))


def resolve(repo: Path, ref: str) -> str:
    if ref.startswith("-"):
        raise LedgerError(f"not a commit: {ref}")
    try:
        return git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}").strip()
    except LedgerError:
        raise LedgerError(f"commit not found: {ref}") from None


def changed_files(repo: Path, before: str, after: str) -> list[str]:
    """Files that exist on both sides of the change."""
    names = git(repo, "diff", "--name-only", "--no-renames", "--diff-filter=M", "-z", before, after)
    return [n for n in names.split("\0") if n]


def load_ledger(path: Path) -> tuple[dict[str, Check], list[dict], str | None]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        checks = {}
        for name, value in data["checks"].items():
            spec = {"run": value} if isinstance(value, str) else value
            checks[name] = Check(name, spec["run"], tuple(spec.get("fail_codes", [1])))
        bugs = data["bugs"]
        for bug in bugs:
            bug["id"], bug["fix"]  # both are required
            if bug.get("check") and bug["check"] not in checks:
                raise LedgerError(f"bug {bug['id']}: unknown check '{bug['check']}'")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise LedgerError(f"cannot read ledger {path}: {exc!r}") from exc
    if not bugs:
        raise LedgerError("the ledger has no bugs")
    if len({b["id"] for b in bugs}) != len(bugs):
        raise LedgerError("bug ids repeat")
    return checks, bugs, data.get("setup")


def judge(box: Sandbox, check: Check, bug: dict) -> tuple[str, str]:
    """Run one check before and after the fix of one bug."""
    fix = resolve(box.repo, bug["fix"])
    bad = resolve(box.repo, bug.get("bad") or fix + "^")
    files = changed_files(box.repo, bad, fix)
    if "{files}" in check.run and not files:
        return ERROR, "the fix changes no existing file; write the command without {files}"
    before, after = box.run(check, bad, files), box.run(check, fix, files)
    for label, outcome in (("before", before), ("after", after)):
        if outcome.state == "error":
            return ERROR, f"{label} the fix: {outcome.detail}"
    if after.state == "fail":
        counts = f"{before.lines} -> {after.lines} lines of output"
        verdict = FEWER if after.lines < before.lines else NOISY
        return verdict, f"still fails after the fix ({counts}): {after.detail}"
    if before.state == "pass":
        return MISSED, "passes on the buggy commit"
    return CAUGHT, before.detail


def judge_bug(box: Sandbox, checks: dict[str, Check], bug: dict) -> tuple[str, str, str]:
    """Return verdict, check name and detail. A holdout bug is tried on every check."""
    if not bug.get("holdout"):
        name = bug.get("check")
        if not name:
            return NONE, "-", bug.get("reason", "no reason given")
        verdict, detail = judge(box, checks[name], bug)
        return verdict, name, detail
    problems = []
    for name, check in checks.items():
        verdict, detail = judge(box, check, bug)
        if verdict == CAUGHT:
            return CAUGHT, name, detail
        if verdict != MISSED:
            problems.append((verdict, name, detail))
    problems.sort(key=lambda p: p[0] != FEWER)  # the most useful one to read
    return problems[0] if problems else (MISSED, "-", "no check fires")


def share(part: int, whole: int) -> str:
    return f"{part} of {whole} ({100 * part / whole:.0f}%)" if whole else "0 of 0"


def report_bugs(box: Sandbox, checks: dict[str, Check], bugs: list[dict]) -> bool:
    """Print one line for each bug and the totals. Return True if a check failed its bug."""
    caught = {False: 0, True: 0}
    total = {False: 0, True: 0}
    broken = False
    for bug in bugs:
        holdout = bool(bug.get("holdout"))
        verdict, name, detail = judge_bug(box, checks, bug)
        total[holdout] += 1
        caught[holdout] += verdict == CAUGHT
        broken |= not holdout and verdict in (FEWER, MISSED, NOISY, ERROR)
        label = f"{bug['id']} (holdout)" if holdout else bug["id"]
        print(f"{verdict:<7} {label}  [{name}]  {detail}", flush=True)
    print(f"\nCaught, bugs the checks were written from: {share(caught[False], total[False])}")
    if total[True]:
        print(f"Caught, holdout bugs:                      {share(caught[True], total[True])}")
    return broken


def report_noise(box: Sandbox, checks: dict[str, Check], bugs: list[dict], count: int) -> None:
    """Run every check on recent commits that are not bug fixes in the ledger."""
    skip = set()
    for bug in bugs:
        fix = resolve(box.repo, bug["fix"])
        skip |= {fix, resolve(box.repo, bug.get("bad") or fix + "^")}
    log = git(box.repo, "rev-list", "--no-merges", "--min-parents=1", f"-n{count + len(skip)}", "HEAD")
    commits = [c for c in log.split() if c not in skip][:count]
    print("\nRecent commits (each hit is a possible false alarm, read it):")
    for name, check in checks.items():
        ran, hits, errors = 0, [], 0
        for commit in commits:
            files = changed_files(box.repo, commit + "^", commit)
            if "{files}" in check.run and not files:
                continue
            outcome = box.run(check, commit, files)
            errors += outcome.state == "error"
            ran += outcome.state != "error"
            if outcome.state == "fail":
                hits.append(f"  {commit[:10]}  {outcome.detail}")
        note = f", {errors} could not run" if errors else ""
        print(f"{name}: fired on {share(len(hits), ran)}{note}")
        print("\n".join(hits) + "\n" if hits else "", end="")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("ledger", type=Path, help="JSON file with the checks and the bugs")
    parser.add_argument("--repo", type=Path, default=Path("."), help="git repository (default: .)")
    parser.add_argument("--sample", type=int, default=0, metavar="N",
                        help="also run every check on the last N other commits")
    parser.add_argument("--timeout", type=int, default=300, metavar="S",
                        help="seconds for one command (default: 300)")
    args = parser.parse_args()
    try:
        checks, bugs, setup = load_ledger(args.ledger)
        repo = Path(git(args.repo, "rev-parse", "--show-toplevel").strip())
        with tempfile.TemporaryDirectory(prefix="backtest-") as tmp:
            box = Sandbox(repo, Path(tmp) / "clone", setup, args.timeout)
            broken = report_bugs(box, checks, bugs)
            if args.sample > 0:
                report_noise(box, checks, bugs, args.sample)
    except LedgerError as exc:
        print(f"backtest: {exc}", file=sys.stderr)
        return 2
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
