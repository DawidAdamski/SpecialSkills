# Changelog

All notable changes to this project are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `lex` plugin (`plugins/lex/`, in Polish): research on Polish law with three independent checking agents, installed through the new `.claude-plugin/marketplace.json`. It requires the third-party `prawo-pl-eli` plugin.
- README and slides: the plugin and what plugins and some skills need to run.

## [0.3.0] - 2026-12-30

### Added
- `readable-code` in both editions: rules for code that a person can review (from the Linux kernel process), reference files for Python, Go, Rust, C++, ANSI C, Java, C#, Lua, TypeScript and JavaScript, and `scripts/check.py` for syntax, format, lint and readability checks. It follows the project's ruff and mypy configuration and exclusions, checks Python function length in lines and the number of locals, and prints totals when it shortens output.
- `scripts/test_readable_code.py`: a smoke test of the checker (clean code, syntax error, lint problem for each language).
- Three trigger-eval cases for `readable-code` per edition.
- `bug-history-guardrails` in both editions: turns past bugs into CI checks (types, lint rules, CI scripts, small tests), with `scripts/backtest.py`, which runs each check before and after the real fix, on holdout bugs and on recent commits. Tried on three projects; the results are in the README.
- `scripts/test_backtest.py`: a smoke test of the backtest on a generated repository.
- Three trigger-eval cases for `bug-history-guardrails` per edition.
- Trigger-eval run with 91 English requests (Qwen4-35B-A3B GGUF, local): 91/91. The Polish edition was not run.

### Fixed
- The Slides workflow pins Marpit 3.2.3, because 3.2.4 breaks the build.

## [0.2.1] - 2026-12-16

### Added
- First trigger-eval results (`evals/results/`): 85/85 for both editions with Claude Sonnet as router, with the method and its limitations.
- `run_triggers.py --export-input` and `--answers` to run the evals with a model outside the API mode.
- `slides/README.md` with local build instructions.
- Trigger-eval results with a local open-weights router (Qwen4-35B-A3B, 4-bit): 84/85 en, 85/85 pl.

### Changed
- `chain-delegation`: the description now sends "what format should subagents report in" to `bluf-report`. Found by the Qwen4 eval run.

## [0.2.0] - 2026-12-14

### Added
- Three skills in both editions: `prompt-injection-guard` (OWASP LLM01, lethal trifecta, Agents Rule of Two, spotlighting), `clarify-or-proceed` (when to ask a clarifying question and when to proceed with a stated assumption) and `decision-record` (Architecture Decision Records after Nygard and MADR).
- Trigger evals in `evals/`: 85 cases per edition, a runner that asks a model which skill it would load, and a manual "Trigger evals" workflow.
- Validation on every push and pull request: the official Agent Skills validator (`skills-ref`) and `scripts/check_skills.py` (editions in sync, references, unique trigger phrases, "do not use" in every description). Releases run the same checks first.
- Slide deck (`slides/deck.md`, Marp), published on GitHub Pages by the Slides workflow: for every skill, what it is based on, why it makes a good skill, and an example with its result.
- Glossary of field names (FINDINGS/FACT, ASSESSMENT/JUDGMENT) in both READMEs.

### Changed
- `admiralty-source-grading`, `chain-research`, `rag-ready-notes` and `context-handoff` point to the new skills where they apply.
- README describes the section layout of skills accurately.

## [0.1.1] - 2026-12-14

### Changed
- Edition bundles now contain each skill as its own `<skill>.zip` (zip of zips), next to README, LICENSE, NOTICE and CHANGELOG, so every skill can be uploaded straight from the bundle.

## [0.1.0] - 2026-12-13

### Added
- 19 single skills that adapt standards from aviation, intelligence analysis, the military, healthcare, requirements engineering and technical documentation to AI agents: `irreversible-action`, `aviation-checklists`, `two-challenge-pushback`, `agent-postmortem`, `ears-requirements`, `gherkin-evals`, `rfc2119-keywords`, `subagent-brief`, `bluf-report`, `context-handoff`, `sbar-escalation`, `minto-report`, `icd203-uncertainty`, `admiralty-source-grading`, `rag-ready-notes`, `skill-authoring`, `agents-md`, `agent-commits`, `ste-writing-style`.
- 3 chain skills: `chain-spec-with-tests`, `chain-delegation`, `chain-research`.
- English edition (main, repository root) and Polish edition (`pl/`) with the same skill names.
- MIT licence, NOTICE with trademark and source attribution, and a disclaimer.
- Automatic releases: on every push to `main`, GitHub Actions publishes the newest CHANGELOG version as a downloadable release (one zip per edition, one zip per English skill, checksums) if it does not exist yet.

### Known limitations
- Prompt snippets, templates and trigger descriptions have not been evaluated on any model.

[Unreleased]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.2.1...v0.3.0
[0.2.1]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/DawidAdamski/SpecialSkills/releases/tag/v0.1.0
