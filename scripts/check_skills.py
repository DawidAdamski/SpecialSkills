#!/usr/bin/env python3
"""Repository checks that the official `agentskills validate` does not cover.

Checks, for the English edition (repo root) and the Polish edition (pl/):
  - frontmatter has name, description and license, and name equals the folder name
  - description is at most 1024 characters and has "use when" and "do not use" parts
  - every `skill-name` in backticks that looks like a skill reference points to an existing skill
  - no trigger phrase is repeated across skills within one edition
  - both editions contain the same set of skills
Exit code 1 if any check fails.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDITIONS = {
    "en": {"dir": ROOT, "use": "Use when", "dont": "Do not use"},
    "pl": {"dir": ROOT / "pl", "use": "Użyj przy", "dont": "Nie używaj"},
}
FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)
REF = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`|\(([a-z0-9]+(?:-[a-z0-9]+)+)\)")


def skill_dirs(base: Path) -> list[Path]:
    return sorted(p for p in base.iterdir() if (p / "SKILL.md").is_file())


def parse_frontmatter(text: str) -> dict[str, str]:
    m = FRONTMATTER.match(text)
    if not m:
        return {}
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def check_edition(code: str, cfg: dict) -> tuple[list[str], set[str]]:
    errors: list[str] = []
    dirs = skill_dirs(cfg["dir"])
    names = {d.name for d in dirs}
    phrases: dict[str, list[str]] = defaultdict(list)

    for d in dirs:
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        where = f"[{code}] {d.name}"
        for key in ("name", "description", "license"):
            if key not in fm:
                errors.append(f"{where}: missing frontmatter field '{key}'")
        if fm.get("name") != d.name:
            errors.append(f"{where}: name '{fm.get('name')}' does not match folder")
        desc = fm.get("description", "")
        if len(desc) > 1024:
            errors.append(f"{where}: description has {len(desc)} characters (max 1024)")
        if cfg["use"] not in desc:
            errors.append(f"{where}: description lacks '{cfg['use']}'")
        if cfg["dont"] not in desc:
            errors.append(f"{where}: description lacks '{cfg['dont']}'")
        use_part = desc.split(cfg["use"], 1)[-1].split(cfg["dont"], 1)[0]
        for phrase in re.findall(r'"([^"]+)"', use_part):
            phrases[phrase.lower()].append(d.name)
        for ref in {a or b for a, b in REF.findall(text)}:
            looks_like_skill = ref.startswith("chain-") or any(
                ref == n or ref.split("-")[0] == n.split("-")[0] for n in names
            )
            if looks_like_skill and ref not in names:
                errors.append(f"{where}: reference to unknown skill `{ref}`")

    for phrase, owners in phrases.items():
        if len(owners) > 1:
            errors.append(f"[{code}] trigger phrase \"{phrase}\" used by: {', '.join(owners)}")
    return errors, names


def main() -> int:
    all_errors: list[str] = []
    sets = {}
    for code, cfg in EDITIONS.items():
        errors, names = check_edition(code, cfg)
        all_errors += errors
        sets[code] = names
    only_en = sets["en"] - sets["pl"]
    only_pl = sets["pl"] - sets["en"]
    if only_en:
        all_errors.append(f"skills missing in pl/: {', '.join(sorted(only_en))}")
    if only_pl:
        all_errors.append(f"skills missing in English edition: {', '.join(sorted(only_pl))}")

    for script in ROOT.glob("*/scripts/*.py"):
        twin = ROOT / "pl" / script.relative_to(ROOT)
        if not twin.is_file() or twin.read_bytes() != script.read_bytes():
            all_errors.append(f"script differs between editions: {script.relative_to(ROOT)}")

    for e in all_errors:
        print(f"ERROR {e}")
    print(f"Checked {len(sets['en'])} English and {len(sets['pl'])} Polish skills: "
          f"{'OK' if not all_errors else f'{len(all_errors)} error(s)'}")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
