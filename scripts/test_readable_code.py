#!/usr/bin/env python3
"""Smoke test for readable-code/scripts/check.py.

For each language: clean code must not FAIL, a syntax error must FAIL,
and code with a style or lint problem must FAIL.
A language whose compiler is not installed is reported as SKIPPED.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

CHECK = (
    Path(__file__).resolve().parent.parent / "readable-code" / "scripts" / "check.py"
)

# language: (file name, clean code, syntax error, lint problem)
CASES = {
    "python": (
        "add.py",
        ("def add(a: int, b: int) -> int:\n    return a + b\n"),
        ("def add(a, b)\n    return a + b\n"),
        ("import os\n\n\ndef add(a, b):\n    return a + b\n"),
    ),
    "go": (
        "add.go",
        (
            "package main\n"
            "\n"
            "func add(a, b int) int {\n"
            "\treturn a + b\n"
            "}\n"
            "\n"
            "func main() {\n"
            "\tprintln(add(1, 2))\n"
            "}\n"
        ),
        ("package main\n\nfunc main() {\n"),
        ("package main\n\nfunc main() {\n  println(1)\n}\n"),
    ),
    "rust": (
        "add.rs",
        ("pub fn add(a: i32, b: i32) -> i32 {\n    a + b\n}\n"),
        ("pub fn add(a: i32 -> i32 {\n    a\n}\n"),
        ("pub fn add(a: i32, b: i32) -> i32 {\n    let unused = 1;\n    a + b\n}\n"),
    ),
    "c": (
        "add.c",
        (
            "/* Return the sum. */\n"
            "int add(int a, int b);\n"
            "\n"
            "int add(int a, int b)\n"
            "{\n"
            "\treturn a + b;\n"
            "}\n"
        ),
        ("int add(int a, int b)\n{\n\treturn a + b\n}\n"),
        ("int add(int a, int b)\n{\n\tint unused;\n\treturn a + b;\n}\n"),
    ),
    "cpp": (
        "add.cpp",
        ("int add(int first, int second)\n{\n    return first + second;\n}\n"),
        ("int add(int first, int second)\n{\n    return first + second\n}\n"),
        (
            "int add(int first, int second)\n"
            "{\n"
            "    int unused = 0;\n"
            "    return first + second;\n"
            "}\n"
        ),
    ),
    "java": (
        "Add.java",
        (
            "final class Add {\n"
            "  private Add() {}\n"
            "\n"
            "  static int add(int a, int b) {\n"
            "    return a + b;\n"
            "  }\n"
            "}\n"
        ),
        (
            "final class Add {\n"
            "  static int add(int a, int b) {\n"
            "    return a + b\n"
            "  }\n"
            "}\n"
        ),
        (
            "import java.util.Date;\n"
            "\n"
            "final class Add {\n"
            "  static int year() {\n"
            "    return new Date().getYear();\n"
            "  }\n"
            "}\n"
        ),
    ),
    "csharp": (
        "Add.cs",
        (
            "namespace Demo;\n"
            "\n"
            "public static class Calculator\n"
            "{\n"
            "    public static int Add(int first, int second) => first + second;\n"
            "}\n"
        ),
        (
            "namespace Demo;\n"
            "\n"
            "public static class Calculator\n"
            "{\n"
            "    public static int Add(int first) => first\n"
            "}\n"
        ),
        (
            "namespace Demo;\n"
            "\n"
            "public static class Calculator\n"
            "{\n"
            "    public static int Add(int first)\n"
            "    {\n"
            "        int unused;\n"
            "        return first;\n"
            "    }\n"
            "}\n"
        ),
    ),
    "lua": (
        "add.lua",
        ("local function add(a, b)\n  return a + b\nend\n\nreturn add\n"),
        ("local function add(a, b)\n  return a +\nend\n"),
        (
            "local function add(a, b)\n"
            "  local unused = 1\n"
            "  return a + b\n"
            "end\n"
            "\n"
            "return add\n"
        ),
    ),
    "typescript": (
        "add.ts",
        ("export function add(a: number, b: number): number {\n  return a + b;\n}\n"),
        ("export function add(a: number, b: number): number {\n  return a + ;\n}\n"),
        ('export function add(a: number): number {\n  return "x";\n}\n'),
    ),
    "javascript": (
        "add.mjs",
        ("export function add(a, b) {\n  return a + b;\n}\n"),
        ("export function add(a, b) {\n  return a + ;\n}\n"),
        ("export function add(a, b) {\n  var sum = a + b;\n  return sum;\n}\n"),
    ),
}


def run_tree(files: dict[str, str], *options: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        for name, code in files.items():
            (Path(tmp) / name).write_text(code)
        done = subprocess.run(
            [sys.executable, str(CHECK), *options, "."],
            cwd=tmp,
            capture_output=True,
            text=True,
            check=False,
        )
    return done.stdout + done.stderr


def regression_cases() -> list[tuple[str, str, str, str]]:
    """Label, output, wanted text and unwanted text for each case."""
    excluded = run_tree(
        {
            "pyproject.toml": '[tool.ruff]\nextend-exclude = ["_version.py"]\n',
            "_version.py": "import os\n",
            "app.py": "VERSION = 1\n",
        }
    )
    strict = run_tree(
        {
            "mypy.ini": "[mypy]\nwarn_unused_ignores = True\n",
            "app.py": "import missing_lib  # type: ignore[import-not-found]\n"
            "\nprint(missing_lib)\n",
        }
    )
    body = "".join(f"    v{number} = {number}\n" for number in range(11))
    calls = "    print(\n" + "        v0,\n" * 60 + "    )\n"
    size = run_tree({"big.py": f"def big() -> None:\n{body}{calls}"})
    imports = "".join(f"import mod{number}\n" for number in range(40))
    long_list = run_tree({"many.py": imports}, "--max-lines", "5")
    return [
        ("ruff exclusions are honoured", excluded, "lint (ruff)", "FAIL  python lint"),
        ("mypy project config is used", strict, "mypy.ini", "FAIL  python types"),
        ("length in lines and locals", size, "11 locals", "PASS  python size"),
        ("truncated output has totals", long_list, "Found 40 errors", "import mod39"),
    ]


def python_regressions() -> int:
    """Project configuration, size limits and truncation."""
    failed = 0
    for label, output, wanted, unwanted in regression_cases():
        if "SKIP " in output and wanted not in output:
            print(f"SKIPPED  python: {label}")
            continue
        passed = wanted in output and unwanted not in output
        print(f"{'ok' if passed else 'NOT OK':<8} python: {label}")
        if not passed:
            failed += 1
            print(output)
    return failed


def run_check(name: str, code: str) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / name
        path.write_text(code)
        done = subprocess.run(
            [sys.executable, str(CHECK), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
    return done.returncode, done.stdout + done.stderr


def check_language(language: str, case: tuple[str, str, str, str]) -> int:
    """Run the three samples of one language. Return the number of failures."""
    name, clean, broken, sloppy = case
    code, output = run_check(name, clean)
    if code == 2:
        print(f"SKIPPED  {language}: compiler not installed")
        return 0
    results = [("clean code passes", code == 0, output)]
    code, output = run_check(name, broken)
    results.append(("syntax error fails", code == 1, output))
    code, output = run_check(name, sloppy)
    if code != 1 and "\nSKIP " in output:
        print(f"SKIPPED  {language}: lint tool not installed")
    else:
        results.append(("lint problem fails", code == 1, output))
    failed = 0
    for label, passed, output in results:
        print(f"{'ok' if passed else 'NOT OK':<8} {language}: {label}")
        if not passed:
            failed += 1
            print(output)
    return failed


def main() -> int:
    failed = sum(check_language(language, case) for language, case in CASES.items())
    failed += python_regressions()
    print(f"{failed} failure(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
