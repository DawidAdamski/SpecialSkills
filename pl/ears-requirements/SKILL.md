---
name: ears-requirements
description: Zapisuje wymagania i guardraile agenta w składni EARS (Rolls-Royce) - ubiquitous, WHEN, WHILE, WHERE, IF/THEN - z numerem, jedną reakcją systemu i metodą sprawdzenia. Użyj przy "napisz wymagania", "requirements.md", "guardraile dla agenta w formie wymagań", "przepisz wymagania na jednoznaczne", "kiedy agent ma się zatrzymać - zapisz jako wymagania". Nie używaj do scenariuszy testowych (gherkin-evals) ani do całej specyfikacji z testami (chain-spec-with-tests).
license: MIT
---

# EARS - Easy Approach to Requirements Syntax

Opracowany przez Alistaira Mavina i zespół Rolls-Royce dla sterowania silnikiem (IEEE RE'09). Używają go m.in. Airbus, Bosch, NASA. Kiro (AWS) generuje w EARS kryteria akceptacji w `requirements.md`, bo takie wymagania są jednoznaczne i łatwo zamienić je na testy.

## Wzorce
| Wzorzec | Szablon |
|---|---|
| Ubiquitous | The <system> shall <response>. |
| Event-driven | WHEN <trigger>, the <system> shall <response>. |
| State-driven | WHILE <state>, the <system> shall <response>. |
| Optional feature | WHERE <feature is present>, the <system> shall <response>. |
| Unwanted behaviour | IF <unwanted condition>, THEN the <system> shall <response>. |
| Complex | WHILE <state>, WHEN <trigger>, the <system> shall <response>. |

## Zasady
1. Jedno wymaganie = jedno zdanie = jedna reakcja systemu. Dwie reakcje → dwa wymagania.
2. Trigger i stan muszą być obserwowalne. Nie „gdy użytkownik jest zdezorientowany”, tylko „gdy użytkownik zada to samo pytanie drugi raz”.
3. Reakcja musi dać się sprawdzić testem lub evalem.
4. Błędy, awarie i nadużycia zapisuj wzorcem IF/THEN. To najczęściej pomijana grupa.
5. Numeruj (REQ-001…), żeby testy mogły się odwołać.
6. Gdy brakuje danych, wstaw znacznik `[NEEDS CLARIFICATION: …]` (konwencja GitHub Spec Kit) zamiast zgadywać.
7. Przy wymaganiu, którego powód nie jest oczywisty, dopisz linię `Rationale:`.

## Procedura
1. Zbierz opis funkcji lub zachowania agenta.
2. Wypisz: stałe właściwości, zdarzenia, stany, opcje konfiguracji, sytuacje niechciane.
3. Każdą zamień na zdanie wg wzorca.
4. Przy każdym wymaganiu dopisz, jak je sprawdzić (test / eval / review).
5. Scenariusze testowe → skill `gherkin-evals`.

## Przykład - guardraile agenta [synteza]
```
REQ-001 The agent shall answer in the user's language.
REQ-002 WHEN the user asks for a file change, the agent shall show a diff before writing.
REQ-003 WHILE a deployment is in progress, the agent shall not modify infrastructure code.
REQ-004 WHERE the GitHub MCP server is connected, the agent shall open a PR instead of pushing to main.
REQ-005 IF a tool call returns an authentication error, THEN the agent shall stop retrying.
REQ-006 IF a tool call returns an authentication error, THEN the agent shall report the error to the user.
```

## Ograniczenia
EARS słabo wyraża cel i kontekst - stąd linia `Rationale:`. Brak badań, że EARS w prompcie poprawia zgodność modelu; mocna strona to testowalność.

## Źródła
- https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax
- https://kiro.dev/docs/specs/feature-specs/requirements-first/
- https://github.com/github/spec-kit/blob/main/spec-driven.md
