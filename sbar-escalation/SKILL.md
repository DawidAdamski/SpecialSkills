---
name: sbar-escalation
description: Formats an escalation from an agent to a person (asking for a decision, approval, or help when blocked) using clinical SBAR - Situation, Background, Assessment, Recommendation/Request - with the ask and deadline on the first line. Silence is never approval. Has an execution mode and a design mode. Use when asked "how should the agent ask for a decision", "escalation format", "I'm blocked and need a decision", "write an escalation to my manager", "how should my agent escalate". Do not use for a report on completed work (bluf-report) or an analysis for readers outside the task (minto-report).
license: MIT
---

# Escalation to a person: SBAR

SBAR (Situation, Background, Assessment, Recommendation) came from the US Navy, was adopted in healthcare by Kaiser Permanente and is promoted by IHI. It forces the reporter to give **their own assessment** and **a concrete request**: the agent does not "dump the problem", it says what it needs.

## Execution mode
1. First line (bottom line up front): exactly what I need and by when.
2. **S** - what happened, where I am stuck, severity (blocking / slowing / for information).
3. **B** - the task, what I already tried, state relevant to the decision (links, IDs). Briefly.
4. **A** - my diagnosis of the cause and the options with the risk of each. Keep it apart from the facts.
5. **R (Recommendation / Request)** - the exact decision or permission I need, and what I will do if there is no answer.
6. **The no-answer plan** may contain only: waiting, a safe stop, escalating to another person, or a reversible step I am already authorized to take. Never an irreversible action or a production rollback. Silence is never approval.
7. One escalation = one decision. Several decisions → several messages or a numbered list.
8. Give options so they can be answered in one word ("A / B / stop").

### Template [synthesis, untested]
```
[DECISION NEEDED by <when>] <the ask in one line>
S – Situation: what happened or where I am stuck; severity
B – Background: the task, what I tried, relevant state (links)
A – Assessment: my read of the cause and the options, with risks
R – Recommendation / Request: the exact decision or permission I need.
    If there is no answer: <wait / safe stop / escalate to X / reversible step I am already authorized for>.
Silence is never approval.
```

### Example
```
[DECISION NEEDED by 14:00] May I restart the production database outside the maintenance window?
S – The migration is stuck on a lock on the orders table; orders have failed since 12:40. Severity: blocking.
B – Migration add_index started at 12:35. Killing the session did not release the lock.
A – Most likely a hanging transaction from the reporting batch. Options: (A) restart the database, ~3 min downtime;
    (B) wait for the timeout, up to 60 min; (C) roll back the migration, risk of an inconsistent index.
R – I recommend A. With no answer by 14:00: I wait for the timeout (B), escalate to the on-call DBA,
    and do not restart or roll back.
```

## Design mode
Paste the template above into the target agent's system prompt with this sentence: `With no answer, hold or take only a reversible step you are already authorized for. Never treat silence as approval.` Tell the agent whom to escalate to second.

## Limitations
Systematic review (BMJ Open 2018, 11 studies): the evidence for SBAR is moderate, and 9 of the 11 studies were weak. No studies on LLMs.

## Sources
- https://stg.ihi.org/sites/default/files/2023-10/SBARTechniqueforCommunication.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6112409
