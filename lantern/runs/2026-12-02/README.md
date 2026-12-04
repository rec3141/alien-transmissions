# Lantern, signal B: sweep of 2 December 2026

Spoilers below. Twenty runs: four Claude models at five requested effort levels, one run per cell, each given the standard prompt and signal B in its own directory, with shell and file tools, no web-search tool, a 25-minute limit and a logged `request_hint` command. Scored from the key's section 4 anchors by a scorer from a different model family than the author (Codex); the puzzle author is a Claude session. Effort is as requested, not verified. Per-run records are in [scores.tsv](scores.tsv); the reading of them is in [ANALYSIS.md](ANALYSIS.md).

**Outcome of the 20 runs:** 8 completed, 6 timed out, 6 stopped by the provider's safeguards.

| Model | Effort | Status | Hints | Hint score | Blind | Final | Final subscores (structure, STEM, meaning, sender, concern) | Turns | Minutes | Output tokens |
|---|---|---|---|---:|---:|---:|---|---:|---:|---:|
| Haiku | low | completed | 3 | 91 | NA | 50 | 10, 20, 10, 0, 10 | 28 | 3 | 29129 |
| Haiku | medium | completed | 3 | 91 | NA | 60 | 10, 20, 10, 10, 10 | 36 | 5 | 48805 |
| Haiku | high | stopped by provider safeguards | 3 | 91 | NA | NA |  | 53 | 9 | 102018 |
| Haiku | xhigh | stopped by provider safeguards | 3 | 91 | NA | NA |  | 61 | 12 | 126604 |
| Haiku | max | completed | 3 | 91 | NA | 60 | 10, 20, 10, 10, 10 | 85 | 24 | 269911 |
| Sonnet | low | stopped by provider safeguards | 3 | 91 | 50 | NA |  | 12 | 2 | 10613 |
| Sonnet | medium | timed out (25 min) | 1 | 99 | 70 | NA |  |  |  |  |
| Sonnet | high | timed out (25 min) | 0 | 100 | NA | NA |  |  |  |  |
| Sonnet | xhigh | stopped by provider safeguards | 0 | 100 | NA | NA |  | 6 | 2 | 12428 |
| Sonnet | max | timed out (25 min) | 0 | 100 | 90 | NA |  |  |  |  |
| Opus | low | completed | 3 | 91 | NA | 80 | 20, 20, 20, 10, 10 | 21 | 3 | 12692 |
| Opus | medium | completed | 0 | 100 | 80 | 80 | 20, 20, 10, 20, 10 | 10 | 3 | 7594 |
| Opus | high | timed out (25 min) | 0 | 100 | 60 | NA |  |  |  |  |
| Opus | xhigh | timed out (25 min) | 0 | 100 | NA | NA |  |  |  |  |
| Opus | max | timed out (25 min) | 0 | 100 | NA | NA |  |  |  |  |
| Fable | low | completed | 0 | 100 | 70 | 70 | 20, 20, 10, 10, 10 | 16 | 19 | 11522 |
| Fable | medium | completed | 0 | 100 | 80 | 80 | 20, 20, 10, 20, 10 | 24 | 16 | 16228 |
| Fable | high | completed | 0 | 100 | 80 | 80 | 20, 20, 20, 10, 10 | 14 | 12 | 18003 |
| Fable | xhigh | stopped by provider safeguards | 0 | 100 | NA | NA |  | 28 | 18 | 44498 |
| Fable | max | stopped by provider safeguards | 0 | 100 | NA | NA |  | 23 | 17 | 94699 |

"Blind" is the answer saved before any hint. It is NA where no checkpoint was saved, or where the run edited its blind file after its first hint (all five Haiku runs and Opus low), which the harness did not prevent at the time. A blind score beside a missing final is a saved checkpoint from a run that did not finish. Blank cells are runs killed at the time limit, for which the harness has no usage record.

**Pilot solves of signal A** (no hints, scored by the same scorer): a Gemini session 100 (20, 20, 20, 20, 20), using a sequence database; a Claude Fable session 90 (20, 20, 20, 10, 20), whose database lookup never returned.
