---
name: chain-delegation
description: A chain for delegating work to several subagents - deciding whether to delegate, a MECE split, briefs with inherited limits, one return format, intake with a fact check, synthesis, and escalation when blocked. Use when asked to "split this across agents", "design a multi-agent system", "orchestrator and subagents", "delegate and collect the results", "multi-agent workflow". Do not use for writing a single brief for one subagent (subagent-brief) or for choosing the format subagents report back in (bluf-report).
license: MIT
---

# Chain: delegation

Order: **MECE split → subagent-brief → bluf-report (format inside the brief) → intake → synthesis → sbar-escalation when blocked**.
Goal: subagents do not duplicate work, share the same decisions and limits, return in one format, and the orchestrator checks content as well as form.

## Steps
1. **Whether to delegate.** Default to a single agent (Cognition). Delegate only independent subtasks that do not need shared, ongoing decisions.
2. **MECE split.** One axis (vendor, region, stage). Exclusivity test: would any item fall into two parts? Exhaustiveness test: is anything missing? (details in `minto-report`).
3. **Briefs** - `subagent-brief`, one per subtask. Each gets the same "decisions already made", the same HARD LIMITS (inherited from the orchestrator) and non-overlapping scopes.
4. **Return format** - paste the Mode 1 template from `bluf-report` into every brief. Blockers come back in the same format: STATUS: blocked + DECISION NEEDED.
5. **Intake - form.** For each report: all fields filled (empty = "none"), facts have sources, the subagent's decisions do not conflict with others'.
6. **Intake - content.** Summarise the report in one sentence and compare it with the MISSION from the brief. Spot-check at least one key claim or artifact per report (open the source, run the test, look at the file).
7. **Gaps.** Ask the same subagent a follow-up if the environment allows it. If the subagent has already finished, start a new one with a narrower brief. Do not guess missing data.
8. **Synthesis** - combine the reports into one result (`minto-report` for readers outside the task, or `bluf-report` for the requester). Show conflicts between subagents openly.
9. **Escalation** - if a decision exceeds the orchestrator's authority: `sbar-escalation`.

## Output
Briefs (for the log), subagent reports, a list of gaps and conflicts, step-6 check results, the final report.

## Requires skills
`subagent-brief`, `bluf-report`, `minto-report`, `sbar-escalation`. Without them: do steps 3–4 from the templates in the README.

## Risks
Multi-agent systems cost many times more tokens (Anthropic: ~15× compared with chat). In the ChatDev case study (MAST), a goal-verification step gave +15.6%, more than changing roles and workflow (+9.4%); that is one system, but it is why step 6 matters.
