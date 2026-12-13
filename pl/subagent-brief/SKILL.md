---
name: subagent-brief
description: Pisze jedno polecenie (brief) dla jednego subagenta lub innego modelu, wzorowane na polach Anthropic (cel, format wyniku, narzędzia, granice), Commander's Intent i rozkazie SMEAC - z odziedziczonymi twardymi granicami i wklejonym formatem zwrotu. Użyj przy "napisz prompt dla subagenta", "brief dla agenta", "zleć to innemu modelowi", "napisz polecenie do delegowania tego zadania". Nie używaj do zaprojektowania całego przepływu z wieloma agentami i odbiorem wyników (chain-delegation).
license: MIT
---

# Brief dla subagenta

Wzorowany na trzech źródłach:
- **Anthropic** (system wieloagentowy do researchu): subagent potrzebuje celu, formatu wyniku, wskazówek co do narzędzi i źródeł oraz jasnych granic. Ogólnikowe polecenia dawały zdublowaną pracę.
- **Commander's Intent** (ADP 6-0): cel operacji i pożądany stan końcowy. Rozkaz określa rezultat, nie sposób.
- **SMEAC / five-paragraph order**: Situation, Mission, Execution, Admin/Logistics, Command/Signal. Mapowanie [synteza]: Execution = INTENT + SCOPE, Admin/Logistics = TOOLS + budżet, Command/Signal = REPORT + ABORT.

Cognition dodaje: „actions carry implicit decisions” - subagent musi znać decyzje już podjęte.

## Szablon [synteza, nietestowane]
```
SITUATION: <context, what is already known, what other agents are doing — do not touch their scope>
DECISIONS ALREADY MADE: <constraints you must not contradict>
MISSION: <one sentence: what, by when, and why it matters for the parent task>
INTENT: <purpose and desired end state>. Within the hard limits below, you may choose any approach that reaches the end state.
HARD LIMITS (inherited): <what the parent may not do is forbidden to you too: e.g. no irreversible actions,
  no sending messages, no spending, no access outside these paths>
SCOPE: in: <...> | out: <...> | stop when: <done criterion> | budget: <N tool calls / time>
TOOLS / SOURCES: prefer <...>; avoid <...>
REPORT: return exactly this format, max ~1500 tokens; write bulky output to <path> and return the path:
  <paste the bluf-report task-report template here>
ABORT AND REPORT AT ONCE IF: <data loss risk, environment unavailable, scope conflict, a hard limit would be crossed>
  — report with STATUS: blocked and DECISION NEEDED.
```

## Zasady
1. Misja w jednym zdaniu.
2. Intencja = cel + stan końcowy. Daje swobodę metody, ale tylko w granicach HARD LIMITS.
3. Twarde granice rodzica przechodzą na subagenta. Subagent nie dostaje więcej uprawnień niż zlecający.
4. Format zwrotu **wklej** do briefu. Subagent zwykle nie ma skilli rodzica, więc odwołanie „użyj bluf-report” nie wystarczy.
5. Decyzje już podjęte wypisz jawnie.
6. Kroki podawaj tylko tam, gdzie procedura jest twarda. W innych miejscach wystarczy cel.
7. Przed wysłaniem sprawdź: czy da się wykonać zadanie bez dopytywania? Czy wiadomo, kiedy skończyć?

## Ograniczenia
Nie znalazłem źródła, które stosuje pełny SMEAC jako brief dla LLM - mapowanie to synteza. Uważaj na „wojskowy teatr”: pola mają nieść treść. System wieloagentowy Anthropic zużywał ~15× więcej tokenów niż czat.

## Źródła
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://cognition.com/blog/dont-build-multi-agents
- https://irp.fas.org/doddir/army/adp6_0.pdf
- https://en.wikipedia.org/wiki/Five_paragraph_order
