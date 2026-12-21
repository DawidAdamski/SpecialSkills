# Python

## Standards
- PEP 8 (style): https://peps.python.org/pep-0008/
- PEP 257 (docstrings): https://peps.python.org/pep-0257/
- PEP 484 (type hints): https://peps.python.org/pep-0484/

## What check.py runs
`compile()`, `ruff format --check`, `ruff check`, `mypy`.
Ruff and mypy use the project's configuration and exclusions; without a mypy config, missing imports are ignored.
Limits it checks: function length in lines, locals (parameters do not count), complexity, nesting.

## Rules that matter in review
- Type hints on public functions; a docstring says what the function does.
- Catch specific exceptions. No bare `except:`.
- No mutable default arguments.
- `with` for files, locks and connections.
- A plain function before a class; a `dataclass` before a loose `dict`.

## Typical slips in generated code [synthesis]
- `except Exception` that logs and continues.
- Imports of packages that do not exist or are not in the project.
- A class with one method and no state.
