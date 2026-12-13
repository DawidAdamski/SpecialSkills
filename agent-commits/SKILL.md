---
name: agent-commits
description: Writes commits and changelogs following Conventional Commits 1.0.0 and Keep a Changelog 1.1.0, with a SemVer mapping and Lore-style rationale trailers (Constraint, Rejected, Tested/Not-tested) so the next agent session knows "why". Use when asked to "write a commit", "commit message", "changelog", "release notes", "what version after these changes". Do not use for describing an incident (agent-postmortem).
license: MIT
---

# Commits and changelogs for agents

- **Conventional Commits 1.0.0**: `type(scope)!: description`, optional body and footer. The spec requires the types `feat` and `fix`; others (docs, refactor, test, chore, perf, ci, build) are convention. `!` or a `BREAKING CHANGE:` footer = breaking change.
- **SemVer**: `fix` → PATCH, `feat` → MINOR, breaking change → MAJOR.
- **Keep a Changelog 1.1.0**: a changelog for humans, newest version first, an `[Unreleased]` section, groups Added / Changed / Deprecated / Removed / Fixed / Security, ISO dates.
- **Lore** (proposal, arXiv 2026): git trailers carrying rationale, because the next agent session mostly lacks the "why". No evaluation results.

## Rules - commits
1. Subject up to ~72 characters, imperative mood, no full stop (a git convention, not a CC requirement): `fix(auth): retry token refresh once on 401`.
2. One commit = one logical change. Do not mix a refactor with a fix.
3. Body: what and why, not how (the diff shows how).
4. Rationale trailers when the decision is not obvious:
   - `Constraint:` the constraint that forced the solution
   - `Rejected:` a rejected alternative and why
   - `Tested:` / `Not-tested:` what was checked and what was not
   - `Directive:` guidance for future changes in this place
5. Do not invent tests. If nothing was run - `Not-tested:`.
6. No secrets, personal data or pasted logs with tokens.
7. Do not commit or push unless the requester asks. Write the message and show it.

## Example
```
fix(sync): skip iCloud events without UID

iCloud CalDAV returns recurring exceptions without UID; the sync
crashed on dict lookup and stopped the whole run.

Constraint: cannot change the iCloud feed
Rejected: generating synthetic UIDs — breaks dedup across runs
Tested: unit test for missing UID, manual run on one calendar
Not-tested: shared calendars
```

## Rules - changelog
1. Entries for users, not a list of commits.
2. New changes go under `[Unreleased]`; on release → `## [1.4.0] - 2026-12-13`.
3. `Security` always separate and explicit.

## Limitations
Conventional Commits does not say "why" - hence the trailers. Lore is an unmeasured proposal; treat the trailers as good practice, not a proven standard.

## Sources
- https://www.conventionalcommits.org/en/v1.0.0/
- https://keepachangelog.com/en/1.1.0/
- https://semver.org/
- https://arxiv.org/pdf/2603.15566
