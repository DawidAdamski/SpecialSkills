# TypeScript

## Standards
- Google TypeScript Style Guide: https://google.github.io/styleguide/tsguide.html
- TSConfig `strict`: https://www.typescriptlang.org/tsconfig/#strict
- typescript-eslint: https://typescript-eslint.io/

## What check.py runs
`tsc --noEmit` (with the project `tsconfig.json`, else `--strict`), ESLint and Prettier when the project configures them.
Limits it checks: function length in lines, nesting, complexity (with an ESLint config); not locals.

## Rules that matter in review
- `strict` on.
- No `any`; use `unknown` and narrow it.
- No `as` or `!` to silence the compiler without a reason.
- Named exports.
- Validate data at the boundary (network, files): types do not exist at run time.
- Every promise is awaited or handled.

## Typical slips in generated code [synthesis]
- `as any` to make an error go away.
- Complex generic types that nobody can read.
- Options of a library that do not exist in the installed version.
