---
name: icd203-uncertainty
description: Expresses uncertainty in judgments and forecasts using intelligence standards ICD 203 and UK PHIA - a fixed vocabulary with probability bands, likelihood kept apart from confidence derived from source grades, FACT/ASSUMPTION/JUDGMENT labels. Has an execution mode and a design mode. Use when asked "how certain is this", "estimate the probability", "forecast with confidence", "calibrate the language of uncertainty", "analytic report with uncertainty". Do not use for grading the sources themselves (admiralty-source-grading) or a whole research job (chain-research).
license: MIT
---

# Uncertainty: ICD 203 + PHIA

Sherman Kent (CIA, 1951): "serious possibility" in an estimate meant ~65% to its author and anything from 20% to 80% to its co-signers. Today's standards share a core:
- **a fixed probability vocabulary** with numeric bands (ICD 203),
- **a separate confidence axis** = the quality of the evidence. The High / Moderate / Low levels come from UK PHIA and analytic practice, not from ICD 203 itself.

ICD 203 forbids combining confidence and likelihood in one sentence. PHIA requires, at low confidence, a statement of what would raise it.

## Scale (ICD 203)
| Term | Band |
|---|---|
| almost no chance | 1–5% |
| very unlikely | 5–20% |
| unlikely | 20–45% |
| roughly even chance | 45–55% |
| likely | 55–80% |
| very likely | 80–95% |
| almost certain | 95–99% |

Never 0% or 100%. A value on a band boundary goes to the band closer to 50% [synthesis]. "Likely" means ≥66% in IPCC and 55–75% in PHIA - use one declared scale per document.

## Confidence thresholds [synthesis, untested]
Grade the sources first (`admiralty-source-grading`), then set confidence:
- **High**: at least two independent A–B sources with claim grades 1–2 and no unresolved conflict.
- **Moderate**: one A–B source with grade 1–2, or several consistent C sources.
- **Low**: only C–F sources, a single unconfirmed source, or an unresolved conflict.

## Execution mode - rules
1. Always give the term with its band in brackets. The dual format improves agreement in interpretation among people (Budescu 2012).
2. No "may", "might", "possibly" in place of a judgment.
3. Confidence in a separate sentence, using the thresholds above.
4. At Low: "What would raise confidence: …".
5. "Cannot assess" is an acceptable answer.
6. Label every substantive statement: FACT (with source) / ASSUMPTION / JUDGMENT.
7. Consider at least one alternative hypothesis and say why it is weaker.

## Design mode - snippet
```
For judgments about uncertain things, use only these terms, always with the band:
almost no chance (1–5%) | very unlikely (5–20%) | unlikely (20–45%) | roughly even chance (45–55%) |
likely (55–80%) | very likely (80–95%) | almost certain (95–99%).
Do not use "may", "might" or "could" in place of a judgment.
State confidence in a separate sentence: High / Moderate / Low, derived only from the evidence:
High = 2+ independent A–B sources rated 1–2 and no open conflict; Low = only C–F sources, a single unconfirmed source, or an open conflict; otherwise Moderate.
Never mix likelihood and confidence in one sentence. For Low confidence, add: "What would raise confidence: ...".
"Cannot assess" is an acceptable answer. Label each statement as FACT (cited), ASSUMPTION or JUDGMENT.
```

## About the evidence
- A fixed scale gives **consistent wording, not calibration**. A 2026 study (9 models, Spiegelhalter descriptors with an IPCC mapping, i.e. a different scale from this one): high consistency, poor calibration, systematic overestimation; no control group.
- GPT-4 diverges from humans on 12 of 17 expressions; models' stated confidence clusters at 80–100%.
- Get calibration from counting evidence, sampling and verifiers, not from the model's "feel".

## Sources
- https://archive.dni.gov/files/documents/ICD/ICD-203.pdf
- https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment
- https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf
- https://dx.doi.org/10.1007/s10584-011-0330-3
- https://arxiv.org/pdf/2607.03882
- https://arxiv.org/html/2405.15185v1
