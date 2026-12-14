---
name: decision-record
description: Writes Architecture Decision Records (ADR) following Michael Nygard's format with MADR additions - one decision per file, context, considered options, decision, consequences, status - kept in the repository so later agent sessions do not reopen settled questions. Use when asked to "write an ADR", "record this decision", "architecture decision record", "why did we choose X - write it down", "document the decision in the repo". Do not use for session handoffs (context-handoff), commit messages (agent-commits) or general knowledge notes (rag-ready-notes).
license: MIT
---

# Decision record (ADR)

- **Michael Nygard, "Documenting Architecture Decisions" (2011)** coined the Architecture Decision Record: a short text file per decision with Title, Status, Context, Decision and Consequences, kept with the code.
- **MADR** (Markdown Architectural / Any Decision Records) adds decision drivers, considered options and their pros and cons.

Why it suits agents: every new session starts without memory of earlier reasoning. Cognition's point that "actions carry implicit decisions" applies across sessions too. A record in the repository is the cheapest way to make the decision explicit and stop the next agent from undoing it.

## When to write one
- The decision is hard or expensive to reverse (storage, protocol, framework, data model, security boundary).
- It affects more than one component or team.
- Someone considered and rejected a reasonable alternative.
Small, local, easily reversed choices go into the commit message (`agent-commits`) instead.

## Rules
1. One decision per record. File `docs/adr/NNNN-short-title.md`, numbered in sequence.
2. Title states the decision as a short phrase ("Use PostgreSQL for event storage").
3. Context states the forces as facts: requirements, constraints, what changed. Neutral, no selling.
4. List the considered options, including "do nothing" where it is real, with one line of pros and cons each.
5. Decision in one sentence that starts with "We will…", followed by the main reason.
6. Consequences: positive, negative and neutral, including what becomes harder.
7. Status: Proposed, Accepted, Rejected, Deprecated or Superseded by ADR-NNNN. **An agent writes Proposed**; only a person accepts.
8. Never rewrite an accepted record. A changed decision gets a new record that supersedes the old one, and the old one's status is updated to point to it.
9. Before proposing a change in an area, read the existing records for it and mention any that the change would contradict.

## Template
```
# ADR-NNNN: <decision as a short phrase>

Status: Proposed | Date: YYYY-MM-DD | Deciders: <people or roles>

## Context
<forces, constraints, what changed — as facts>

## Considered options
1. <option> — pros: … / cons: …
2. <option> — pros: … / cons: …

## Decision
We will <decision>, because <main reason>.

## Consequences
- Positive: …
- Negative: …
- Neutral / follow-ups: …
```

## Example
```
# ADR-0007: Skip calendar events without UID during sync

Status: Proposed | Date: 2026-12-13 | Deciders: repository owner; sync agent (author)

## Context
iCloud CalDAV returns recurring-event exceptions without a UID. Sync uses UID for deduplication.
The iCloud feed cannot be changed.

## Considered options
1. Skip events without UID — pros: dedup stays correct / cons: those exceptions are not synced.
2. Generate synthetic UIDs from title + date — pros: events appear / cons: collisions on recurring events, duplicates across runs.

## Decision
We will skip events without UID and log them, because correct deduplication matters more than these rare exceptions.

## Consequences
- Positive: no duplicates across runs.
- Negative: edited single occurrences of recurring iCloud events are missing.
- Follow-up: revisit if iCloud starts returning UIDs (ADR to supersede this one).
```

## Limitations
ADRs only help if they are read: point to `docs/adr/` from AGENTS.md or CLAUDE.md (`agents-md`). No studies measure the effect of ADRs on agent behaviour.

## Sources
- https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- https://adr.github.io/madr/
- https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html
- https://cognition.com/blog/dont-build-multi-agents
