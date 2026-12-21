---
name: readable-code
description: Makes code that a person can review, using rules from the Linux kernel process and the style standard of each language (Python, Go, Rust, C++, ANSI C, Java, C#, Lua, TypeScript, JavaScript), with a script that checks syntax, format and lint. Use when asked to "make this code readable", "make this code reviewable", "follow the language style guide", "check this code with linters", "a human has to read this AI code". Do not use for commit messages (agent-commits) or repository instruction files (agents-md).
license: MIT
---

# Readable code: written for the person who reviews it

The Linux kernel accepts a change only when a person can read it, understand it and defend it. Its rules (small functions, shallow nesting, one logical change per patch, a description that says why) do not depend on C. They matter more for AI-written code, because a model produces text faster than a person can review it.

## Rules
Apply them in this order. A rule higher in the list wins.
1. The project's own conventions and tool configuration come first.
2. Then the standard of the language. Read `references/<language>.md` before you write or review code: `python`, `go`, `rust`, `cpp`, `c`, `java`, `csharp`, `lua`, `typescript`, `javascript`.
3. Then the rules below. Treat the numbers as limits to justify, not as targets.
   1. One function does one thing and fits on a screen (about 60 lines).
   2. No more than 3 levels of nesting. Return early.
   3. No more than 5-10 local variables in one function.
   4. Names say what a thing is. Short names only in a short scope.
   5. Comments say what the code does and why, not how. No comments about your edit or your prompt.
   6. No speculative code: no unused parameter, no layer with one caller "for later", no dead branch.
   7. Handle each error or pass it on. Never swallow it.
   8. One change does one logical thing. Do not reformat lines that you did not need to change.

## Procedure
1. Read the reference file for the language.
2. Write or change the code.
3. Run the checks on the files you changed:
   ```
   python scripts/check.py <files or folders>
   ```
   Options: `--strict`, `--c-std c11`, `--cpp-std c++23`, `-I <dir>`, `--classpath <cp>`, `--lang <language>`, `--max-lines 0` (print every finding, not the first 30 lines of each step).
   Run it inside the project's environment (virtualenv active), so that the tools see its versions and dependencies. Which limits are checked differs by language: see the reference file, and check the rest yourself.
4. Fix every `FAIL`. For a `WARN`, shorten the code or say in one sentence why it stays.
5. Report what ran and what did not (template below). `SKIP` means that nothing was checked: say so.

Do not make a check pass by switching it off (`noqa`, `nolint`, `#[allow]`, `@SuppressWarnings`, `eslint-disable`). If a rule is wrong for this line, suppress that one rule on that line and give the reason.

The script runs tools that execute project code (cargo and dotnet build scripts, ESLint and Prettier config files, mypy plugins). Run it only on code that you trust. Exit code: 0 no failures, 1 failures, 2 no result (a compiler is missing, or `--strict` with a skipped step).

## Report template
```
CHANGED: <files> - <one logical change>
WHY: <the problem and its effect>
CHECKS: <PASS/FAIL/WARN/SKIP lines from check.py>
NOT CHECKED: <tests not run, tools missing, behaviour not verified>
```
A clean check shows that the code parses and follows the tools' rules. It does not show that the code is correct: tests and review do that.

## Design mode
Nobody asks for readable code at the moment of writing it. To make an agent do this by itself, paste into its system prompt or AGENTS.md:
```
Code you write is reviewed by a person. Follow the project's conventions, then the language
standard. Keep functions short, nesting at 3 levels or less, one logical change per diff.
Before you report a code change as done, run the project's checks (or readable-code's
check.py) and list what passed, failed and was not run. Never disable a check to pass it.
```

## Limitations
- The limits come from the kernel's C style. Some languages and projects need other values.
- There is no study that shows that these rules make model-written code easier to review [synthesis].
- The script checks what installed tools can check. Java, C and C++ formatting and several linters run only when the tool or the project configuration is present.

## Sources
- https://docs.kernel.org/process/coding-style.html
- https://docs.kernel.org/process/submitting-patches.html
- https://docs.kernel.org/process/generated-content.html
- https://docs.kernel.org/process/coding-assistants.html
