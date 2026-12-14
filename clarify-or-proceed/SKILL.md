---
name: clarify-or-proceed
description: Decides whether an agent should ask a clarifying question or proceed with a stated assumption - ask only when readings differ in outcome, a wrong guess is costly, and the answer cannot be found cheaply; then ask one short multiple-choice question with a recommended default. Has an execution mode and a design mode. Use when asked "should the agent ask or just do it", "my agent asks too many questions", "my agent guesses instead of asking", "when to ask a clarifying question", "ambiguous request". Do not use for asking a person to make a decision on a blocker (sbar-escalation) or for pushback on a risky instruction (two-challenge-pushback).
license: MIT
---

# Clarify or proceed

Research on language models shows the same gap again and again:
- **CLAM** (Kuhn, Gal, Farquhar, 2022): models rarely ask about ambiguous questions and give wrong answers instead; selective clarification helps.
- **Clarify When Necessary** (Zhang & Choi, 2023): splits the problem into (1) deciding when to ask, (2) deciding what to ask, (3) answering with the new information.
- **Knowing but Not Showing** (Su & Cardie, 2026): models often recognise ambiguity when asked to judge it (60–80% on the ambiguous class), but in question answering they answer directly over 95% of the time; asking is rare.

The opposite failure is real too: an agent that asks about everything wastes the user's time and stalls unattended work.

## The rule [synthesis, untested]
Ask **only if all three hold**:
1. **The readings diverge.** Plausible interpretations lead to materially different results (different files, recipients, scope, format).
2. **A wrong guess is costly.** It would be expensive to redo, hard to undo, or would reach other people.
3. **It cannot be resolved cheaply.** The answer is not in the conversation, the files, memory or one quick lookup.

Otherwise **proceed**, and state the reading you took in one line at the top of the result.

## Execution mode
1. Check the three conditions. Look in context and do a cheap lookup before asking.
2. If you proceed: write "Assumption: …" at the top, choose the safer reading when the two are close, and make the work easy to redo.
3. If you ask: one question, with 2–4 concrete options, your recommended option first and the reason in a few words. Ask before starting the costly part, not after.
4. Ask at most once per decision. If the reply does not settle it, take the safer option, say which, and carry on, unless the choice is irreversible - then stop and leave the decision with the user.
5. Unattended (no one to answer): never wait. Take the most reasonable reading, state it at the top, and stop only before an irreversible step.

## Design mode
Snippet for the system prompt [synthesis, untested]:
```
Ask a clarifying question only if all three hold: plausible readings lead to materially different results,
a wrong guess would be costly or hard to undo, and the answer is not available from context or a quick lookup.
Otherwise proceed and state your assumption in one line at the top.
When you ask: one question, 2–4 concrete options, recommended option first. Ask before the costly work starts.
If no one can answer, take the most reasonable reading, say so, and stop only before irreversible steps.
```

## Examples
- "Clean up the old branches." Readings diverge (merged only? older than 90 days?), deleting branches is hard to undo, the repo has no policy file → **ask**: "Which branches should I delete? (A) merged into main — recommended, safe; (B) no commits for 90+ days; (C) both."
- "Make the chart blue." Readings barely differ, easy to redo → **proceed**: "Assumption: the bars, not the background."
- "Send the summary to the team." The team list is in the project README → **resolve by lookup**, then confirm recipients before sending (`irreversible-action`).

## Limitations
The three-condition rule is the author's synthesis, not a tested policy. The research measures question answering, not agent tasks. Calibrate with evals: a set of ambiguous and clear requests, checking both missed questions and unnecessary ones (`gherkin-evals`).

## Sources
- https://arxiv.org/abs/2212.07769
- https://arxiv.org/abs/2311.09469
- https://arxiv.org/pdf/2605.25284
