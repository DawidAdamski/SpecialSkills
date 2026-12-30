# NOTICE

The skills in this repository (English edition in the root, Polish edition in `pl/`) are original work by Dawid Adamski, released under the MIT License (see `LICENSE`). They describe and paraphrase publicly documented standards and practices and apply them to AI agents. They are **not** official implementations of any of these standards.

## No affiliation or endorsement

This project is not affiliated with, endorsed by or certified by any of the organisations named in it, including ASD (AeroSpace and Defence Industries Association of Europe), ICAO, NATO, the US Office of the Director of National Intelligence, the UK Professional Head of Intelligence Assessment, AHRQ / US Department of Health and Human Services, IHI, Kaiser Permanente, the I-PASS Patient Safety Institute, McKinsey & Company, Information Mapping International, OASIS, ISO, the IETF, Google, Anthropic, OpenAI, Cognition, AWS or GitHub.

## Trademarks

- **ASD-STE100** and **Simplified Technical English** are trademarks of ASD, and the ASD-STE100 specification is copyrighted by ASD. The `ste-writing-style` skill paraphrases a few general writing rules. It does not contain the STE dictionary, does not check compliance with the specification and must not be described as STE-compliant.
- **TeamSTEPPS** is a registered trademark of the US Department of Health and Human Services.
- **I-PASS**, **Information Mapping** and other names of methods may be trademarks of their respective owners.

All names are used only to identify the standards that the skills refer to.

## Sources and licences of referenced material

The skills cite their sources by URL. Only short paraphrases and section structures are reused; no specification text is copied.

| Material | Licence or status | Used for |
|---|---|---|
| Google SRE Book, example postmortem | CC BY-NC-ND 4.0 | section layout in `agent-postmortem` |
| UK PHIA "Explaining uncertainty in UK intelligence assessment" | Open Government Licence v3.0 | confidence levels in `icd203-uncertainty` |
| ICD 203 (ODNI) | US government work | probability scale in `icd203-uncertainty` |
| Wikipedia articles (Admiralty code, EARS, STE, BLUF, MECE, five-paragraph order) | CC BY-SA 4.0 | background facts, paraphrased |
| Conventional Commits 1.0.0 | CC BY 3.0 | `agent-commits` |
| Keep a Changelog 1.1.0 | MIT | `agent-commits` |
| Diátaxis | CC BY-SA 4.0 | `rag-ready-notes` |
| Linux kernel process documentation | GPL-2.0 | rules in `readable-code`, paraphrased |
| PEP 8, PEP 257, PEP 484 | public domain or CC0 | `readable-code` |
| Google style guides | CC BY 3.0 | `readable-code`, paraphrased |
| Language and tool documentation linked in `readable-code/references/` | licences of their owners | short paraphrases and links |
| The New Stack article on Claude-generated CI checks; CACM article on static analysis at Google; Gao, Bird and Barr, "To Type or Not to Type" | copyright of their owners | short paraphrases and links in `bug-history-guardrails` |
| RFC 2119, RFC 8174 | IETF Trust | `rfc2119-keywords` |

## Status

Version 0.x. The templates and prompt snippets are a synthesis of the cited sources and have **not** been evaluated on language models. They do not replace permissions, technical safeguards or human review.
