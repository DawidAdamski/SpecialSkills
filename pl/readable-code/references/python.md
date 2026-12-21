# Python

## Standardy
- PEP 8 (style): https://peps.python.org/pep-0008/
- PEP 257 (docstrings): https://peps.python.org/pep-0257/
- PEP 484 (type hints): https://peps.python.org/pep-0484/

## Co uruchamia check.py
`compile()`, `ruff format --check`, `ruff check`, `mypy`.
Ruff i mypy używają konfiguracji i wykluczeń projektu; bez konfiguracji mypy brakujące importy są pomijane.
Sprawdzane limity: długość funkcji w liniach, zmienne lokalne (bez parametrów), złożoność, zagnieżdżenie.

## Zasady ważne przy review
- Type hinty w publicznych funkcjach; docstring mówi, co funkcja robi.
- Łap konkretne wyjątki. Bez gołego `except:`.
- Bez mutowalnych argumentów domyślnych.
- `with` dla plików, blokad i połączeń.
- Zwykła funkcja przed klasą; `dataclass` przed luźnym `dict`.

## Typowe potknięcia w generowanym kodzie [synteza]
- `except Exception`, który loguje i leci dalej.
- Importy pakietów, których nie ma albo nie są w projekcie.
- Klasa z jedną metodą i bez stanu.
