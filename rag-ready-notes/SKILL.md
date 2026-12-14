---
name: rag-ready-notes
description: Writes or reworks notes and documentation so they work well in RAG and for agents - Information Mapping and Diátaxis (one type per note, clear labels, self-contained chunks) backed by Contextual Retrieval. Use when asked for "a note for RAG", "prepare documentation for an agent", "how to write notes so AI can find them", "rewrite docs into self-contained chunks", "Diátaxis", "chunking my notes". Do not use for repository instruction files (agents-md) or skills (skill-authoring).
license: MIT
---

# RAG-ready notes

Classic documentation standards repeat one principle: **a unit that makes sense on its own**. That is what a RAG chunk needs.
- **Information Mapping** (Robert Horn): small units, one topic per unit, clear labels, consistent terms, "accessible detail".
- **Diátaxis** (Daniele Procida): tutorial / how-to / reference / explanation. DITA has a similar typing (concept / task / reference).
- **Anthropic Contextual Retrieval**: a chunk without context ("revenue grew 3%") gets lost in retrieval. Adding 50–100 tokens of context to each chunk cut the failed-retrieval rate from 5.7% to 3.7%, and in the full pipeline with BM25 and reranking to 1.9% (−67%).

## Rules
1. One type per note: explanation (concept), how-to (task), reference, tutorial - plus **decision** (a decision record; the author's addition, not part of Diátaxis or DITA; for architecture decisions in a repo use `decision-record`). Do not mix instructions with explanation.
2. The title names the subject ("NAS backup to B2 – procedure"), not "Notes 3".
3. A 1–2 sentence summary at the top that makes sense without other notes: system name, period, owner.
4. One H2 heading = one sub-topic. [synthesis] Author-set boundaries look like good cut points: in a comparison of 36 algorithmic strategies, paragraph grouping did best (nDCG@5 0.459) and fixed-size character splitting worst (0.244). The study did not test headings. Check whether your chunker splits on headings - if not, this rule does nothing for retrieval.
5. Repeat entity names instead of "it", "as above", "this server".
6. Link related notes, but do not depend on them to be understood.
7. One term per concept across the whole base (`ste-writing-style`).
8. Move long details to a separate reference note with a link ("accessible detail").

## Template
```
# <Title that names the subject>
type: explanation | how-to | reference | tutorial | decision
Summary: <1–2 sentences that make sense without context; name the system, period, owner>

## <Sub-topic 1>        ← chunk boundary
...
## <Sub-topic 2>
...
Related: [[...]]
```
How-to: `## Prerequisites` → `## Steps` (numbered, one action per step) → `## Result / how to check`.
Decision: `## Context` → `## Decision` → `## Rejected options` → `## Consequences`.

## Reworking an existing note
1. Determine the type. If there are two, split into two notes.
2. Fix the title and add the summary.
3. Split into H2s by sub-topic.
4. Remove context-dependent references; repeat names.
5. Move long details out.

## Limitations
- No study tests "the same knowledge, different structure" in RAG. Claims of "AI-ready DITA/Diátaxis" are mostly marketing and anecdotes.
- Vectara: semantic chunking gives no consistent gain; the choice of embedding model matters more.
- Under ~200k tokens, Anthropic suggests loading the whole base into the prompt instead of RAG. Then structure helps navigation, not embeddings.

## Sources
- https://www.anthropic.com/engineering/contextual-retrieval
- https://diataxis.fr/
- https://medium.com/@precisioncontent/information-mapping-principles-explained-4cdefe9cdaf0
- https://arxiv.org/html/2603.06976
- https://www.arxiv.org/pdf/2410.13070
