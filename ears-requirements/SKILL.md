---
name: ears-requirements
description: Writes requirements and agent guardrails in EARS syntax (Rolls-Royce) - ubiquitous, WHEN, WHILE, WHERE, IF/THEN - each numbered, with exactly one system response and a verification method. Use when asked to "write requirements", "requirements.md", "write guardrails for the agent as requirements", "make these requirements unambiguous", "when should the agent stop - write it as requirements". Do not use for test scenarios (gherkin-evals) or a full spec with tests (chain-spec-with-tests).
license: MIT
---

# EARS - Easy Approach to Requirements Syntax

Developed by Alistair Mavin and a Rolls-Royce team for engine control requirements (IEEE RE'09). Used by Airbus, Bosch, NASA and others. Kiro (AWS) generates acceptance criteria in EARS in `requirements.md`, because such requirements are unambiguous and easy to turn into tests.

## Patterns
| Pattern | Template |
|---|---|
| Ubiquitous | The <system> shall <response>. |
| Event-driven | WHEN <trigger>, the <system> shall <response>. |
| State-driven | WHILE <state>, the <system> shall <response>. |
| Optional feature | WHERE <feature is present>, the <system> shall <response>. |
| Unwanted behaviour | IF <unwanted condition>, THEN the <system> shall <response>. |
| Complex | WHILE <state>, WHEN <trigger>, the <system> shall <response>. |

## Rules
1. One requirement = one sentence = one system response. Two responses → two requirements.
2. Triggers and states must be observable. Not "when the user is confused" but "when the user asks the same question a second time".
3. The response must be checkable by a test or an eval.
4. Write errors, failures and misuse with the IF/THEN pattern. This is the most often skipped group.
5. Number them (REQ-001…) so tests can refer to them.
6. When information is missing, insert a `[NEEDS CLARIFICATION: …]` marker (a GitHub Spec Kit convention) instead of guessing.
7. Where the reason for a requirement is not obvious, add a `Rationale:` line.

## Procedure
1. Collect the description of the feature or agent behaviour.
2. List: constant properties, events, states, configuration options, unwanted situations.
3. Turn each into a sentence following its pattern.
4. Next to each requirement write how to verify it (test / eval / review).
5. Test scenarios → `gherkin-evals`.

## Example - agent guardrails [synthesis]
```
REQ-001 The agent shall answer in the user's language.
REQ-002 WHEN the user asks for a file change, the agent shall show a diff before writing.
REQ-003 WHILE a deployment is in progress, the agent shall not modify infrastructure code.
REQ-004 WHERE the GitHub MCP server is connected, the agent shall open a PR instead of pushing to main.
REQ-005 IF a tool call returns an authentication error, THEN the agent shall stop retrying.
REQ-006 IF a tool call returns an authentication error, THEN the agent shall report the error to the user.
```

## Limitations
EARS expresses purpose and context poorly - hence the `Rationale:` line. No studies show that EARS in a prompt improves model compliance; its strength is testability.

## Sources
- https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax
- https://kiro.dev/docs/specs/feature-specs/requirements-first/
- https://github.com/github/spec-kit/blob/main/spec-driven.md
