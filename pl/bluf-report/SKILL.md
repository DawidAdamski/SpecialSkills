---
name: bluf-report
description: Formatuje raport zwrotny z zadania (subagent do orkiestratora, agent do zleceniodawcy) oraz status długiego zadania wg BLUF + I-PASS + SITREP - wniosek na górze, fakty oddzielone od ocen, podjęte decyzje i otwarte sprawy jawnie, status done/partial/blocked. Użyj przy "format odpowiedzi subagenta", "raport z wykonanego zadania", "podsumuj, co zrobiłeś", "status zadania agenta", "SITREP". Nie używaj do prośby o decyzję (sbar-escalation), analizy dla czytelnika spoza zadania (minto-report) ani przekazania kontekstu następnej sesji (context-handoff).
license: MIT
---

# Raport z zadania: BLUF + I-PASS (+ SITREP)

- **BLUF** (US Army, AR 25-50): Bottom Line Up Front - główny wniosek w pierwszym zdaniu.
- **I-PASS** (medycyna): pilność, lista działań, plany awaryjne „jeśli X, to Y” i synteza przez odbiorcę. NEJM 2014 (9 szpitali, 10 740 przyjęć): −23% błędów medycznych i −30% zdarzeń niepożądanych, którym można było zapobiec, bez wydłużenia przekazania. Badano pakiet (szablon + szkolenie + obserwacja), nie sam szablon.
- **SITREP**: stała kolejność, znacznik czasu, odwołanie do poprzedniego raportu, odchylenia od planu.
- **Anthropic**: subagent zwraca skondensowany wynik, zwykle 1000–2000 tokenów; duże wyniki do plików.

## Kto jest czytelnikiem
Zleceniodawca zadania (człowiek albo orkiestrator). Jeśli czytelnik ma podjąć decyzję teraz → `sbar-escalation`. Jeśli to analiza dla kogoś spoza zadania → `minto-report`.

## Tryb 1: raport z zadania [synteza, nietestowane]
```
BOTTOM LINE: <answer in 1–3 sentences> | STATUS: done / partial / blocked
DECISION NEEDED: <only if blocked: the exact decision, or "none">
FINDINGS (facts, each with source): ...
ASSESSMENT (my inference, kept apart from facts): ...
DECISIONS I MADE / ASSUMPTIONS: ...
NOT DONE / OPEN QUESTIONS / CONTINGENCIES (if X then Y): ...
HOW VERIFIED: <tests run, sources cross-checked>
ARTIFACTS: <paths/ids>
NEXT ACTIONS (owner): ...
```

## Tryb 2: status długiego zadania (SITREP)
```
AS OF: <timestamp> | REF: <previous report>
BOTTOM LINE: on track / at risk / blocked
DONE SINCE LAST: ... | IN PROGRESS: ... | DEVIATIONS FROM PLAN: ...
ISSUES BEYOND MY AUTHORITY: ...
NEXT REPORT: <when / on what event>
```

## Zasady
1. Pierwsza linia odpowiada na pytanie, z którym agent został wysłany.
2. Fakty (ze źródłem) i oceny (własne) w osobnych polach. Te same nazwy co w `icd203-uncertainty`: FINDINGS = FACT, ASSESSMENT = JUDGMENT.
3. Pole „decyzje, które podjąłem” jest obowiązkowe: żaden format medyczny go nie ma, a dla agentów jest kluczowe (Cognition: „actions carry implicit decisions”).
4. Puste pole wpisz jako „none”, nie pomijaj.
5. Blokada wraca w tym formacie: STATUS: blocked + DECISION NEEDED. Pełny SBAR pisze dopiero ten, kto eskaluje do człowieka.
6. Odbiorca streszcza raport jednym zdaniem i porównuje je z celem zadania - to odpowiednik „syntezy przez odbiorcę” z I-PASS. Samo sprawdzenie, że pola są wypełnione, to za mało.

## Ograniczenia
Brak badań porównujących swobodny handoff między LLM-ami z handoffem BLUF/I-PASS. W studium przypadku ChatDev (taksonomia MAST) zmiana ról i przepływu dała +9,4%, a krok weryfikacji celu +15,6%. To jeden system, wynik nie jest ogólny, ale wskazuje, że szablon bez weryfikacji daje mało.

## Źródła
- https://en.wikipedia.org/wiki/BLUF_(communication)
- https://pubmed.ncbi.nlm.nih.gov/25372088/
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://cognition.com/blog/dont-build-multi-agents
- https://arxiv.org/html/2503.13657v3
