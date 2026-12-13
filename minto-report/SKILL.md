---
name: minto-report
description: Structures an analysis, recommendation or final report for readers outside the task using the Minto Pyramid Principle (conclusion first, then arguments, SCQ opening) and splits problems MECE (mutually exclusive, collectively exhaustive). Use when asked for a "recommendation for the board", "an analysis with a conclusion", "structure the argument", "Minto pyramid", "MECE", "split this problem into non-overlapping parts". Do not use for a report on completed work for the requester (bluf-report) or asking for a decision now (sbar-escalation).
license: MIT
---

# Minto Pyramid + MECE

- **Pyramid Principle** (Barbara Minto, McKinsey): the summarising idea first, then the ideas that support it. Each level summarises the level below.
- **SCQ** opening: Situation (what the reader already knows), Complication (what changed), Question (what the document answers) → Answer.
- **MECE**: groups that are Mutually Exclusive and Collectively Exhaustive.

## Who reads it
Someone outside the task who has to understand the conclusion and accept or reject it: a board, a client, a team. A report on completed work for the requester → `bluf-report`.

## Procedure - report
1. Write the question the report answers (Q).
2. Write the answer in 1–2 sentences. That is the first paragraph.
3. List the supporting arguments (usually a few; "3–5" is a [synthesis], not a Minto rule). Check MECE.
4. Under each argument: evidence, numbers, sources. For uncertain judgments use the scale from `icd203-uncertainty`.
5. At the end: caveats, gaps, next steps.
6. Test: does someone who reads only the first paragraph and the headings know the conclusion?

## Procedure - MECE split
Also used by `chain-delegation` and `chain-research`.
1. Choose one axis of division (process stage, region, risk type). Do not mix axes on one level.
2. ME test: would any item fall into two parts? CE test: is anything missing?
3. Use "other" only if really needed, and say what goes there.

## Report template
```
# <Title = the conclusion, not the topic>
<Answer in 1–2 sentences. SCQ in one paragraph if the reader needs context.>
## <Argument 1 as an assertion>
<evidence>
## <Argument 2> ...
## Caveats and gaps
## Next steps (who, what)
```

## Limitations
MECE does not remove irrelevant items: a split can be complete and still contain things that do not matter. The pyramid fits exploratory texts without a single conclusion poorly. No studies on LLMs; this is consulting practice.

## Sources
- https://lethain.com/pyramid-principle/
- https://en.wikipedia.org/wiki/MECE_principle
