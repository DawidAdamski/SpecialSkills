---
name: chain-spec-with-tests
description: Łańcuch od opisu funkcji lub zachowania agenta do specyfikacji z testami - wymagania w EARS, rozstrzygnięcie niejasności, scenariusze Gherkin do każdego wymagania i macierz pokrycia. Użyj przy "zrób spec z testami", "spec-driven", "od pomysłu do wymagań i testów", "przygotuj specyfikację i evale", "zaprojektuj zachowanie agenta razem z testami". Nie używaj, gdy potrzebne są tylko wymagania (ears-requirements) albo tylko testy (gherkin-evals).
license: MIT
---

# Łańcuch: spec z testami

Kolejność: **ears-requirements → bramka → gherkin-evals → macierz pokrycia**, z `rfc2119-keywords` jako opcjonalną warstwą.
Cel: każde wymaganie ma numer i co najmniej scenariusz pozytywny i negatywny, więc specyfikacja od razu daje się sprawdzić.

## Kroki
1. **Wejście.** Opis funkcji albo zachowania agenta, ograniczenia, kto jest użytkownikiem. Brakujące dane → `[NEEDS CLARIFICATION: …]`.
2. **Wymagania** - skill `ears-requirements`. Wynik: REQ-001… z metodą sprawdzenia przy każdym.
3. **Bramka.** Pokaż wymagania zlecającemu i rozstrzygnij wszystkie `[NEEDS CLARIFICATION]`. W trybie bez nadzoru: zostaw znaczniki i nie pisz testów do nierozstrzygniętych wymagań.
4. **Testy** - skill `gherkin-evals`. Dla każdego REQ co najmniej 1 scenariusz pozytywny i 1 negatywny, z tagiem `@REQ-xxx` i komentarzem `# check: code|judge`. Dodaj 2–3 scenariusze adwersarialne.
5. **Macierz pokrycia.** Tabela REQ → scenariusze. Wymaganie bez scenariusza = luka do zgłoszenia.
6. **Warstwa promptu** (opcjonalnie, gdy spec ma trafić do promptu agenta) - skill `rfc2119-keywords`. Specyfikacja zostaje w EARS („shall”). Do promptu przepisz tylko twarde granice jako MUST / MUST NOT z powodem; małe „shall” nie ma znaczenia RFC 8174.

## Wynik
```
spec/
  requirements.md   # REQ-xxx w EARS + metoda sprawdzenia
  <feature>.feature # scenariusze Gherkin z tagami @REQ-xxx
  coverage.md       # REQ → scenariusze, luki
```

## Wymaga skilli
`ears-requirements`, `gherkin-evals`; opcjonalnie `rfc2119-keywords`.

## Kiedy nie używać
Pojedyncza drobna zmiana - wystarczy jeden skill. Eksploracja bez znanego zachowania - najpierw prototyp, potem spec.
