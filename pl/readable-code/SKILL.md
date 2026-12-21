---
name: readable-code
description: Pisze kod, który człowiek da radę przejrzeć - zasady z procesu kernela Linuksa plus standard danego języka (Python, Go, Rust, C++, ANSI C, Java, C#, Lua, TypeScript, JavaScript) i skrypt sprawdzający składnię, format i lint. Użyj przy "napisz czytelny kod", "ten kod ma przeczytać człowiek", "posprzątaj kod przed review", "trzymaj się style guide", "sprawdź składnię i styl". Nie używaj do commit message (agent-commits) ani do plików instrukcji repozytorium (agents-md).
license: MIT
---

# Czytelny kod: pisany dla tego, kto go przegląda

Kernel Linuksa przyjmuje zmianę tylko wtedy, gdy człowiek może ją przeczytać, zrozumieć i obronić. Jego zasady (małe funkcje, płytkie zagnieżdżenia, jedna zmiana logiczna na patch, opis „dlaczego”) nie zależą od C. Przy kodzie od AI ważą więcej, bo model produkuje tekst szybciej, niż człowiek go przegląda.

## Zasady
Stosuj w tej kolejności. Wyższy punkt wygrywa.
1. Najpierw konwencje i konfiguracja narzędzi w projekcie.
2. Potem standard języka. Przed pisaniem lub review przeczytaj `references/<język>.md`: `python`, `go`, `rust`, `cpp`, `c`, `java`, `csharp`, `lua`, `typescript`, `javascript`.
3. Potem zasady poniżej. Liczby to granice, których przekroczenie trzeba uzasadnić, a nie cele.
   1. Jedna funkcja robi jedną rzecz i mieści się na ekranie (około 60 linii).
   2. Najwyżej 3 poziomy zagnieżdżenia. Wracaj wcześniej (early return).
   3. Najwyżej 5-10 zmiennych lokalnych w funkcji.
   4. Nazwa mówi, czym coś jest. Krótkie nazwy tylko w krótkim zakresie.
   5. Komentarz mówi, co kod robi i dlaczego, a nie jak. Bez komentarzy o twojej zmianie albo o prompcie.
   6. Bez kodu na zapas: bez nieużywanych parametrów, warstw z jednym wywołaniem „na później” i martwych gałęzi.
   7. Każdy błąd obsłuż albo przekaż dalej. Nigdy go nie połykaj.
   8. Jedna zmiana robi jedną rzecz logiczną. Nie formatuj linii, których nie trzeba było ruszać.

## Procedura
1. Przeczytaj plik referencyjny dla języka.
2. Napisz albo zmień kod.
3. Uruchom sprawdzenia na zmienionych plikach:
   ```
   python scripts/check.py <pliki lub katalogi>
   ```
   Opcje: `--strict`, `--c-std c11`, `--cpp-std c++23`, `-I <katalog>`, `--classpath <cp>`, `--lang <język>`, `--max-lines 0` (wypisz wszystkie znaleziska, nie pierwsze 30 linii każdego kroku).
   Uruchamiaj w środowisku projektu (aktywny virtualenv), żeby narzędzia widziały jego wersje i zależności. Sprawdzane limity różnią się między językami: zobacz plik referencyjny, a resztę sprawdź sam.
4. Popraw każdy `FAIL`. Przy `WARN` skróć kod albo napisz jednym zdaniem, czemu zostaje.
5. Zgłoś, co uruchomiono, a czego nie (szablon niżej). `SKIP` znaczy, że nic nie sprawdzono: napisz to.

Nie przepychaj sprawdzenia przez jego wyłączenie (`noqa`, `nolint`, `#[allow]`, `@SuppressWarnings`, `eslint-disable`). Gdy reguła jest błędna dla danej linii, wycisz tę jedną regułę w tej linii i podaj powód.

Skrypt uruchamia narzędzia, które wykonują kod projektu (build skrypty cargo i dotnet, pliki konfiguracyjne ESLint i Prettier, wtyczki mypy). Uruchamiaj go tylko na kodzie, któremu ufasz. Kod wyjścia: 0 brak błędów, 1 błędy, 2 brak wyniku (brakuje kompilatora albo `--strict` z pominiętym krokiem).

## Szablon raportu
```
ZMIENIONO: <pliki> - <jedna zmiana logiczna>
DLACZEGO: <problem i jego skutek>
SPRAWDZENIA: <linie PASS/FAIL/WARN/SKIP z check.py>
NIE SPRAWDZONO: <testy nieuruchomione, brakujące narzędzia, niezweryfikowane zachowanie>
```
Czyste sprawdzenie pokazuje, że kod się parsuje i spełnia reguły narzędzi. Nie pokazuje, że jest poprawny: od tego są testy i review.

## Tryb projektowy
W chwili pisania kodu nikt nie prosi o czytelny kod. Żeby agent robił to sam, wklej do jego system promptu albo AGENTS.md:
```
Twój kod przegląda człowiek. Trzymaj się konwencji projektu, potem standardu języka.
Krótkie funkcje, najwyżej 3 poziomy zagnieżdżenia, jedna zmiana logiczna na diff.
Zanim zgłosisz zmianę jako gotową, uruchom sprawdzenia projektu (albo check.py z readable-code)
i wypisz, co przeszło, co nie i czego nie uruchomiono. Nie wyłączaj sprawdzeń, żeby przeszły.
```

## Ograniczenia
- Limity pochodzą ze stylu C w kernelu. Część języków i projektów potrzebuje innych wartości.
- Nie ma badania pokazującego, że te zasady ułatwiają review kodu od modeli [synteza].
- Skrypt sprawdza tyle, ile potrafią zainstalowane narzędzia. Formatowanie Javy, C i C++ oraz część linterów działa tylko, gdy jest narzędzie albo konfiguracja w projekcie.

## Źródła
- https://docs.kernel.org/process/coding-style.html
- https://docs.kernel.org/process/submitting-patches.html
- https://docs.kernel.org/process/generated-content.html
- https://docs.kernel.org/process/coding-assistants.html
