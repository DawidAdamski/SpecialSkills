# Lua

## Standardy
- Lua has no official style guide. Community guide: https://github.com/luarocks/lua-style-guide
- Linter: https://github.com/lunarmodules/luacheck ; formatter: https://github.com/JohnnyMorganz/StyLua

## Co uruchamia check.py
`luac -p`, `luacheck`, `stylua --check`, gdy projekt ma `stylua.toml`. Wersję Lua i globale ustaw w `.luacheckrc`.
Sprawdzane limity: złożoność cyklomatyczna i długość linii; długości funkcji, zagnieżdżenia i zmiennych lokalnych nie.

## Zasady ważne przy review
- `local` dla wszystkiego, co nie musi być globalne.
- Moduł zwraca jedną tabelę.
- Przy spodziewanych błędach zwracaj `nil, komunikat`; `pcall` tam, gdzie może polecieć błąd.
- Nie mieszaj w jednej tabeli użycia tablicowego i słownikowego.
- Podaj wersję Lua: 5.1, LuaJIT i 5.4 się różnią.

## Typowe potknięcia w generowanym kodzie [synteza]
- Funkcje z innych wersji Lua albo innych języków.
- Przypadkowe globale.
- Indeks 0.
