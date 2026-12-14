# Trigger evals

A skill only helps if it is loaded for the right request and stays out of the wrong ones. These evals check that.

## What is here

| File | Content |
|---|---|
| `triggers.en.json` | 85 cases for the English edition: 3 realistic requests per skill, worded differently from the trigger phrases, plus 10 requests that should load no skill |
| `triggers.pl.json` | The same 85 cases in Polish, for the `pl/` edition |
| `run_triggers.py` | Runner (Python standard library only) |

Each case is `{"expected": "<skill-name or none>", "prompt": "<user request>"}`.

## How it works

For every case the runner shows the model the name and description of every skill — the metadata an agent sees before it decides to load a skill — and asks which single skill it would load, or `none`. It then reports overall accuracy, recall per skill, false triggers per skill and the list of misses.

This approximates skill routing. Real clients (Claude Code, claude.ai, other Agent Skills hosts) route in their own way, may load several skills or none, and see other context. Treat the result as a signal for weak descriptions, not as a guarantee.

## Running

```bash
# real run (needs an Anthropic API key)
ANTHROPIC_API_KEY=... python evals/run_triggers.py --edition en
ANTHROPIC_API_KEY=... python evals/run_triggers.py --edition pl --model claude-sonnet-5-5

# offline plumbing check (keyword matching, no API calls; its score means nothing)
python evals/run_triggers.py --edition en --dry-run
```

On GitHub: **Actions → Trigger evals → Run workflow**, after adding the `ANTHROPIC_API_KEY` repository secret. The result appears in the run summary.

## Reading the results

- **Low recall** for a skill: its description lacks the words people actually use — add real phrases.
- **False triggers** for a skill: its description is too broad or overlaps a sibling — narrow it and add a "Do not use for … (other-skill)" sentence.
- **Misses between two skills**: the boundary between them is unclear — fix both descriptions, not just one.

## Status

The cases and the runner are new in 0.2.0. No model results have been published yet.
