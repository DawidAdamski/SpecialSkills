---
name: subagent-brief
description: Writes one brief for one subagent or another model, modelled on Anthropic's fields (objective, output format, tools, boundaries), Commander's Intent and the SMEAC order - with inherited hard limits and the return format pasted in. Use when asked to "write a prompt for a subagent", "brief for an agent", "hand this off to another model", "write the instructions to delegate this task". Do not use for designing a whole multi-agent flow with result intake (chain-delegation).
license: MIT
---

# Subagent brief

Modelled on three sources:
- **Anthropic** (multi-agent research system): a subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries. Vague briefs led to duplicated work.
- **Commander's Intent** (ADP 6-0): the purpose of the operation and the desired end state. The order states the result, not the method.
- **SMEAC / five-paragraph order**: Situation, Mission, Execution, Admin/Logistics, Command/Signal. Mapping [synthesis]: Execution = INTENT + SCOPE, Admin/Logistics = TOOLS + budget, Command/Signal = REPORT + ABORT.

Cognition adds: "actions carry implicit decisions" - the subagent must know the decisions already made.

## Template [synthesis, untested]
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

## Rules
1. Mission in one sentence.
2. Intent = purpose + end state. It gives freedom of method, but only within HARD LIMITS.
3. The parent's hard limits pass to the subagent. A subagent never gets more authority than its requester.
4. **Paste** the return format into the brief. A subagent usually does not have the parent's skills, so "use bluf-report" is not enough.
5. List decisions already made explicitly.
6. Give steps only where the procedure is fixed. Elsewhere the goal is enough.
7. Before sending, check: can the task be done without follow-up questions? Is it clear when to stop?

## Limitations
No source applies the full SMEAC format as an LLM brief - the mapping is a synthesis. Beware of "military theatre": the fields have to carry content. Anthropic's multi-agent system used ~15× more tokens than chat.

## Sources
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://cognition.com/blog/dont-build-multi-agents
- https://irp.fas.org/doddir/army/adp6_0.pdf
- https://en.wikipedia.org/wiki/Five_paragraph_order
