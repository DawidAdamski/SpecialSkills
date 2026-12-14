---
name: context-handoff
description: Writes a summary for handing context to the next session, another agent, or for context-window compaction - goal and plan, decisions with reasons, state of work, unresolved bugs, exact details, next step. Use when asked to "summarise before compaction", "before the context runs out", "hand the work over to the next session", "a note so we can continue tomorrow", "handoff to another agent". Do not use for a report to the requester (bluf-report) or an escalation (sbar-escalation).
license: MIT
---

# Context handoff (compaction, session-to-session)

The reader is **the next instance of the agent**, which cannot see the current conversation. That makes it a different document from a report for the requester.

- **Anthropic** (context engineering): compaction should keep architectural decisions, unresolved bugs and implementation details, and drop redundant tool output.
- **Cognition**: "actions carry implicit decisions". A successor that does not know its predecessor's decisions builds inconsistent parts. Compressing history is hard, so write decisions down explicitly.
- **I-PASS**: contingency plans ("if X, then Y") and synthesis by the receiver.

## Template [synthesis, untested]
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

## Rules
1. Record decisions and rejected options. They are the first to be lost, and their absence breaks consistency. Decisions that must outlive the task go into the repository as ADRs (`decision-record`).
2. Details verbatim: paths, IDs, commands, version numbers. No "that file", "the bug".
3. Pass on user approvals with their scope ("approved deleting 3 files in /tmp"), never as a general "the user agreed". An approval does not carry over to new actions.
4. Do not copy tool output wholesale. Record the conclusion and where the full output lives.
5. No secrets or tokens.
6. The successor starts by summarising the handoff in one sentence and checking it against the goal.

## Limitations
No studies compare this template with unstructured compaction. The rules come from Anthropic's and Cognition's practice.

## Sources
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://cognition.com/blog/dont-build-multi-agents
- https://pubmed.ncbi.nlm.nih.gov/25372088/
