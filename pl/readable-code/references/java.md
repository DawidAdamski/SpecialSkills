# Java

## Standardy
- Google Java Style Guide: https://google.github.io/styleguide/javaguide.html
- SEI CERT Java: https://cmu-sei.github.io/secure-coding-standards/

## Co uruchamia check.py
`javac -Xlint:all`; `google-java-format` i `checkstyle`, jeśli są. Projekty z zależnościami potrzebują `--classpath` albo builda Maven/Gradle.
Sprawdzane limity: tylko to, czego wymaga konfiguracja checkstyle; domyślna od Google nie ma limitu długości funkcji.

## Zasady ważne przy review
- Klamry przy każdym `if`, `for` i `while`.
- Nie ignoruj złapanego wyjątku bez komentarza z powodem.
- `@Override` przy każdym nadpisaniu.
- `try`-with-resources dla wszystkiego, co się zamyka.
- Rekordy dla czystych danych; domyślnie niemutowalne.

## Typowe potknięcia w generowanym kodzie [synteza]
- Fabryka, builder i interfejs dla jednej klasy.
- Gettery i settery tam, gdzie wystarczy rekord.
- `catch (Exception e) { e.printStackTrace(); }`
