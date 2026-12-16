#!/usr/bin/env python3
"""Trigger evals: does the right skill get picked for a request?

For each case in evals/triggers.<edition>.json the script shows a model the name and
description of every skill (the same metadata an agent sees before loading a skill)
and asks which one skill, if any, it would load. It then compares the answer with the
expected skill and prints per-skill recall, false triggers and an overall score.

This approximates skill routing; real clients may route differently.

Usage:
  ANTHROPIC_API_KEY=... python evals/run_triggers.py --edition en
  python evals/run_triggers.py --edition pl --model claude-sonnet-5-5 --limit 20
  python evals/run_triggers.py --edition en --dry-run      # no API calls, checks the plumbing
  python evals/run_triggers.py --edition en --export-input run/en_input.md   # write the router input for an external model
  python evals/run_triggers.py --edition en --answers run/en_answers.json    # score answers produced elsewhere

Exit code 1 if overall accuracy is below --min-accuracy (default 0.0, i.e. report only).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API_URL = "https://api.anthropic.com/v1/messages"
FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)

ROUTER_PROMPT = """You are deciding which skill to load before answering a user request.
Here are the available skills, each with its name and description:

{catalog}

User request:
<request>
{request}
</request>

Reply with exactly one line: the name of the single skill you would load, or "none" if no skill fits."""


def load_skills(edition: str) -> dict[str, str]:
    base = ROOT if edition == "en" else ROOT / "pl"
    skills = {}
    for d in sorted(p for p in base.iterdir() if (p / "SKILL.md").is_file()):
        m = FRONTMATTER.match((d / "SKILL.md").read_text(encoding="utf-8"))
        fields = dict(
            line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
        ) if m else {}
        skills[d.name] = fields.get("description", "").strip()
    return skills


def ask_model(prompt: str, model: str, api_key: str) -> str:
    body = json.dumps({
        "model": model,
        "max_tokens": 20,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(API_URL, data=body, headers={
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    })
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp)
            return "".join(b.get("text", "") for b in data.get("content", [])).strip()
        except Exception as exc:  # retry transient errors
            if attempt == 2:
                raise
            print(f"  retry after error: {exc}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    return ""


def dry_run_router(request: str, skills: dict[str, str]) -> str:
    """Offline stand-in: picks the skill whose trigger phrases share the most words with the request."""
    words = set(re.findall(r"\w+", request.lower()))
    best, best_score = "none", 0
    for name, desc in skills.items():
        phrases = " ".join(re.findall(r'"([^"]+)"', desc)).lower()
        score = len(words & set(re.findall(r"\w+", phrases)))
        if score > best_score:
            best, best_score = name, score
    return best if best_score >= 2 else "none"


def normalise(answer: str, names: set[str]) -> str:
    token = answer.strip().strip("`'\".").split()[0].lower() if answer.strip() else "none"
    return token if token in names or token == "none" else f"?{token}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--edition", choices=["en", "pl"], default="en")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit", type=int, default=0, help="run only the first N cases")
    ap.add_argument("--dry-run", action="store_true", help="use an offline keyword router instead of the API")
    ap.add_argument("--min-accuracy", type=float, default=0.0)
    ap.add_argument("--answers", help="JSON list of skill names (one per case, same order) produced elsewhere; no API calls")
    ap.add_argument("--export-input", help="write the skill catalog and the unlabelled requests to this file and exit")
    ap.add_argument("--label", default="", help="name of the router shown in the report (with --answers)")
    args = ap.parse_args()

    skills = load_skills(args.edition)
    names = set(skills)
    cases = json.loads((ROOT / "evals" / f"triggers.{args.edition}.json").read_text(encoding="utf-8"))
    if args.limit:
        cases = cases[: args.limit]

    unknown = {c["expected"] for c in cases} - names - {"none"}
    if unknown:
        print(f"Cases expect unknown skills: {sorted(unknown)}", file=sys.stderr)
        return 2

    catalog = "\n".join(f"- {n}: {d}" for n, d in skills.items())
    if args.export_input:
        lines = ["# Skill catalog", "", catalog, "", "# Requests", ""]
        lines += [f"{i}. {c['prompt']}" for i, c in enumerate(cases, 1)]
        Path(args.export_input).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Wrote {len(cases)} requests to {args.export_input}")
        return 0
    answers = None
    if args.answers:
        answers = json.loads(Path(args.answers).read_text(encoding="utf-8"))
        if len(answers) != len(cases):
            print(f"Expected {len(cases)} answers, got {len(answers)}", file=sys.stderr)
            return 2

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not args.dry_run and answers is None and not api_key:
        print("Set ANTHROPIC_API_KEY or use --dry-run.", file=sys.stderr)
        return 2

    hits, expected_count, picked = Counter(), Counter(), Counter()
    misses = []
    for i, case in enumerate(cases, 1):
        if answers is not None:
            answer = str(answers[i - 1])
        elif args.dry_run:
            answer = dry_run_router(case["prompt"], skills)
        else:
            answer = ask_model(ROUTER_PROMPT.format(catalog=catalog, request=case["prompt"]), args.model, api_key)
        got = normalise(answer, names)
        exp = case["expected"]
        expected_count[exp] += 1
        picked[got] += 1
        if got == exp:
            hits[exp] += 1
        else:
            misses.append((exp, got, case["prompt"]))
        print(f"[{i}/{len(cases)}] {'ok  ' if got == exp else 'MISS'} expected={exp} got={got}", file=sys.stderr)

    total = len(cases)
    correct = sum(hits.values())
    print(f"\nEdition: {args.edition} | model: {args.label or 'external answers' if answers is not None else ('dry-run' if args.dry_run else args.model)} | cases: {total}")
    print(f"Accuracy: {correct}/{total} = {correct / total:.0%}\n")
    print(f"{'skill':28} {'recall':>8} {'false triggers':>15}")
    for name in sorted(names | {"none"}):
        if not expected_count[name] and not picked[name]:
            continue
        false_triggers = picked[name] - hits[name]
        recall = f"{hits[name]}/{expected_count[name]}" if expected_count[name] else "-"
        print(f"{name:28} {recall:>8} {false_triggers:>15}")
    if misses:
        print("\nMisses:")
        for exp, got, prompt in misses:
            print(f"- expected {exp}, got {got}: {prompt}")
    return 0 if correct / total >= args.min_accuracy else 1


if __name__ == "__main__":
    sys.exit(main())
