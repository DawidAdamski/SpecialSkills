# JavaScript

## Standardy
- ESLint recommended rules: https://eslint.org/docs/latest/rules/
- Google JavaScript Style Guide (no longer updated; it points to TypeScript): https://google.github.io/styleguide/jsguide.html

## Co uruchamia check.py
`node --check` (`.jsx` przez `tsc`), ESLint (konfiguracja projektu, inaczej mały wbudowany zestaw), Prettier, gdy projekt go konfiguruje.
Sprawdzane limity: długość funkcji w liniach, zagnieżdżenie, złożoność; zmiennych lokalnych nie.

## Zasady ważne przy review
- `const`, potem `let`; nigdy `var`.
- `===` i `!==`.
- `async`/`await` z obsługą błędów; bez porzuconych obietnic.
- Typy JSDoc w publicznych funkcjach.
- Moduły ES.

## Typowe potknięcia w generowanym kodzie [synteza]
- Puste bloki `catch`.
- Mieszanie CommonJS i modułów ES.
- Sprawdzenia wartości, które nie mogą wystąpić.
