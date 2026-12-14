# Changelog

All notable changes to this project are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Slide deck (`slides/deck.md`, Marp), published on GitHub Pages by the Slides workflow: for every skill, what it is based on, why it makes a good skill, and an example with its result.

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

[Unreleased]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/DawidAdamski/SpecialSkills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/DawidAdamski/SpecialSkills/releases/tag/v0.1.0
