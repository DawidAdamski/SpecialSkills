---
name: skill-authoring
description: Designs and reviews Agent Skills (SKILL.md) following the specification and progressive disclosure - a trigger description with "use when" and "do not use for" phrases, a body under 500 lines, details in references/ one level deep, trigger tests. Use when asked to "write a skill", "turn this into a skill", "SKILL.md", "my skill doesn't fire", "my skill is too long", "review my skills". Do not use for repository instruction files (agents-md).
license: MIT
---

# Skill authoring: progressive disclosure

Agent Skills (Anthropic, October 2025; an open standard since December 2025) work in three layers:
1. **Metadata** (`name`, `description`, ~100 tokens) - always in context; decides whether the skill fires.
2. **SKILL.md body** - loaded when the skill is needed; under ~5,000 tokens and 500 lines.
3. **Files in `references/`, `scripts/`, `assets/`** - loaded on demand, at most one level deep.

This is Information Mapping's "accessible detail" applied to the context window [synthesis].

## Rules - frontmatter
1. `name`: lowercase letters, digits and hyphens, ≤ 64 characters, no double hyphens, no leading or trailing hyphen, **equal to the folder name**.
2. `description` (≤ 1,024 characters) says **what it does, when to use it and when not to**. Include the phrases users actually type, in their language, plus "Do not use for … (use X)".
3. The description does not promise more than the skill does, and does not repeat other skills' phrases.
4. Optional: `license`, `compatibility` (environment requirements), `metadata`.

## Rules - body
1. Open with 1–3 sentences: what the method is and why it works.
2. Sections as needed: rules, procedure, template or example, limitations, sources.
3. Numbered, checkable rules in short sentences (`ste-writing-style`).
4. Hard limits with a reason, no shouting in capitals (`rfc2119-keywords`).
5. One template and one concrete example beat five variants. Agents learn from examples more than from caveats - an example must not contradict the rules.
6. Long tables and catalogues → `references/<topic>.md`, with one sentence in SKILL.md on when to read them.
7. Deterministic steps (validation, conversion) → a script in `scripts/`.
8. Mark what is proven and what is synthesis.
9. Refer to other skills by name and add a "Requires skills" section if the skill does not work without them.
10. A behavioural skill (something the agent must do by itself while acting) needs a design mode with a snippet for the system prompt, because nobody types a trigger phrase at the moment of action.

## Reviewing a skill
1. Does `description` contain real phrases, "when" and "do not use for"? Does it duplicate another skill?
2. Is `name` equal to the folder name? Run `skills-ref validate <folder>` if available.
3. Count the lines. Over 500 → move details to `references/`.
4. Is every rule checkable? Does the example match the rules?
5. Trigger test: 3–5 requests that should fire the skill and 2–3 that should not (`gherkin-evals`). Record the results.

## Template
```
---
name: <verb-noun-kebab-case>
description: <What it does>. Use when asked "<phrase 1>", "<phrase 2>". Do not use for <X> (<other-skill>).
license: MIT
---
# <Name>
<1–3 sentences: what it is and why it works>
## Rules
## Procedure
## Template / Example
## Limitations
## Sources
```

## Limitations
No independent evaluation of how well Skills work. Quality depends mostly on the trigger description - test it.

## Sources
- https://agentskills.io/specification
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
