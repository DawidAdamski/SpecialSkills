# ANSI C

## Standards
- ANSI C is C89/C90. The script uses `-std=c89`; pass `--c-std c11` or `gnu11` for newer code.
- Linux kernel coding style: https://docs.kernel.org/process/coding-style.html (the kernel itself uses GNU C11)
- SEI CERT C (safety rules, written for C11): https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard

## What check.py runs
`gcc -std=c89 -Wall -Wextra -Wpedantic -fsyntax-only`, `clang-tidy`, `clang-format` when the project has `.clang-format`.
Limits it checks: function length in lines, locals, nesting, cognitive complexity.

## Rules that matter in review
- C89: declarations at the start of a block, `/* */` comments, no `snprintf`, no `stdint.h`.
- Check every allocation and every return value that can fail.
- Say who frees each pointer.
- Pass the buffer size with the buffer.
- One exit path with `goto out` for cleanup is fine.

## Typical slips in generated code [synthesis]
- C99 features in code that claims to be C89.
- `strcpy` and `sprintf` with no size check.
- Leaks on the error path.
