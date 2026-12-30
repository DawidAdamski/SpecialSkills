#!/usr/bin/env python3
"""Smoke test for bug-history-guardrails/scripts/backtest.py.

Builds a small git repository with known bugs and compares every verdict.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parent.parent
    / "bug-history-guardrails" / "scripts" / "backtest.py"
)
IDENTITY = ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
# Fails with exit code 1 when a file holds the word.
GREP = "! grep -n {word} {{files}}"


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *IDENTITY, *args],
                          check=True, capture_output=True, text=True)
    return done.stdout.strip()


def commit(repo: Path, name: str, text: str) -> str:
    (repo / name).write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", f"change {name}")
    return git(repo, "rev-parse", "HEAD")


def run(repo: Path, ledger: dict, *options: str) -> tuple[int, str]:
    path = repo.parent / "ledger.json"
    path.write_text(json.dumps(ledger), encoding="utf-8")
    done = subprocess.run([sys.executable, str(SCRIPT), str(path), "--repo", str(repo), *options],
                          capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def main() -> int:
    failures = 0

    def expect(label: str, ok: bool, output: str) -> None:
        nonlocal failures
        failures += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {label}")
        if not ok:
            print(output)

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo with space"
        repo.mkdir()
        git(repo, "init", "-q")
        commit(repo, "it's a.txt", "float\n")
        fix_a = commit(repo, "it's a.txt", "decimal\n")
        commit(repo, "b.txt", "float\nlegacy\n")
        fix_b = commit(repo, "b.txt", "decimal\nlegacy\n")
        commit(repo, "d.txt", "half\nhalf\n")
        fix_d = commit(repo, "d.txt", "half\nwhole\n")
        new_file = commit(repo, "c.txt", "new\n")
        commit(repo, "b.txt", "decimal\nlegacy\nmore\n")
        (repo / "draft.txt").write_text("not committed\n", encoding="utf-8")
        status = git(repo, "status", "--porcelain")

        checks = {
            "no-float": GREP.format(word="float"),
            "no-legacy": GREP.format(word="legacy"),
            "no-half": GREP.format(word="half"),
            "blind": "true",
            "broken": "no-such-tool {files}",
            "slow": "sleep 20; true",
            "own-code": {"run": "grep -q float {files} && exit 7 || exit 0", "fail_codes": [7]},
            "reads-repo": "test -f {repo}/draft.txt || exit 3; ! grep -n float {files}",
        }
        cases = [
            ("a", fix_a, "no-float", "CAUGHT"),
            ("b-noisy", fix_b, "no-legacy", "NOISY"),
            ("d-partly", fix_d, "no-half", "FEWER"),
            ("a-blind", fix_a, "blind", "MISSED"),
            ("a-broken", fix_a, "broken", "ERROR"),
            ("a-slow", fix_a, "slow", "ERROR"),
            ("a-code", fix_a, "own-code", "CAUGHT"),
            ("a-repo", fix_a, "reads-repo", "CAUGHT"),
            ("c-added", new_file, "no-float", "ERROR"),
            ("race", fix_b, None, "NONE"),
        ]
        bugs = [{"id": i, "fix": f, "check": c} for i, f, c, _ in cases]
        code, out = run(repo, {"checks": checks, "bugs": bugs}, "--timeout", "1")
        lines = {line.split()[1]: line.split()[0] for line in out.splitlines()[: len(cases)]}
        for bug_id, _, _, verdict in cases:
            expect(f"{bug_id} is {verdict}", lines.get(bug_id) == verdict, out)
        expect("NOISY shows the output before and after", "(1 -> 1 lines of output)" in out, out)
        expect("total counts every bug", "3 of 10 (30%)" in out, out)
        expect("exit code 1 when a check misses its bug", code == 1, out)

        good = {"no-float": checks["no-float"]}
        ledger = {"checks": good, "bugs": [
            {"id": "a", "fix": fix_a, "check": "no-float"},
            {"id": "b", "fix": fix_b, "holdout": True}]}
        code, out = run(repo, ledger, "--sample", "10")
        expect("holdout bug is caught by another bug's check", "holdout bugs:" in out and "1 of 1" in out, out)
        expect("no false alarm on recent commits", "no-float: fired on 0 of 2" in out, out)
        expect("exit code 0", code == 0, out)

        ledger["checks"] = {**good, "no-legacy": checks["no-legacy"]}
        _, out = run(repo, ledger, "--sample", "10")
        expect("false alarm is reported", "no-legacy: fired on 1 of 2" in out, out)

        ledger["setup"] = "exit 1"
        code, out = run(repo, ledger)
        expect("failed setup is ERROR", out.startswith("ERROR") and code == 1, out)

        for label, bad in (
            ("unknown commit", {"checks": good, "bugs": [{"id": "x", "fix": "nope", "check": "no-float"}]}),
            ("unknown check", {"checks": good, "bugs": [{"id": "x", "fix": fix_a, "check": "typo"}]}),
            ("empty ledger", {"checks": good, "bugs": []}),
        ):
            code, out = run(repo, bad)
            expect(f"{label} gives exit code 2", code == 2 and "Traceback" not in out, out)
        expect("repository is unchanged", git(repo, "status", "--porcelain") == status, status)

    print(f"{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
