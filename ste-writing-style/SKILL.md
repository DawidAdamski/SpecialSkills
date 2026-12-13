---
name: ste-writing-style
description: Writes or rewrites technical text using selected Simplified Technical English (ASD-STE100) writing rules, applied about 80% of the way - short sentences, active voice, one instruction per sentence, one term per concept. Use when asked to "simplify this technical text", "write step-by-step instructions in plain language", "rewrite this maintenance procedure", "write in STE style", "text for non-native readers". Do not use for setting obligation levels in rules (rfc2119-keywords) or for requirements (ears-requirements).
license: MIT
---

# STE style (after ASD-STE100, ~80%)

ASD-STE100 is the controlled English of aircraft maintenance documentation (AECMA/ASD, since 1985; Issue 9 of 2025 has 53 writing rules and a dictionary of about 900 approved words). This skill does **not** ensure compliance with the standard and does not contain its dictionary. It takes the sentence discipline, because the dictionary lacks IT terms and strict compliance damages technical content. ASD does not endorse any AI tool.

## When
- Instructions and procedures for people (runbooks, maintenance steps, operator READMEs).
- Rules and system prompts where ambiguity between rules is costly.
- Text for readers who do not read its language as a first language.

## Rules (core)
1. Procedures: at most 20 words per sentence. Descriptions: at most 25.
2. One sentence = one instruction. Imperative mood in steps.
3. Active voice ("Restart the service", not "The service should be restarted").
4. One word = one meaning. One term per concept throughout the text; no synonyms for variety.
5. Simple, common words instead of phrasal verbs and idioms ("start", not "kick off").
6. Warnings before the step they apply to. **WARNING** - risk to people; **CAUTION** - risk to equipment or data. A warning starts with the instruction, then gives the consequence.
7. Conditional steps: condition first ("If the test fails, stop the deploy.").
8. Descriptive paragraphs: one topic, topic sentence first.

## Text in other languages
STE applies to English. For other languages, use the same rules as an analogy: short sentences, active voice, one term. Use the language's own warning labels rather than English ones.

## What not to sacrifice
- Technical terms (tool names, APIs, flags), even outside the STE dictionary.
- Caveats, conditions and exceptions.
- Natural flow: if a rule makes the text sound robotic, drop the rule, not the meaning.

## Procedure
1. List the key terms and pick one for each concept.
2. Split long sentences into steps. Count the words in steps.
3. Turn passive voice into active.
4. Check that no condition or warning got lost.

## Warning example
```
CAUTION: Tell the users to save their work. The restart closes all open sessions.
1. Stop the service.
```

## Prompt snippet [synthesis, untested]
```
Write about 80% of the way to Simplified Technical English (ASD-STE100) writing rules:
short sentences (max 20 words for steps, 25 for descriptions), active voice,
one instruction per sentence, one term for one concept, common words.
Keep technical terms and all caveats. Do not trade accuracy or natural flow for strict compliance.
```

## About the evidence
- SPECIALEX (EMNLP Findings 2024): models apply the STE lexicon well (GPT-4o ~0.82), so they can *write* in STE.
- Nobody has measured whether a prompt written in STE improves how well a model follows instructions.
- The "80%" tip attributed to Karpathy has no primary source.

## Sources
- https://en.wikipedia.org/wiki/Simplified_Technical_English
- https://aclanthology.org/2024.findings-emnlp.52.pdf
- https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/
