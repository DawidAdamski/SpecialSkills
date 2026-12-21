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


def main() -> int:
    failed = 0
    for language, (name, clean, broken, sloppy) in CASES.items():
        code, output = run_check(name, clean)
        if code == 2:
            print(f"SKIPPED  {language}: compiler not installed")
            continue
        results = [("clean code passes", code == 0, output)]
        code, output = run_check(name, broken)
        results.append(("syntax error fails", code == 1, output))
        code, output = run_check(name, sloppy)
        results.append(("lint problem fails", code == 1, output))
        if code != 1 and "\nSKIP " in output:
            results.pop()
            print(f"SKIPPED  {language}: lint tool not installed")
        for label, passed, output in results:
            print(f"{'ok' if passed else 'NOT OK':<8} {language}: {label}")
            if not passed:
                failed += 1
                print(output)
    print(f"{failed} failure(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
