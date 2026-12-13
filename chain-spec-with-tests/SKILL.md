---
name: chain-spec-with-tests
description: A chain from a feature or agent-behaviour description to a spec with tests - EARS requirements, resolving open questions, Gherkin scenarios for every requirement, and a coverage matrix. Use when asked to "write a spec with tests", "spec-driven", "from idea to requirements and tests", "prepare the spec and evals", "design the agent's behaviour together with tests". Do not use when only requirements (ears-requirements) or only tests (gherkin-evals) are needed.
license: MIT
---

# Chain: spec with tests

Order: **ears-requirements → gate → gherkin-evals → coverage matrix**, with `rfc2119-keywords` as an optional layer.
Goal: every requirement has a number and at least one positive and one negative scenario, so the spec can be checked right away.

## Steps
1. **Input.** The feature or agent-behaviour description, constraints, who the user is. Missing data → `[NEEDS CLARIFICATION: …]`.
2. **Requirements** - `ears-requirements`. Output: REQ-001… with a verification method for each.
3. **Gate.** Show the requirements to the requester and resolve every `[NEEDS CLARIFICATION]`. When unattended: leave the markers and do not write tests for unresolved requirements.
4. **Tests** - `gherkin-evals`. For each REQ at least 1 positive and 1 negative scenario, tagged `@REQ-xxx`, with a `# check: code|judge` comment. Add 2–3 adversarial scenarios.
5. **Coverage matrix.** A REQ → scenarios table. A requirement with no scenario = a gap to report.
6. **Prompt layer** (optional, when the spec goes into an agent's prompt) - `rfc2119-keywords`. The spec stays in EARS ("shall"). Move only the hard limits into the prompt as MUST / MUST NOT with reasons; lowercase "shall" has no RFC 8174 meaning.

## Output
```
spec/
  requirements.md   # REQ-xxx in EARS + verification method
  <feature>.feature # Gherkin scenarios tagged @REQ-xxx
  coverage.md       # REQ → scenarios, gaps
```

## Requires skills
`ears-requirements`, `gherkin-evals`; optionally `rfc2119-keywords`.

## When not to use
A single small change - one skill is enough. Exploration with no known behaviour - prototype first, spec later.
