# ANSI C

## Standardy
- ANSI C is C89/C90. The script uses `-std=c89`; pass `--c-std c11` or `gnu11` for newer code.
- Linux kernel coding style: https://docs.kernel.org/process/coding-style.html (the kernel itself uses GNU C11)
- SEI CERT C (safety rules, written for C11): https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard

## Co uruchamia check.py
`gcc -std=c89 -Wall -Wextra -Wpedantic -fsyntax-only`, `clang-tidy`, `clang-format`, gdy projekt ma `.clang-format`.
Sprawdzane limity: długość funkcji w liniach, zmienne lokalne, zagnieżdżenie, złożoność kognitywna.

## Zasady ważne przy review
- C89: deklaracje na początku bloku, komentarze `/* */`, bez `snprintf` i `stdint.h`.
- Sprawdzaj każdą alokację i każdą zwracaną wartość, która może oznaczać błąd.
- Napisz, kto zwalnia każdy wskaźnik.
- Rozmiar bufora przekazuj razem z buforem.
- Jedna ścieżka sprzątania przez `goto out` jest w porządku.

## Typowe potknięcia w generowanym kodzie [synteza]
- Elementy C99 w kodzie, który ma być C89.
- `strcpy` i `sprintf` bez kontroli rozmiaru.
- Wycieki na ścieżce błędu.
