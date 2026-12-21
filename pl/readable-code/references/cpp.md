# C++

## Standardy
- C++ Core Guidelines: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines
- Google C++ Style Guide: https://google.github.io/styleguide/cppguide.html

## Co uruchamia check.py
`g++ -std=c++20 -Wall -Wextra -Wpedantic -fsyntax-only`, `clang-tidy` (bugprone, analyzer, Core Guidelines), `clang-format`, gdy projekt ma `.clang-format`. `.clang-tidy` z projektu zastępuje domyślne reguły.
Sprawdzane limity: długość funkcji w liniach, zmienne lokalne, zagnieżdżenie, złożoność kognitywna.

## Zasady ważne przy review
- Każdym zasobem zarządza RAII. Bez gołych `new` i `delete`.
- Inicjalizuj każdą zmienną.
- `const` domyślnie.
- Nazwane rzutowania zamiast rzutowań z C.
- Kontenery i algorytmy ze standardu przed własnymi pętlami i tablicami.
- Szablony tylko, gdy potrzebuje ich więcej niż jeden typ.

## Typowe potknięcia w generowanym kodzie [synteza]
- Nawyki z C: `char*`, `malloc`, ręczne indeksowanie.
- Referencje albo `string_view`, które żyją dłużej niż obiekt.
- Mieszanie standardów C++: sprawdź, którego używa build.
