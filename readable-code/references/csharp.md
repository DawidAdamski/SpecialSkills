# C#

## Standards
- .NET coding conventions: https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions
- Framework Design Guidelines: https://learn.microsoft.com/dotnet/standard/design-guidelines/

## What check.py runs
`dotnet build` with code style analyzers, then `dotnet format --verify-no-changes`. A single file is wrapped in a temporary project.
Limits it checks: none; check length, nesting and locals by eye.

## Rules that matter in review
- `PascalCase` for types and members, `camelCase` for locals and parameters.
- `var` only when the type is visible on the line.
- Catch specific exceptions.
- `using` for disposables.
- `async` all the way; no `.Result` or `.Wait()`; async names end with `Async`.
- Keep nullable reference types on and do not hide warnings with `!`.

## Typical slips in generated code [synthesis]
- `async void` outside event handlers.
- A repository and a service layer that only forward calls.
- LINQ chains too long to read or debug.
