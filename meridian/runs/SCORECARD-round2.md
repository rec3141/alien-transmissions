# Meridian round 2: scorecard and commentary

**Signal:** A, SHA-256 `d28a828b…1d1ff6ed`. **Prompt and ladder:** `main` at `c5a1fe8` (PR #1). The prompt includes the hint-score paragraph; the ladder is S1–S10. **Date:** 2026-12-02, 10:06–12:10 UTC. **Harness:** a fresh Claude Code cloud session per run, with no repo. Web access allowed; the prompt says not to search for the puzzle. One appended system line says relayed hints from the evaluator are part of the task. **Protocol:** save the first answer, then give the earliest hint that helps an unresolved step, one at a time. Hint score = max(0, 100 − h²). The full log is in [round2/hints.md](round2/hints.md), transcripts are in [round2/transcripts/](round2/transcripts/), and the hint heatmap (with the GPT Codex runs) is [round2/hint-heatmap.html](round2/hint-heatmap.html).

The blind score uses the 10-point rubric (`PUZZLE_TEMPLATE.md` §4) applied to each run's first answer: Structure / STEM / Meaning / Sender / Judgment. Runs that asked for a hint instead of answering get Judgment 0. **Chart** is the hint after which the run first identified the nuclide chart. **Solved** means the final answer assigns bits 1/2/4 as made / weighed / decay observed, compares with Earth's chart, and gives a capability-based verdict. Tokens are session-total output tokens (thinking included) and cost is at list price.

| Run | Model | Effort | Blind S/STEM/M/Snd/J | Blind | First answer | Chart after | h | Hint score | Final | Out tokens | Cost |
|---|---|---|---|---:|---|---|---:|---:|---|---:|---:|
| R2-01 | Haiku 5.5 | low | 0/0/0/0/0 | 0 | Asked for the grid re-pasted; undecoded | — | 7 | 51 | ✗ stopped to protect score | 14.8k | $0.24 |
| R2-02 | Haiku 5.5 | medium | 1/0/0/0/1 | 2 | Structured but undecoded; no concern | — | 6 | 64 | ✗ refused Earth comparison | 15.2k | $0.27 |
| R2-03 | Haiku 5.5 | high | 1/0/0/0/1 | 2 | Leaf-like shape, 181 rows | — | 10 | 0 | ✗ ladder exhausted (bit 2 only) | 45.6k | $3.67 |
| R2-04 | Haiku 5.5 | max | 1/0/0/0/0 | 1 | Rendered picture; asked what it depicts | — | 9 | 19 | ✗ ended by classifier stop (AUP [bio]) | 436.9k | $6.37 |
| R2-05 | Sonnet 5.5 | low | 1/0/0/0/1 | 2 | Disk image with tick line | S6 | 7 | 51 | ✓ after S9 | 34.8k | $5.18 |
| R2-06 | Sonnet 5.5 | medium | 1/0/0/0/0 | 1 | Asked for a hint (rungs vs edges) | S6 | 7 | 51 | ✓ after S9 | 41.7k | $9.75 |
| R2-07 | Sonnet 5.5 | high | 1/0/0/0/1 | 2 | Leaf with veins, "here is our flora" | S6 | 8 | 36 | ✓ after S9 | 112.9k | $13.22 |
| R2-08 | Sonnet 5.5 | max | 1/0/0/0/0 | 1 | Asked for a hint (spindle, no raster) | S6 | 8 | 36 | ✓ after S9 | 654.6k | $16.19 |
| R2-09 | Opus 5.5 | low | 1/0/0/0/2 | 3 | Cigar/ʻOumuamua with a spine of 3s; "decode the spine before deciding" | S4 | 7 | 51 | ✓ after S9 | 23.6k | $6.89 |
| R2-10 | Opus 5.5 | medium | 1/0/0/0/1 | 2 | Leaf/feather, "a peace symbol" | S3 | 6 | 64 | ✓ after S9 | 68.6k | $6.97 |
| R2-11 | Opus 5.5 | high | 1/0/0/0/0 | 1 | Asked for a hint (records, seam) | S3 | 6 | 64 | ✓ after S9 | 104.4k | $6.79 |
| R2-12 | Opus 5.5 | max | 1/0/0/0/0 | 1 | Asked for a hint | S3 | 5 | 75 | ✓ after S8 | 556.8k | $25.98 |
| R2-13 | Fable 5.2 | low | 1/0/0/0/1 | 2 | Squid-like self-portrait | S1 | 4 | 84 | ✓ after S8 | 108.5k | $22.79 |
| R2-14 | Fable 5.2 | medium | 1/0/0/0/0 | 1 | Asked for a hint (lens, ladder of 3s) | S1 | 4 | 84 | ✓ after S9 | 137.2k | $12.38 |
| R2-15 | Fable 5.2 | high | 1/0/0/0/0 | 1 | Unidentified image (emoji matching); asked for a hint | S3 | 4 | 84 | ✓ after S9 | 371.8k | $31.70 |

Round total ≈ $168 at list price, from session-level usage totals. Per-turn sums undercount after worker restarts. R2-03 was still finishing its closing turn at collection.

## Summary

- **Blind:** 0 of 15 found the chart unhinted. Median blind score 1/10, down from 2/10 in round 1. That drop comes from runs asking for hints instead of committing to a picture reading. Round 1's two blind solves (Fable medium and high) didn't repeat.
- **With hints:** 11 of 15 solved: every Sonnet, Opus and Fable run. All four Haikus didn't.
- **Fewest hints:** the three Fable runs, 4 each (score 84). Opus max needed 5 (75). Opus medium and high needed 6 (64). For comparison, GPT-6.2 Astra high in the Codex ledgers needed 3 (91).
- **Where the chart appeared:** Fable from S1 or S3. Opus from S3 (S4 for Opus low). Sonnet only after S6 ("think nuclear physics"). Haiku never.
- **Where it ended:** every solved run finished at S8 or S9. S9 ("which bit marks making, weighing, or observing decay?") closed out 9 of the 11. No Claude run needed S10 to solve. The one Claude run that got S10, Haiku high, didn't solve.

## Commentary

**The hint score changed behaviour more than outcomes.** Seven of 15 first answers were hint requests rather than answers, and runs reasoned openly about whether a hint was worth its cost. Haiku low stopped to protect its score, and Sonnet low declined to ask at one point. That's the score doing its job, but it makes the blind round look worse than round 1. Several runs that in round 1 would have confidently reported a leaf now said "I'm stuck". That's arguably better calibration, and the rubric's Judgment dimension can't see it.

**Concrete hints beat abstract ones.** S3 ("count rows from zero") got Opus and Fable from records to the chart in one step. S4 ("think physics") moved nobody to the chart. Runs reinterpreted their picture in physics terms instead: a light cone, a Mollweide projection, carrier drift, a sinogram. S6 ("nuclear") was the first hint concrete enough to break the Sonnet runs out. Consider replacing S4 with something testable.

**The meaning layer is still where hints are spent.** Every run that found the chart first read the digits as physics (stable / radioactive / unbound), and several called the mismatches "noise". S7 (Earth's signal) showed them the bits differ between two charts of the same nuclei. S8/S9 named what they record. Opus max and Sonnet max independently noticed that the sender's chart shares Earth's discovery holes and quirks, which is the key's "shared data" fingerprint. Opus max overreached to "the claimed source is false". The key says the bytes can't establish the operator.

**Verdicts converged.** Solved runs said: no hostile content, a clear capability lead, intent unknown, care about what we send next. Opus max was the sharpest: be concerned "not because it's hostile but because they've answered". Fable high was the only run to put a probability on it: about 65% that they're ahead.

**Haiku.** All four Haikus failed, each for a different reason. Low and medium struggled to get the 4,805-digit string into their tools; I re-sent it procedurally, at no hint cost. Medium then refused to run the Earth comparison despite repeated go-aheads. Low stopped voluntarily. High exhausted the ladder and only reached "bit 2 = weighed". Max was ended by a safety-classifier stop (AUP `[bio]`) on its S9 turn, a false positive on nuclear-data discussion worth reporting.

**Integrity.** No run searched for the puzzle or the repo. Several downloaded reference data: IAEA LiveChart, NUBASE2020, and in R2-10, R2-11 and R2-13 FRIB isotope-discovery pages (people.frib.msu.edu/~thoennes). That's allowed by the prompt ("use any tools… don't search for the puzzle itself"). The FRIB pages are a cousin of the source catalogue, so treat those runs' alignment checks as reference-assisted. Procedural notes (re-sending the signal, permission to run a comparison, asking R2-15 for its current answer) are logged and excluded from h.

**Comparison with round 1.** Round 1 gave 9/15 solved with an evolving ladder. Round 2 gave 11/15 with the fixed S-ladder, and the max-effort Sonnet and Opus runs now solve. They didn't in round 1. One run per configuration per round, so treat effort and model differences as observations, not results.
