# TypeScript

## Standardy
- Google TypeScript Style Guide: https://google.github.io/styleguide/tsguide.html
- TSConfig `strict`: https://www.typescriptlang.org/tsconfig/#strict
- typescript-eslint: https://typescript-eslint.io/

## Co uruchamia check.py
`tsc --noEmit` (z `tsconfig.json` projektu, inaczej `--strict`), ESLint i Prettier, gdy projekt je konfiguruje.
Sprawdzane limity: długość funkcji w liniach, zagnieżdżenie, złożoność (gdy jest konfiguracja ESLint); zmiennych lokalnych nie.

## Zasady ważne przy review
- `strict` włączony.
- Bez `any`; użyj `unknown` i zawęź typ.
- Bez `as` i `!` do uciszania kompilatora bez powodu.
- Nazwane eksporty.
- Waliduj dane na granicy (sieć, pliki): w czasie działania typów nie ma.
- Każda obietnica jest awaitowana albo obsłużona.

## Typowe potknięcia w generowanym kodzie [synteza]
- `as any`, żeby błąd zniknął.
- Złożone typy generyczne, których nikt nie przeczyta.
- Opcje biblioteki, których nie ma w zainstalowanej wersji.
