---
name: agents-md
description: Writes or trims AGENTS.md / CLAUDE.md for a repository following research results - only non-obvious conventions, commands, non-functional requirements and known pitfalls, gathered from people and history, not from a repo scan. Use when asked to "write AGENTS.md", "write CLAUDE.md", "an instruction file for the agent in this repo", "the agent doesn't know the project conventions", "slim down CLAUDE.md". Do not use for knowledge notes (rag-ready-notes) or skills (skill-authoring).
license: MIT
---

# AGENTS.md / CLAUDE.md - only what the agent cannot infer

AGENTS.md (Agentic AI Foundation / Linux Foundation, 60k+ projects) is a README for agents: Markdown with no required fields; the nearest file in the directory tree applies. Claude Code reads CLAUDE.md - if you use both, have one point to the other.

## What the data says
- **ETH Zurich (arXiv 2602.11988)**: LLM-generated context files did not improve agent success and raised cost by ~20–23%. Human-written files gave a small, statistically insignificant gain. Repository overviews did not help agents find files faster. The authors recommend only non-obvious conventions and non-functional requirements. The detailed figures (−0.5% to −2%, +2.4%) come from research notes, not the abstract - check the paper's tables before quoting them.
- **"Agent READMEs" (2,303 files)**: hard to read (median Flesch 16.6 for CLAUDE.md); only 14.5% address security.

## Where the content comes from (the core of this skill)
The study says a model-written file from a repo scan does not help. So:
1. **Ask a person** about conventions that differ from defaults, prohibitions ("do not touch …") and non-functional requirements.
2. **Take pitfalls from history**: postmortems, reverts, code-review comments, fixes agents keep needing.
3. **Verify commands by running them** (single test, full suite, lint). Do not write down a command that failed.
4. **Add nothing from a repo scan alone.** If something can be read from the code or the language's conventions, the agent will read it too.

## What to include
- Commands: build, test (one file / all), lint, local run.
- Conventions that differ from defaults.
- Non-functional requirements: security, performance, compliance, what not to touch.
- Pitfalls from history.
- Working rules: commits (`agent-commits`), PR instead of push, when to ask.

## What to leave out
Architecture overviews and directory listings, anything obvious from the code, generic advice ("write clean code"), secrets and environment data.

## Template
```
# AGENTS.md
## Commands
- Test one file: `...` | All tests: `...` | Lint: `...`
## Conventions (non-obvious only)
## Do not touch
- `<path>` — <reason>
## Security & non-functional
## Known pitfalls
```

## Trimming an existing file
1. Test each line: "would the agent get it wrong without this?" No → delete.
2. Architecture overview → delete or keep one sentence.
3. Add what is missing: test commands, security, pitfalls.

## Limitations
This skill asks a model to write the file, and the cited study says model-written files do not help. The answer is the procedure for gathering content from people and history - without it, the skill does what the study advises against. Measure the effect on your repo: compare tasks with and without the file.

## Sources
- https://agents.md/
- https://arxiv.org/html/2602.11988
- https://arxiv.org/html/2511.12884v1
