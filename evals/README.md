# Trigger evals

A skill only helps if it is loaded for the right request and stays out of the wrong ones. These evals check that.

## What is here

| File | Content |
|---|---|
| `triggers.en.json` | 91 cases for the English edition: 3 realistic requests per skill, worded differently from the trigger phrases, plus 10 requests that should load no skill |
| `triggers.pl.json` | The same 91 cases in Polish, for the `pl/` edition |
| `run_triggers.py` | Runner (Python standard library only): API mode, `--answers` for answers produced elsewhere, `--export-input`, `--dry-run` |
| `results/` | Published runs with their method and limitations |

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

## Results

| Date | Edition | Router | Accuracy | Report |
|---|---|---|---|---|
| 2026-12-16 | en | Claude Sonnet (separate agent, one batch) | 85/85 (100%) | [results/2026-12-16-en.md](results/2026-12-16-en.md) |
| 2026-12-16 | pl | Claude Sonnet (separate agent, one batch) | 85/85 (100%) | [results/2026-12-16-pl.md](results/2026-12-16-pl.md) |
| 2026-12-16 | en | Qwen4-35B-A3B, 4-bit, local (one batch) | 84/85 (99%); 85/85 after a fix | [results/2026-12-16-qwen4-en.md](results/2026-12-16-qwen4-en.md) |
| 2026-12-16 | pl | Qwen4-35B-A3B, 4-bit, local (one batch) | 85/85 (100%) | [results/2026-12-16-qwen4-pl.md](results/2026-12-16-qwen4-pl.md) |
| 2026-12-30 | en | Qwen4-35B-A3B GGUF, local (one batch, numbered answers) | 91/91 (100%) | [results/2026-12-30-qwen4-en.md](results/2026-12-30-qwen4-en.md) |

**How to read this.** A perfect score shows that, for these cases, the descriptions are clearly separable for one model. It does not show that the skills trigger reliably in real use:
- the requests were written by the same author as the descriptions, so they may share vocabulary;
- each case has one clear expected answer; real requests are often ambiguous or match two skills;
- the router saw all requests in one batch, grouped by skill, and could compare them; the API mode asks one request at a time;
- two models (Sonnet, and a local Qwen4 35B-A3B), one run each, no variance measured.

The one miss so far (Qwen4, en) pointed at a real overlap: `chain-delegation` mentioned "one return format" without excluding the report format itself, which belongs to `bluf-report`. Its description now excludes it.

Next useful steps: harder near-miss cases written by someone else, per-request API runs (`run_triggers.py` without `--answers`), and other models.

## Running with an external model

If you have no API key in the environment, you can still use any model:

```bash
python evals/run_triggers.py --edition en --export-input run/en_input.md   # catalog + unlabelled requests
# give run/en_input.md to the model, ask for a JSON array of 91 skill names (or "none") in order
python evals/run_triggers.py --edition en --answers run/en_answers.json --label "my model"
```
