---
name: context-handoff
description: Pisze podsumowanie do przekazania kontekstu następnej sesji, innemu agentowi albo przy kompakcji okna kontekstu - cel i plan, podjęte decyzje z powodami, stan pracy, nierozwiązane błędy, kluczowe szczegóły, następny krok. Użyj przy "podsumuj przed kompakcją", "zanim skończy się kontekst", "przekaż pracę następnej sesji", "notatka do kontynuacji jutro", "handoff do innego agenta". Nie używaj do raportu dla zleceniodawcy (bluf-report) ani do eskalacji (sbar-escalation).
license: MIT
---

# Przekazanie kontekstu (kompakcja, handoff między sesjami)

Czytelnikiem jest **następna instancja agenta**, która nie widzi obecnej rozmowy. Dlatego to inny dokument niż raport dla zleceniodawcy.

- **Anthropic** (context engineering): kompakcja ma zachować decyzje architektoniczne, nierozwiązane błędy i szczegóły implementacji, a odrzucić powtarzalne wyniki narzędzi.
- **Cognition**: „actions carry implicit decisions”. Następca, który nie zna decyzji poprzednika, buduje niespójne części. Kompresja historii jest trudna, więc decyzje zapisuj wprost.
- **I-PASS**: plany awaryjne „jeśli X, to Y” i synteza przez odbiorcę.

## Szablon [synteza, nietestowane]
```
GOAL AND CURRENT PLAN: ...
DECISIONS MADE (and why): ...
REJECTED OPTIONS (and why): ...
STATE OF WORK: done: ... | in progress: ... | not started: ...
UNRESOLVED BUGS / OPEN QUESTIONS: ...
KEY DETAILS: files, IDs, commands, environment, versions
CONTINGENCIES: if <X> then <Y>
CONSTRAINTS FROM THE USER: <limits, preferences, approvals already given and their scope>
NEXT STEP: <one concrete action>
```

## Zasady
1. Zapisz decyzje i odrzucone opcje. To one giną najpierw i to ich brak psuje spójność. Decyzje, które mają przetrwać zadanie, zapisz w repo jako ADR (`decision-record`).
2. Szczegóły dosłownie: ścieżki, ID, komendy, numery wersji. Bez „ten plik”, „tamten błąd”.
3. Zgody użytkownika przekazuj z ich zakresem („zgoda na usunięcie 3 plików z /tmp”), nigdy jako ogólne „użytkownik zgodził się”. Zgoda nie przechodzi na nowe akcje.
4. Nie przenoś wyników narzędzi w całości. Zapisz wniosek i miejsce, gdzie leży pełny wynik.
5. Bez sekretów i tokenów.
6. Następca zaczyna od streszczenia przekazania jednym zdaniem i sprawdzenia, czy zgadza się z celem.

## Ograniczenia
Brak badań porównujących ten szablon z kompakcją bez struktury. Zasady wynikają z praktyki Anthropic i Cognition.

## Źródła
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://cognition.com/blog/dont-build-multi-agents
- https://pubmed.ncbi.nlm.nih.gov/25372088/
