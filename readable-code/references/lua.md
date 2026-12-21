# Lua

## Standards
- Lua has no official style guide. Community guide: https://github.com/luarocks/lua-style-guide
- Linter: https://github.com/lunarmodules/luacheck ; formatter: https://github.com/JohnnyMorganz/StyLua

## What check.py runs
`luac -p`, `luacheck`, `stylua --check` when the project has `stylua.toml`. Set the Lua version and globals in `.luacheckrc`.
Limits it checks: cyclomatic complexity and line width; not function length, nesting or locals.

## Rules that matter in review
- `local` for everything that does not have to be global.
- A module returns one table.
- Return `nil, message` for expected failures; `pcall` where an error may be raised.
- Do not mix array and map use of one table.
- State the Lua version: 5.1, LuaJIT and 5.4 differ.

## Typical slips in generated code [synthesis]
- Functions from other Lua versions or from other languages.
- Accidental globals.
- Index 0.
