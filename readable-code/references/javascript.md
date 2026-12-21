# JavaScript

## Standards
- ESLint recommended rules: https://eslint.org/docs/latest/rules/
- Google JavaScript Style Guide (no longer updated; it points to TypeScript): https://google.github.io/styleguide/jsguide.html

## What check.py runs
`node --check` (`.jsx` through `tsc`), ESLint (project config, else a small built-in rule set), Prettier when the project configures it.
Limits it checks: function length in lines, nesting, complexity; not locals.

## Rules that matter in review
- `const`, then `let`; never `var`.
- `===` and `!==`.
- `async`/`await` with errors handled; no floating promises.
- JSDoc types on public functions.
- ES modules.

## Typical slips in generated code [synthesis]
- Empty `catch` blocks.
- Mixed CommonJS and ES modules.
- Defensive checks for values that cannot occur.
