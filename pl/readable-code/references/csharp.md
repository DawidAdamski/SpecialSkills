# C#

## Standardy
- .NET coding conventions: https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions
- Framework Design Guidelines: https://learn.microsoft.com/dotnet/standard/design-guidelines/

## Co uruchamia check.py
`dotnet build` z analizatorami stylu, potem `dotnet format --verify-no-changes`. Pojedynczy plik trafia do tymczasowego projektu.
Sprawdzane limity: żadnych; długość, zagnieżdżenie i zmienne lokalne sprawdź wzrokiem.

## Zasady ważne przy review
- `PascalCase` dla typów i składowych, `camelCase` dla zmiennych i parametrów.
- `var` tylko, gdy typ widać w linii.
- Łap konkretne wyjątki.
- `using` dla obiektów disposable.
- `async` do samej góry; bez `.Result` i `.Wait()`; nazwy async z `Async`.
- Nullable reference types włączone; nie uciszaj ostrzeżeń przez `!`.

## Typowe potknięcia w generowanym kodzie [synteza]
- `async void` poza obsługą zdarzeń.
- Warstwa repository i service, która tylko przekazuje wywołania.
- Łańcuchy LINQ za długie, żeby je czytać i debugować.
