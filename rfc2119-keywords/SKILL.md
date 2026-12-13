---
name: rfc2119-keywords
description: Sets levels of obligation in agent rules and specifications using RFC 2119/8174 (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) in a moderate form - MUST only for hard limits, always with a reason, no shouting in capitals. Use when asked "MUST or SHOULD", "what is mandatory and what is optional in these rules", "the agent ignores a rule", "the agent overuses a tool", "too much CRITICAL in my prompt". Do not use for sentence style (ste-writing-style) or for writing feature requirements (ears-requirements).
license: MIT
---

# RFC 2119/8174 keywords for agents

RFC 2119 (1997) defines MUST / SHOULD / MAY for IETF specifications and in section 6 asks that they be used sparingly, only where actually required. RFC 8174 (2017) adds that the keywords have their special meaning only in capitals. GitHub Spec Kit uses this in specs ("FR-001: System MUST …").

## The tension to handle
Anthropic notes that newer Claude models respond strongly to the system prompt, and phrasing like "CRITICAL: You MUST use this tool" causes overtriggering. They recommend "Use this tool when…" with a reason. So use RFC keywords sparingly.

## Rules
1. Declare the convention once, at the start of the prompt.
2. MUST / MUST NOT only for hard limits: irreversible actions, security, personal data, permissions.
3. Every MUST / MUST NOT comes with a reason ("…because this cannot be undone"). Models generalise from the reason.
4. SHOULD / SHOULD NOT for default behaviour with allowed exceptions. Say when deviating is fine.
5. MAY for explicitly permitted options the model might otherwise avoid.
6. Write everything else in plain language: no capitals, no CRITICAL/IMPORTANT/!!!.
7. [synthesis] A few MUST rules per prompt, not a dozen. A long list of hard limits means some of them are not hard.

## Reviewing an existing prompt
1. List all directive sentences.
2. Classify each: hard limit / default / option / redundant.
3. Hard limits → MUST (NOT) + reason. Defaults → SHOULD or a plain sentence. Redundant → delete.
4. Remove shouting. Check that no MUST has a conflicting SHOULD.

## Snippet [synthesis, untested]
```
MUST, MUST NOT, SHOULD, SHOULD NOT and MAY have the RFC 2119/8174 meaning only when written in capitals.
MUST and MUST NOT mark hard limits; SHOULD marks defaults; MAY marks options. Everything else is normal guidance.
- You MUST NOT run destructive commands (rm -rf, DROP, force-push) without user confirmation,
  because these actions cannot be undone.
- You SHOULD run the test suite before you report completion, so the user gets verified work.
- You MAY create scratch files under /tmp.
```

## Limitations
No studies show that RFC 2119 keywords in prompts improve model compliance; a 2026 review found only blog posts. It is an organising convention for the author.

## Sources
- https://www.rfc-editor.org/rfc/rfc2119
- https://www.rfc-editor.org/rfc/rfc8174
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md
