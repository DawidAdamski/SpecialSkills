# C++

## Standards
- C++ Core Guidelines: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines
- Google C++ Style Guide: https://google.github.io/styleguide/cppguide.html

## What check.py runs
`g++ -std=c++20 -Wall -Wextra -Wpedantic -fsyntax-only`, `clang-tidy` (bugprone, analyzer, Core Guidelines), `clang-format` when the project has `.clang-format`. A project `.clang-tidy` replaces the default checks.
Limits it checks: function length in lines, locals, nesting, cognitive complexity.

## Rules that matter in review
- RAII owns every resource. No naked `new` or `delete`.
- Initialize every variable.
- `const` by default.
- Named casts, not C casts.
- Standard containers and algorithms before hand-written loops and arrays.
- Template code only when more than one type needs it.

## Typical slips in generated code [synthesis]
- C habits: `char*`, `malloc`, manual indexing.
- References or `string_view` that outlive their object.
- Mixing C++ standards: check which one the build uses.
