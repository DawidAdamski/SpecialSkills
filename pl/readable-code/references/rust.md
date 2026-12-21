# Rust

## Standardy
- Rust Style Guide: https://doc.rust-lang.org/style-guide/
- Rust API Guidelines: https://rust-lang.github.io/api-guidelines/
- Clippy lints: https://rust-lang.github.io/rust-clippy/

## Co uruchamia check.py
W projekcie Cargo: `cargo check`, `cargo fmt --check`, `cargo clippy -D warnings`. Pojedynczy plik: `rustc -D warnings`, `rustfmt --check`.
Sprawdzane limity: Clippy `too_many_lines` (domyślnie 100 linii, nie 60) i `cognitive_complexity`; zagnieżdżenia i zmiennych lokalnych nie.

## Zasady ważne przy review
- Zwracaj `Result` i używaj `?`. Bez `unwrap()` w kodzie bibliotecznym.
- Każdy blok `unsafe` ma komentarz `// SAFETY:` z powodem, dla którego jest poprawny.
- Najpierw pożyczaj, potem klonuj.
- Typami wykluczaj błędne stany (enum, newtype).
- Publiczne elementy mają dokumentację `///`.

## Typowe potknięcia w generowanym kodzie [synteza]
- `.clone()` dodany tylko po to, żeby uciszyć borrow checker.
- Generyczne traity z jedną implementacją.
- API cratów ze starej wersji: sprawdź wersję w Cargo.toml.
