# Rust

## Standards
- Rust Style Guide: https://doc.rust-lang.org/style-guide/
- Rust API Guidelines: https://rust-lang.github.io/api-guidelines/
- Clippy lints: https://rust-lang.github.io/rust-clippy/

## What check.py runs
In a Cargo project: `cargo check`, `cargo fmt --check`, `cargo clippy -D warnings`. A single file: `rustc -D warnings`, `rustfmt --check`.
Limits it checks: Clippy `too_many_lines` (default 100 lines, not 60) and `cognitive_complexity`; not nesting or locals.

## Rules that matter in review
- Return `Result` and use `?`. No `unwrap()` in library code.
- Each `unsafe` block has a `// SAFETY:` comment with the reason it is sound.
- Borrow before you clone.
- Use types to rule out wrong states (enum, newtype).
- Public items have `///` documentation.

## Typical slips in generated code [synthesis]
- `.clone()` added only to silence the borrow checker.
- Generic traits with one implementation.
- APIs of crates from an older version: check the version in Cargo.toml.
