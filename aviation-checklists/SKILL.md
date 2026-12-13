---
name: aviation-checklists
description: Designs checklists for agents and people following aviation practice - DO-CONFIRM or READ-DO mode, a pause point, 5–9 critical items written as checkable states. Use when asked to "design a checklist", "make a pre-release checklist", "write a runbook", "emergency procedure", "checklist for the team", "what to check before a commit". Do not use for executing an irreversible action (irreversible-action has ready-made lists).
license: MIT
---

# Designing checklists: DO-CONFIRM and READ-DO

A NASA report (Degani and Wiener, NASA CR-177549, 1990) cites improper use or omission of checklists as a cause or factor in several accidents. Barshi et al. (NASA TM 2016): the execution mode is part of the procedure's design, and cross-checking by two people is more robust. The mode distinction comes from "The Checklist Manifesto" (Gawande) - known from a secondary source, not verified in the original:

| Mode | How it works | When |
|---|---|---|
| **DO-CONFIRM** | do from memory, confirm the list at a pause point | routine work; a short list before an irreversible step |
| **READ-DO** | read an item, do it, next | rare procedures: disaster recovery, production migration |

## Design rules
1. Choose the mode and name it in the heading.
2. Define the pause point (e.g. "before `git push`", "before `terraform apply`").
3. 5–9 items [from a secondary source]. Only critical and commonly skipped ones.
4. Each item is a checkable state ("tests passed: N/N"), not something to consider ("think about tests").
5. Short sentences, state or verb first (`ste-writing-style`).
6. An item that cannot be met = stop and report, not skip.
7. Every item must be satisfiable at the pause point. Do not list steps that come later in the procedure.
8. For an agent: require the list to be written out with a result per item, instead of "checked everything".
9. An agent that writes its own checklist and ticks it off controls itself weakly. Design critical lists in advance and have a second agent or a person check them.

## Template
```
## <Name> — DO-CONFIRM | pause: <moment>
- [ ] <state 1> — result: ...
- [ ] <state 2> — result: ...
If any item is not met: STOP and report (bluf-report or sbar-escalation).
```

## Example: before a release (DO-CONFIRM, pause before `git tag`)
```
- [ ] Tests: all passed (give the count)
- [ ] Changelog has an entry for this version
- [ ] Migrations reviewed and reversible, or backed up
- [ ] Rollback command known and recorded
- [ ] No secrets in the diff or logs
- [ ] Version in code = version in tag
```

## Limitations
No studies on LLM agents. An overlong checklist gets ticked without reading - by people and by models.

## Sources
- https://ntrs.nasa.gov/citations/19910017830
- https://hsi.arc.nasa.gov/publications/Barshi_Procedure_Checklist_Design_NASA_TM_2016.pdf
- https://grahammann.net/book-notes/the-checklist-manifesto-atul-gawande
