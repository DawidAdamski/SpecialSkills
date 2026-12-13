---
name: bluf-report
description: Formats a report on a completed task (subagent to orchestrator, agent to requester) and a status update for long tasks using BLUF + I-PASS + SITREP - bottom line first, facts kept apart from assessment, decisions made and open items stated, status done/partial/blocked. Use when asked about "subagent output format", "report on the finished task", "summarise what you did", "task status for the agent", "SITREP". Do not use for asking for a decision (sbar-escalation), analysis for readers outside the task (minto-report) or handing context to the next session (context-handoff).
license: MIT
---

# Task report: BLUF + I-PASS (+ SITREP)

- **BLUF** (US Army, AR 25-50): Bottom Line Up Front - the main conclusion in the first sentence.
- **I-PASS** (healthcare): illness severity, action list, contingency plans ("if X, then Y") and synthesis by the receiver. NEJM 2014 (9 hospitals, 10,740 admissions): −23% medical errors and −30% preventable adverse events, with no longer handoffs. The study tested a bundle (template + training + observation), not the template alone.
- **SITREP**: fixed order, timestamp, reference to the previous report, deviations from plan.
- **Anthropic**: a subagent returns a condensed result, usually 1,000–2,000 tokens; bulky output goes to files.

## Who reads it
The person (or orchestrator) who gave the task. If the reader has to decide now → `sbar-escalation`. If it is an analysis for someone outside the task → `minto-report`.

## Mode 1: task report [synthesis, untested]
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

## Mode 2: status of a long task (SITREP)
```
AS OF: <timestamp> | REF: <previous report>
BOTTOM LINE: on track / at risk / blocked
DONE SINCE LAST: ... | IN PROGRESS: ... | DEVIATIONS FROM PLAN: ...
ISSUES BEYOND MY AUTHORITY: ...
NEXT REPORT: <when / on what event>
```

## Rules
1. The first line answers the question the agent was sent with.
2. Facts (with sources) and assessments (your own) go in separate fields. Same names as in `icd203-uncertainty`: FINDINGS = FACT, ASSESSMENT = JUDGMENT.
3. "Decisions I made" is mandatory: no clinical format has it, and for agents it is crucial (Cognition: "actions carry implicit decisions").
4. Write an empty field as "none"; do not drop it.
5. A blocker comes back in this format: STATUS: blocked + DECISION NEEDED. A full SBAR is written by whoever escalates to a person.
6. The receiver summarises the report in one sentence and compares it with the task's goal - the equivalent of I-PASS receiver synthesis. Checking that fields are filled in is not enough.

## Limitations
No studies compare free-form handoffs between LLMs with BLUF/I-PASS handoffs. In the ChatDev case study (MAST taxonomy), changing roles and workflow gave +9.4% and adding a goal-verification step +15.6%. That is one system and not a general result, but it suggests a template without verification adds little.

## Sources
- https://en.wikipedia.org/wiki/BLUF_(communication)
- https://pubmed.ncbi.nlm.nih.gov/25372088/
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://cognition.com/blog/dont-build-multi-agents
- https://arxiv.org/html/2503.13657v3
