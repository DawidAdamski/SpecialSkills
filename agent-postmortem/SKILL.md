---
name: agent-postmortem
description: Writes a blameless postmortem for a failure of an AI agent or automation, following the Google SRE layout - impact, trigger, systemic causes, detection, a timeline at tool-call level, owned action items. Use when asked "the agent broke something", "incident analysis for the agent", "postmortem", "what went wrong with the automation", "RCA", "why did the agent do that". Do not use for an ongoing task report (bluf-report) or for asking for a decision during an incident (sbar-escalation).
license: MIT
---

# Blameless postmortem for an agent

Google SRE: a postmortem describes the system, not culprits. For an agent this means "the model was dumb" is not a cause - you look for what in the prompt, tools, permissions, data and gates allowed the error. The section layout follows the example postmortem in the Google SRE book (CC BY-NC-ND 4.0).

## Template
```
# Postmortem: <short description> — <date>
Status: draft / reviewed | Author: ... | Severity: ...

## Summary
<2–3 sentences: what happened, impact, whether it is fixed>
## Impact
What was wrong or lost, who was affected, for how long, cost (tokens, money, data).
## Trigger
The specific event that started the failure (message, input data, prompt or model change).
## Root causes and contributing factors
- Prompt / instructions: ...
- Tools and their descriptions: ...
- Permissions / missing gate: ...
- Data and context (e.g. prompt-injected content, outdated document): ...
- Missing verification / eval: ...
## Detection
Who or what detected it, after how long, whether an alert fired.
## Resolution
What was done to restore the state.
## Timeline (tool-call level)
| time | step | agent tool call / decision | result |
## Action items
| action | type (prevent / detect / mitigate) | owner | due |
## Lessons learned
What went well | What went wrong | Where we got lucky
```

## Rules
1. Build the timeline from tool-call logs, not from memory or the agent's own summary.
2. Multiple causes; do not force a single "root cause".
3. Every cause → at least one action item. Prefer structural changes (a gate, a permission, an eval) over "we'll add a sentence to the prompt". [synthesis] In the ChatDev case study (MAST), changing roles and workflow gave only +9.4%; that is one system, but the direction is clear.
4. Add a Gherkin scenario reproducing the failure to the eval set (`gherkin-evals`).
5. "Where we got lucky" is mandatory - it shows near misses.
6. Before sharing, redact secrets, tokens and personal data from the timeline and quotes (`[REDACTED]`).

## Limitations
Without tool-call-level logs a postmortem is guesswork. If you do not have them, the first action item is to turn them on.

## Sources
- https://sre.google/sre-book/example-postmortem/
- https://arxiv.org/html/2503.13657v3
