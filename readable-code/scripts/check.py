#!/usr/bin/env python3
"""Syntax, format, lint and readability checks for ten languages.

Usage:
    python check.py [options] PATH [PATH ...]

The script only checks. It never rewrites a source file, but cargo and dotnet
leave their build folders (target/, bin/, obj/) in a project.
It runs the standard tools of each language and reports one line per step:

    PASS  the step ran and found nothing
    FAIL  the step found a problem
    WARN  readability limit exceeded (does not change the exit code)
    SKIP  the tool is not installed, so nothing was checked
    N/A   the project has no configuration for this step

Exit code: 0 = no failures, 1 = at least one FAIL, 2 = no result
(no source files, a syntax check was skipped, or --strict and any SKIP).

Run it inside the project's environment (for example with its virtualenv
active), so that the tools see the project's versions and dependencies.

Warning: cargo, dotnet, eslint, prettier and mypy (through plugins) execute
code from the project. Run this only on code you trust.
"""

from __future__ import annotations

import argparse
import ast
import configparser
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

LANGUAGES = {
    ".py": "python",
    ".go": "go",
    ".rs": "rust",
    ".cpp": "cpp",
    ".cc": "cpp",
    ".cxx": "cpp",
    ".hpp": "cpp",
    ".hh": "cpp",
    ".c": "c",
    ".h": "c",
    ".java": "java",
    ".cs": "csharp",
    ".lua": "lua",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".mts": "typescript",
    ".cts": "typescript",
    ".js": "javascript",
    ".jsx": "javascript",
    ".mjs": "javascript",
    ".cjs": "javascript",
}
IGNORED_DIRS = {
    ".git",
    "node_modules",
    "target",
    "bin",
    "obj",
    "dist",
    "build",
    ".venv",
    "venv",
    "__pycache__",
    "vendor",
}
# Limits follow the Linux kernel coding style: short functions, shallow nesting.
MAX_LINES, MAX_DEPTH, MAX_LOCALS, MAX_COMPLEXITY = 60, 3, 10, 10
MAX_OUTPUT_LINES = 30
# Lines in which a tool says how much it found. They survive truncation.
SUMMARY = re.compile(
    r"^(Found \d+ |\d+ files? would be |✖ \d+ problems?|\d+ warnings? .*generated)"
)
TIMEOUT_S = 600


@dataclass
class Report:
    rows: list[tuple[str, str, str]] = field(default_factory=list)
    max_lines: int = MAX_OUTPUT_LINES  # 0 = print everything

    def add(self, status: str, step: str, detail: str = "") -> None:
        self.rows.append((status, step, detail))
        print(f"{status:<5} {step}")
        if detail:
            lines = detail.strip().splitlines()
            limit = self.max_lines or len(lines)
            for line in lines[:limit]:
                print(f"      {line}")
            if len(lines) > limit:
                print(
                    f"      ... {len(lines) - limit} more of {len(lines)} lines"
                    " (--max-lines 0 prints all)"
                )
                for line in filter(SUMMARY.match, lines[limit:]):
                    print(f"      {line}")

    def run(
        self,
        step: str,
        cmd: list[str],
        cwd: Path | None = None,
        fail: str = "FAIL",
        fail_on_output: bool = False,
    ) -> tuple[bool, str]:
        """Run a tool and record the result. Return (passed, output)."""
        code, out = execute(cmd, cwd)
        passed = code == 0 and not (fail_on_output and out.strip())
        self.add(
            "PASS" if passed else fail,
            step,
            "" if passed else out or f"exit code {code}",
        )
        return passed, out


def execute(cmd: list[str], cwd: Path | None = None) -> tuple[int, str]:
    try:
        done = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=TIMEOUT_S,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {TIMEOUT_S} s"
    except OSError as error:
        return 127, str(error)
    noise = ("Picked up JAVA_TOOL_OPTIONS", "Picked up _JAVA_OPTIONS")
    out = "\n".join(
        line
        for line in (done.stdout + done.stderr).splitlines()
        if not line.startswith(noise)
    )
    return done.returncode, out


def find_up(start: Path, *patterns: str) -> Path | None:
    """Return the first file matching a pattern in start or one of its parents."""
    for folder in [start, *start.parents]:
        for pattern in patterns:
            matches = sorted(folder.glob(pattern))
            if matches:
                return matches[0]
    return None


def which(*names: str, near: Path | None = None) -> str | None:
    """Find a tool: project node_modules/.bin first, then PATH."""
    for name in names:
        if near is not None:
            local = find_up(near, f"node_modules/.bin/{name}")
            if local:
                return str(local)
        found = shutil.which(name)
        if found:
            return found
    return None


def by_root(files: list[Path], *markers: str) -> dict[Path | None, list[Path]]:
    """Group files by the closest project marker (None = no project)."""
    groups: dict[Path | None, list[Path]] = {}
    for path in files:
        groups.setdefault(find_up(path.parent, *markers), []).append(path)
    return groups


def names(files: list[Path]) -> list[str]:
    return [str(f) for f in files]


def ruff_selection(ruff: str, files: list[Path]) -> list[Path]:
    """Drop the files that the project's ruff configuration excludes."""
    command = [ruff, "check", "--show-files", "--force-exclude", *names(files)]
    code, out = execute(command)
    if code != 0:  # broken configuration: let the real steps report it
        return files
    kept = {Path(line).resolve() for line in out.splitlines() if line.endswith(".py")}
    return [f for f in files if f in kept]


def scope_nodes(function: ast.AST):
    """Walk the body of a function, without nested functions and classes."""
    inner = (
        ast.FunctionDef,
        ast.AsyncFunctionDef,
        ast.ClassDef,
        ast.Lambda,
        ast.ListComp,
        ast.SetComp,
        ast.DictComp,
        ast.GeneratorExp,
    )
    stack = list(ast.iter_child_nodes(function))
    while stack:
        node = stack.pop()
        if not isinstance(node, inner):
            yield node
            stack.extend(ast.iter_child_nodes(node))


def local_names(function: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    """Names that a function binds itself. Parameters do not count."""
    bound: set[str] = set()
    outer: set[str] = set()
    for node in scope_nodes(function):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            bound.add(node.id)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            bound.add(node.name)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            outer.update(node.names)
    args = function.args
    every = [*args.posonlyargs, *args.args, *args.kwonlyargs, args.vararg, args.kwarg]
    return bound - outer - {arg.arg for arg in every if arg} - {"_"}


def check_python_size(files: list[Path], report: Report) -> None:
    """Function length in lines and the number of locals. Ruff has neither limit."""
    findings: list[str] = []
    long_functions = crowded = 0
    for path in files:
        for node in ast.walk(ast.parse(path.read_bytes())):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            where = f"{path}:{node.lineno}: {node.name}()"
            lines = (node.end_lineno or node.lineno) - node.lineno + 1
            if lines > MAX_LINES:
                long_functions += 1
                findings.append(f"{where} has {lines} lines (limit {MAX_LINES})")
            count = len(local_names(node))
            if count > MAX_LOCALS:
                crowded += 1
                findings.append(f"{where} has {count} locals (limit {MAX_LOCALS})")
    total = (
        f"Found {long_functions} function(s) over {MAX_LINES} lines and "
        f"{crowded} with more than {MAX_LOCALS} locals"
    )
    report.add(
        "WARN" if findings else "PASS",
        "python size (lines, locals)",
        "\n".join([total, *findings]) if findings else "",
    )


def check_ruff(files: list[Path], report: Report) -> list[Path]:
    """Run ruff. Return the files that the project does not exclude."""
    ruff = which("ruff")
    if not ruff:
        report.add("SKIP", "python format, lint, readability (ruff not installed)")
        return files
    kept = ruff_selection(ruff, files)
    if len(kept) < len(files):
        report.add(
            "N/A", f"python: {len(files) - len(kept)} file(s) excluded by ruff config"
        )
    if not kept:
        return kept
    options = ["--force-exclude", *names(kept)]
    report.run("python format (ruff)", [ruff, "format", "--check", *options])
    report.run(
        "python lint (ruff)", [ruff, "check", "--output-format=concise", *options]
    )
    report.run(
        "python readability (complexity, nesting)",
        [
            ruff,
            "check",
            "--preview",
            "--output-format=concise",
            "--select=C901,PLR1702",
            f"--config=lint.mccabe.max-complexity={MAX_COMPLEXITY}",
            f"--config=lint.pylint.max-nested-blocks={MAX_DEPTH}",
            *options,
        ],
        fail="WARN",
    )
    return kept


def mypy_section(config: Path) -> dict | None:
    """The mypy settings of one config file, or None if it has none."""
    if config.suffix == ".toml":
        try:
            import tomllib
        except ImportError:  # Python < 3.11: take the file at its word
            text = config.read_text(errors="replace")
            return {} if "[tool.mypy" in text else None
        try:
            data = tomllib.loads(config.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeDecodeError):
            return None
        return data.get("tool", {}).get("mypy")
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read(config, encoding="utf-8")
    except (configparser.Error, UnicodeDecodeError):
        return None
    if parser.has_section("mypy"):
        return dict(parser["mypy"])
    return {} if config.name.endswith("mypy.ini") else None


def mypy_config(folder: Path) -> tuple[Path, dict] | None:
    """Find the closest mypy configuration at or above a folder."""
    for parent in [folder, *folder.parents]:
        for name in ("mypy.ini", ".mypy.ini", "pyproject.toml", "setup.cfg"):
            config = parent / name
            section = mypy_section(config) if config.is_file() else None
            if section is not None:
                return config, section
    return None


def mypy_excluded(path: Path, root: Path, section: dict) -> bool:
    """mypy ignores `exclude` for files named on the command line, so apply it."""
    patterns = section.get("exclude", [])
    if isinstance(patterns, str):
        patterns = [patterns.strip()]
    try:
        relative = path.relative_to(root).as_posix()
        return any(p and re.search(p, relative) for p in patterns)
    except (ValueError, re.error):
        return False


def check_mypy(files: list[Path], report: Report) -> None:
    mypy = which("mypy")
    if not mypy:
        report.add("SKIP", "python types (mypy not installed)")
        return
    groups: dict[Path | None, list[Path]] = {}
    sections: dict[Path, dict] = {}
    for path in files:
        found = mypy_config(path.parent)
        if found:
            sections[found[0]] = found[1]
        groups.setdefault(found[0] if found else None, []).append(path)
    for config, group in groups.items():
        run_mypy(mypy, config, sections.get(config) if config else None, group, report)


def run_mypy(
    mypy: str,
    config: Path | None,
    section: dict | None,
    files: list[Path],
    report: Report,
) -> None:
    """Run mypy once, with the project's configuration if there is one."""
    with tempfile.TemporaryDirectory() as cache:
        command = [mypy, f"--cache-dir={cache}"]
        if config is None:
            report.run(
                "python types (mypy, no project config, missing imports ignored)",
                [*command, "--ignore-missing-imports", *names(files)],
            )
            return
        root = config.parent
        kept = [f for f in files if not mypy_excluded(f, root, section or {})]
        if kept:
            report.run(
                f"python types (mypy, {config.name})",
                [*command, f"--config-file={config}", *names(kept)],
                cwd=root,
            )


def check_python(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    errors = []
    for path in files:
        try:
            compile(path.read_bytes(), str(path), "exec")
        except (SyntaxError, ValueError) as error:
            errors.append(f"{path}:{getattr(error, 'lineno', '?')}: {error}")
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    report.add(
        "FAIL" if errors else "PASS", f"python syntax ({version})", "\n".join(errors)
    )
    if errors:
        return
    kept = check_ruff(files, report)
    if not kept:
        return
    check_python_size(kept, report)
    check_mypy(kept, report)


def check_go(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    gofmt, go = which("gofmt"), which("go")
    if not gofmt or not go:
        report.add("SKIP", "go syntax (go and gofmt not installed)")
        return
    code, out = execute([gofmt, "-e", "-l", *names(files)])
    if code != 0:
        report.add("FAIL", "go syntax (gofmt -e)", out)
        return
    report.add("PASS", "go syntax (gofmt -e)")
    report.add("FAIL" if out.strip() else "PASS", "go format (gofmt)", out)
    packages: dict[Path, list[Path]] = {}
    for path in files:
        packages.setdefault(path.parent, []).append(path)
    for folder, group in packages.items():
        check_go_package(go, folder, group, report)


def check_go_package(go: str, folder: Path, files: list[Path], report: Report) -> None:
    in_module = find_up(folder, "go.mod") is not None
    target = ["."] if in_module else [f.name for f in files]
    report.run(f"go vet ({folder})", [go, "vet", *target], cwd=folder)
    lint = which("golangci-lint")
    if lint and in_module:
        report.run(f"go lint ({folder})", [lint, "run", "."], cwd=folder)
        report.run(
            f"go readability ({folder})",
            [lint, "run", "--enable=funlen,nestif,gocyclo", "."],
            cwd=folder,
            fail="WARN",
        )
    else:
        report.add(
            "SKIP" if in_module else "N/A",
            f"go lint ({folder}): golangci-lint needs a module and an installation",
        )


def check_rust(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    for manifest, group in by_root(files, "Cargo.toml").items():
        if manifest is None:
            check_loose_rust(group, report)
            continue
        cargo, root = which("cargo"), manifest.parent
        if not cargo:
            report.add("SKIP", "rust syntax (cargo not installed)")
            continue
        passed, _ = report.run(
            f"rust syntax (cargo check, {root})",
            [cargo, "check", "--all-targets", "-q"],
            cwd=root,
        )
        if not passed:
            continue
        if which("rustfmt"):
            report.run("rust format (cargo fmt)", [cargo, "fmt", "--check"], cwd=root)
        else:
            report.add("SKIP", "rust format (rustfmt not installed)")
        if which("cargo-clippy"):
            report.run(
                "rust lint (clippy)",
                [cargo, "clippy", "--all-targets", "-q", "--", "-D", "warnings"],
                cwd=root,
            )
            report.run(
                "rust readability (clippy)",
                [
                    cargo,
                    "clippy",
                    "--all-targets",
                    "-q",
                    "--",
                    "-D",
                    "clippy::too_many_lines",
                    "-D",
                    "clippy::cognitive_complexity",
                ],
                cwd=root,
                fail="WARN",
            )
        else:
            report.add("SKIP", "rust lint (clippy not installed)")


def check_loose_rust(files: list[Path], report: Report) -> None:
    rustc, rustfmt = which("rustc"), which("rustfmt")
    if not rustc:
        report.add("SKIP", "rust syntax (rustc not installed)")
        return
    for path in files:
        with tempfile.TemporaryDirectory() as out:
            report.run(
                f"rust syntax and lint (rustc, {path.name})",
                [
                    rustc,
                    "--edition=2021",
                    "--crate-type=lib",
                    "--emit=metadata",
                    "--crate-name=checked",
                    "-D",
                    "warnings",
                    "-A",
                    "dead_code",
                    "--out-dir",
                    out,
                    str(path),
                ],
            )
    if rustfmt:
        report.run(
            "rust format (rustfmt)",
            [rustfmt, "--edition=2021", "--check", *names(files)],
        )
    else:
        report.add("SKIP", "rust format (rustfmt not installed)")


def check_c_family(
    files: list[Path], report: Report, args: argparse.Namespace, language: str
) -> None:
    is_c = language == "c"
    compiler = which(*(("gcc", "clang", "cc") if is_c else ("g++", "clang++", "c++")))
    standard = args.c_std if is_c else args.cpp_std
    if not compiler:
        report.add("SKIP", f"{language} syntax (no compiler installed)")
        return
    flags = [f"-std={standard}", *(f"-I{d}" for d in args.include)]
    errors, warnings = [], []
    for path in files:
        kind = []
        if path.suffix in {".h", ".hh", ".hpp"}:
            kind = ["-x", "c-header" if is_c else "c++-header"]
        code, out = execute(
            [
                compiler,
                *flags,
                "-Wall",
                "-Wextra",
                "-Wpedantic",
                "-fsyntax-only",
                *kind,
                str(path),
            ]
        )
        if code != 0:
            errors.append(out)
        elif out.strip():
            warnings.append(out)
    report.add(
        "FAIL" if errors else "PASS",
        f"{language} syntax ({standard})",
        "\n".join(errors),
    )
    if errors:
        return
    report.add(
        "FAIL" if warnings else "PASS", f"{language} warnings", "\n".join(warnings)
    )
    check_c_format(files, report, language)
    check_c_tidy(files, report, flags, language)


def check_c_format(files: list[Path], report: Report, language: str) -> None:
    configured = [
        f for f in files if find_up(f.parent, ".clang-format", "_clang-format")
    ]
    if not configured:
        report.add("N/A", f"{language} format (no .clang-format in the project)")
    elif which("clang-format"):
        report.run(
            f"{language} format (clang-format)",
            ["clang-format", "--dry-run", "--Werror", *names(configured)],
        )
    else:
        report.add("SKIP", f"{language} format (clang-format not installed)")


def tidy_settings(language: str) -> tuple[list[str], str]:
    """Default lint checks and the readability configuration for clang-tidy."""
    checks = [
        "-*",
        "clang-analyzer-*",
        "bugprone-*",
        "-bugprone-easily-swappable-parameters",
    ]
    if language == "c":
        checks.append(
            "-clang-analyzer-security.insecureAPI.DeprecatedOrUnsafeBufferHandling"
        )
    else:
        checks += [
            "cppcoreguidelines-*",
            "-cppcoreguidelines-avoid-magic-numbers",
            "-cppcoreguidelines-pro-bounds-*",
            "-cppcoreguidelines-pro-type-vararg",
        ]
    options = {
        "readability-function-size.LineThreshold": MAX_LINES,
        "readability-function-size.NestingThreshold": MAX_DEPTH,
        "readability-function-size.VariableThreshold": MAX_LOCALS,
        "readability-function-cognitive-complexity.Threshold": MAX_COMPLEXITY + 5,
    }
    limits = ", ".join(f"{key}: {value}" for key, value in options.items())
    readability = (
        "{Checks: '-*,readability-function-size,"
        f"readability-function-cognitive-complexity', CheckOptions: {{{limits}}}}}"
    )
    return checks, readability


def check_c_tidy(
    files: list[Path], report: Report, flags: list[str], language: str
) -> None:
    tidy = which("clang-tidy")
    if not tidy:
        report.add(
            "SKIP", f"{language} lint and readability (clang-tidy not installed)"
        )
        return
    checks, readability = tidy_settings(language)
    failures, notes = [], []
    for path in files:
        own = (
            []
            if find_up(path.parent, ".clang-tidy")
            else [f"--checks={','.join(checks)}"]
        )
        tail = [str(path), "--", "-xc" if language == "c" else "-xc++", *flags]
        code, out = execute([tidy, "--quiet", "--warnings-as-errors=*", *own, *tail])
        if code != 0:
            failures.append(out)
        _, out = execute([tidy, "--quiet", f"--config={readability}", *tail])
        if "warning:" in out:
            notes.append(out)
    report.add(
        "FAIL" if failures else "PASS",
        f"{language} lint (clang-tidy)",
        "\n".join(failures),
    )
    report.add(
        "WARN" if notes else "PASS",
        f"{language} readability (clang-tidy)",
        "\n".join(notes),
    )


def check_java(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    javac = which("javac")
    if not javac:
        report.add("SKIP", "java syntax (javac not installed)")
        return
    classpath = ["-cp", args.classpath] if args.classpath else []
    with tempfile.TemporaryDirectory() as out_dir:
        # -proc:none: do not run annotation processors from the classpath.
        code, out = execute(
            [
                javac,
                "-proc:none",
                "-Xlint:all",
                "-d",
                out_dir,
                *classpath,
                *names(files),
            ]
        )
    report.add("FAIL" if code else "PASS", "java syntax (javac)", out if code else "")
    if code:
        return
    report.add(
        "FAIL" if "warning:" in out else "PASS",
        "java warnings (-Xlint)",
        out if "warning:" in out else "",
    )
    formatter = which("google-java-format")
    if formatter:
        report.run(
            "java format (google-java-format)",
            [formatter, "--dry-run", "--set-exit-if-changed", *names(files)],
        )
    else:
        report.add("SKIP", "java format (google-java-format not installed)")
    checkstyle = which("checkstyle")
    if checkstyle:
        config = find_up(files[0].parent, "checkstyle.xml") or "/google_checks.xml"
        report.run(
            "java lint (checkstyle)", [checkstyle, "-c", str(config), *names(files)]
        )
    else:
        report.add("SKIP", "java lint and readability (checkstyle not installed)")


def check_csharp(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    dotnet = which("dotnet")
    if not dotnet:
        report.add("SKIP", "csharp syntax (dotnet SDK not installed)")
        return
    for project, group in by_root(files, "*.csproj", "*.sln", "*.slnx").items():
        if project is not None:
            build_csharp(dotnet, project, report)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            build_csharp(dotnet, make_project(dotnet, Path(tmp), group), report)


def make_project(dotnet: str, folder: Path, files: list[Path]) -> Path:
    """Wrap loose .cs files in a temporary project."""
    _, version = execute([dotnet, "--version"])
    major = version.strip().split(".")[0]
    for number, path in enumerate(files):
        shutil.copy(path, folder / f"{number}_{path.name}")
    top_level = not any(
        re.search(
            r"\b(class|record|struct|interface|enum)\b", f.read_text(errors="replace")
        )
        for f in files
    )
    project = folder / "checked.csproj"
    # No package sources: a loose file needs none, and the check then works offline.
    (folder / "nuget.config").write_text(
        "<configuration><packageSources><clear /></packageSources></configuration>\n"
    )
    project.write_text(
        '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>'
        f"<TargetFramework>net{major}.0</TargetFramework>"
        f"<OutputType>{'Exe' if top_level else 'Library'}</OutputType>"
        "<Nullable>enable</Nullable><ImplicitUsings>enable</ImplicitUsings>"
        "</PropertyGroup></Project>\n"
    )
    return project


def build_csharp(dotnet: str, project: Path, report: Report) -> None:
    code, out = execute(
        [
            dotnet,
            "build",
            str(project),
            "--nologo",
            "--no-incremental",
            "-p:EnforceCodeStyleInBuild=true",
        ],
        cwd=project.parent,
    )
    found = sorted({line for line in out.splitlines() if ": warning " in line})
    report.add(
        "FAIL" if code else "PASS", "csharp syntax (dotnet build)", out if code else ""
    )
    if code:
        return
    report.add("FAIL" if found else "PASS", "csharp analyzers", "\n".join(found))
    report.run(
        "csharp format (dotnet format)",
        [dotnet, "format", str(project), "--verify-no-changes", "--no-restore"],
        cwd=project.parent,
    )


def check_lua(files: list[Path], report: Report, args: argparse.Namespace) -> None:
    luac = which("luac", "luac5.4", "luac5.3", "luac5.1")
    if not luac:
        report.add("SKIP", "lua syntax (luac not installed)")
        return
    errors = []
    for path in files:
        code, out = execute([luac, "-p", str(path)])
        if code:
            errors.append(out)
    report.add("FAIL" if errors else "PASS", "lua syntax (luac -p)", "\n".join(errors))
    if errors:
        return
    if not any(find_up(f.parent, "stylua.toml", ".stylua.toml") for f in files):
        report.add("N/A", "lua format (no stylua.toml in the project)")
    elif which("stylua"):
        report.run("lua format (stylua)", ["stylua", "--check", *names(files)])
    else:
        report.add("SKIP", "lua format (stylua not installed)")
    if which("luacheck"):
        report.run("lua lint (luacheck)", ["luacheck", "--codes", *names(files)])
        report.run(
            "lua readability (luacheck)",
            [
                "luacheck",
                f"--max-cyclomatic-complexity={MAX_COMPLEXITY}",
                "--max-line-length=120",
                *names(files),
            ],
            fail="WARN",
        )
    else:
        report.add("SKIP", "lua lint and readability (luacheck not installed)")


def check_typescript(
    files: list[Path], report: Report, args: argparse.Namespace
) -> None:
    for config, group in by_root(files, "tsconfig.json").items():
        near = group[0].parent
        tsc = which("tsc", near=near)
        if not tsc:
            report.add("SKIP", "typescript syntax (tsc not installed)")
            continue
        if config:
            # Checks the whole project, the same way the project builds it.
            command = [tsc, "--noEmit", "-p", str(config)]
        else:
            command = [
                tsc,
                "--noEmit",
                "--strict",
                "--target",
                "es2022",
                "--module",
                "esnext",
                "--moduleResolution",
                "bundler",
                "--jsx",
                "preserve",
                *names(group),
            ]
        passed, _ = report.run(
            "typescript syntax and types (tsc)",
            command,
            cwd=config.parent if config else near,
        )
        if passed:
            check_web_style(group, report, "typescript")


def check_javascript(
    files: list[Path], report: Report, args: argparse.Namespace
) -> None:
    node = which("node")
    plain = [f for f in files if f.suffix != ".jsx"]
    jsx = [f for f in files if f.suffix == ".jsx"]
    errors = []
    if plain and not node:
        report.add("SKIP", "javascript syntax (node not installed)")
    elif plain and node:
        for path in plain:
            code, out = execute([node, "--check", str(path)])
            if code:
                errors.append(out)
        report.add(
            "FAIL" if errors else "PASS",
            "javascript syntax (node --check)",
            "\n".join(errors),
        )
    if jsx:
        tsc = which("tsc", near=jsx[0].parent)
        if tsc:
            passed, _ = report.run(
                "jsx syntax (tsc)",
                [
                    tsc,
                    "--noEmit",
                    "--allowJs",
                    "--jsx",
                    "preserve",
                    "--target",
                    "es2022",
                    "--module",
                    "esnext",
                    "--noResolve",
                    *names(jsx),
                ],
            )
            errors += [] if passed else ["jsx"]
        else:
            report.add("SKIP", "jsx syntax (tsc not installed)")
    if not errors:
        check_web_style(files, report, "javascript")


def check_web_style(files: list[Path], report: Report, language: str) -> None:
    """ESLint and Prettier for TypeScript and JavaScript."""
    near = files[0].parent
    prettier = which("prettier", near=near)
    if not find_up(near, ".prettierrc*", "prettier.config.*"):
        report.add("N/A", f"{language} format (no Prettier config in the project)")
    elif prettier:
        report.run(
            f"{language} format (prettier)", [prettier, "--check", *names(files)]
        )
    else:
        report.add("SKIP", f"{language} format (prettier not installed)")
    eslint = which("eslint", near=near)
    config = find_up(near, "eslint.config.*")
    limits = [
        "--rule",
        f"max-depth: [warn, {MAX_DEPTH}]",
        "--rule",
        f"max-lines-per-function: [warn, {MAX_LINES}]",
        "--rule",
        f"complexity: [warn, {MAX_COMPLEXITY}]",
    ]
    if not eslint:
        report.add("SKIP", f"{language} lint and readability (eslint not installed)")
        return
    if config:
        base, root = [eslint], config.parent
    elif language == "typescript":
        report.add("N/A", "typescript lint (no eslint.config.* with typescript-eslint)")
        return
    else:
        root = Path(os.path.commonpath([str(f.parent) for f in files]))
        base = [eslint, "--no-config-lookup"]
        for rule in (
            "eqeqeq: error",
            "no-var: error",
            "prefer-const: error",
            "no-unused-vars: error",
            "no-unreachable: error",
            "no-fallthrough: error",
            "no-dupe-keys: error",
            "no-empty: error",
        ):
            base += ["--rule", rule]
    report.run(f"{language} lint (eslint)", [*base, *names(files)], cwd=root)
    report.run(
        f"{language} readability (eslint)",
        [*base, *limits, "--max-warnings=0", *names(files)],
        cwd=root,
        fail="WARN",
    )


CHECKERS = {
    "python": check_python,
    "go": check_go,
    "rust": check_rust,
    "java": check_java,
    "csharp": check_csharp,
    "lua": check_lua,
    "typescript": check_typescript,
    "javascript": check_javascript,
    "c": lambda f, r, a: check_c_family(f, r, a, "c"),
    "cpp": lambda f, r, a: check_c_family(f, r, a, "cpp"),
}


def collect(paths: list[str], forced: str | None) -> dict[str, list[Path]]:
    found: list[Path] = []
    for raw in paths:
        path = Path(raw).resolve()
        if path.is_file():
            found.append(path)
        elif path.is_dir():
            for folder, subfolders, filenames in os.walk(path):
                subfolders[:] = [d for d in subfolders if d not in IGNORED_DIRS]
                found += [Path(folder) / name for name in sorted(filenames)]
        else:
            print(f"error: no such path: {raw}", file=sys.stderr)
            sys.exit(2)
    has_cpp = any(LANGUAGES.get(f.suffix.lower()) == "cpp" for f in found)
    groups: dict[str, list[Path]] = {}
    for path in found:
        language = LANGUAGES.get(path.suffix.lower())
        if language is None or path.name.endswith(".d.ts"):
            continue
        if path.suffix == ".h" and has_cpp:
            language = "cpp"
        if forced:
            language = forced
        groups.setdefault(language, []).append(path)
    return groups


def main() -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("paths", nargs="+", help="source files or folders")
    parser.add_argument(
        "--lang", choices=sorted(CHECKERS), help="treat every file as this"
    )
    parser.add_argument(
        "--strict", action="store_true", help="exit 2 if any step is skipped"
    )
    parser.add_argument(
        "--c-std", default="c89", help="C standard (default: c89, ANSI C)"
    )
    parser.add_argument(
        "--cpp-std", default="c++20", help="C++ standard (default: c++20)"
    )
    parser.add_argument(
        "-I",
        "--include",
        action="append",
        default=[],
        help="C and C++ include folder (repeatable)",
    )
    parser.add_argument("--classpath", help="Java classpath")
    parser.add_argument(
        "--max-lines",
        type=int,
        default=MAX_OUTPUT_LINES,
        help=f"output lines per step (default: {MAX_OUTPUT_LINES}, 0 = all)",
    )
    args = parser.parse_args()

    groups = collect(args.paths, args.lang)
    if not groups:
        print("No supported source files.")
        return 2
    report = Report(max_lines=max(args.max_lines, 0))
    for language, files in sorted(groups.items()):
        print(f"\n== {language}: {len(files)} file(s)")
        CHECKERS[language](files, report, args)

    counts = {
        s: sum(r[0] == s for r in report.rows)
        for s in ("PASS", "FAIL", "WARN", "SKIP", "N/A")
    }
    print("\n" + ", ".join(f"{status} {number}" for status, number in counts.items()))
    if counts["FAIL"]:
        return 1
    unchecked = any(s == "SKIP" and "syntax" in step for s, step, _ in report.rows)
    return 2 if unchecked or (args.strict and counts["SKIP"]) else 0


if __name__ == "__main__":
    sys.exit(main())
