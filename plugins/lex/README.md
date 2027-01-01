# lex — research on Polish law

One agent writes the analysis, three agents with fresh context attack it: `weryfikator` fetches every provision again, `adwokat-diabla` looks for exceptions and counter-arguments, `praktyk` checks that you know what to do. The plugin works in Polish.

## Requirements

| What | Needed? | What for |
|---|---|---|
| Claude Code with plugin support | required | plugin and its three subagents |
| `prawo-pl-eli@gibek-skills` ([jamarpl21/prawo-pl-eli](https://github.com/jamarpl21/prawo-pl-eli), third party, MIT) | required | provisions from the official ELI API of the Sejm |
| `prawo-pl-eureka`, `prawo-pl-cbosa`, `prawo-pl-saos` (same marketplace) | recommended | tax rulings and court judgments at the source; without them these stay unchecked |
| Python 3.8+ | required | scripts of the skills above |
| `pdftotext` (poppler): `brew install poppler` / `apt install poppler-utils` | recommended | reading official PDF texts |
| Network access to the official sources, web search | required | fetching acts and local resolutions |

## Installation

```bash
claude plugin marketplace add jamarpl21/prawo-pl-eli
claude plugin install prawo-pl-eli@gibek-skills
claude plugin marketplace add DawidAdamski/SpecialSkills
claude plugin install lex@specialskills
```

Optional, for rulings: `claude plugin install prawo-pl-eureka@gibek-skills` (same for `prawo-pl-cbosa`, `prawo-pl-saos`).

`lex` was tried with prawo-pl-eli 2.8.1 (commit `caccb73`). It runs code from a third party: read it before you install it, and check again after updates.

## Use

```
/lex:research Jakie opłaty mnie obowiązują przy zakupie domu?
```

Reports go to `sprawy/` in the directory where you run Claude Code. They can hold private facts: add `sprawy/` to `.gitignore`. Test questions: `evals/pytania.md`.

## Limitations

- Current law only, no "as of a past date".
- No local official journals; local resolutions are searched in the municipality's BIP.
- Tried on four questions by the author. This is not legal advice.
