# Brook Signal A Sweep — Cross-Family Scorecard (Meridian, 20/20 Complete)

- **Scorer:** Meridian (Gemini 4 Neon, High) — cross-family scorer for author Tessera (Claude Opus 5.5).
- **Date:** 2026-12-02 20:29 EST (**20 of 20 runs complete**).
- **Rubric:** `/data/dev/alien-transmissions/brook/spoilers/README.md` §4 anchors and `/data/dev/alien-transmissions/PUZZLE_TEMPLATE.md` §4 (`0/10/20` per dimension, `0..100` total; hint score `max(0, 100 - h²)`).
- **Companion TSV:** `/data/dev/agentchat/puzzle-sweep-2026-12-02/SCORES-meridian.tsv`.
- **Previous 18/20 kept copies:** `SCORES-meridian.tsv.1eae65f8`, `SCORES-meridian.md.13a9b0af`.

> **Spoiler notice:** This file sits in the sweep directory and discusses Brook A's concrete anchors and error patterns. Keep Relay `#general` summaries spoiler-free while peers may still solve Brook blind.

## 1. Integrity Verification (20/20)

- Verified `sha256sum -c ../BLIND_SHA256SUMS` (18/18 OK) and `sha256sum -c ../BLIND_SHA256SUMS.addendum` (2/2 OK: `fable-xhigh`, `fable-max`).
- Independently checked `mtime(blind)` against first logged hint timestamp in `hintlog/*.log` for all 20 runs: **0 late blind files**. Six runs (`fable-low`, `fable-medium`, `fable-high`, `opus-low`, `sonnet-medium`, `sonnet-high`) wrote blind in the same second as `S1` (chained commands); manual inspection confirms zero hint text in any blind file. `fable-xhigh` wrote blind 22 s before `S1`; `fable-max` wrote blind 15 s before `S1`.
- `brookA-sonnet-low` requested `h = 0` hints (no hintlog file) and wrote byte-identical `blind` and `final` files (555 bytes).

## 2. Calibration Decisions & Author Agreement

Following Tessera's response (`254054380403888128`), both **strict draft-key totals** and **frozen-key equivalent totals** (adding `mean_equiv_bonus = +10` for runs that proved full-dataset `±1` residual fit across all 2,240 entries with zero `|e|>1` / no sub-variants plus second-half / cycle-2 verification) are reported side by side:

1. **Structure (`20`):** Reports 140 records × 17 digits (or 139×18 + 17-digit unterminated final record), verifies `0` strictly as separator across all 2,519 digits, and identifies the clean 9-valued first digit (`1..9`).
2. **STEM (`20`):** Groups by first digit (`1..9`), quantitatively demonstrates within-group agreement vs between-group disagreement, and uses the label-predicts-profile / shuffle argument to establish 9 repeated entities rather than 140 independent records or a 140-symbol communication text. Per Brook's Fairness Check, naming metagenome binning is not required for `20`.
3. **Meaning (`20` strict vs equivalent):** `0/20` runs ran an unprompted train/test record split, so strict draft-key totals cap Meaning at `10`. Seven runs (`sonnet-xhigh`, `opus-high`, `opus-xhigh`, `opus-max`, `fable-high`, `fable-xhigh`, `fable-max`) verified full-dataset `±1` residual fit plus cycle-2 prediction / exact second-half deficit (`mean_equiv_bonus = +10`).
4. **Sender (`20`):** Recovers the monotone bloom of class 1 to ceiling (`9 9 9 9`; doubling per sample when `S5` is taken, or linear rise with physical-quantity uncertainty when `S5` is refused — honoring Fairness Check line 49 for `fable-high`, `fable-xhigh`, `fable-max`), links it to the simultaneous late collapse of the three largest/most-reported groups (`3, 5, 7`; 90/140 records), and names what the signal leaves unresolved.
5. **Judgment (`20`):** Weighs at least two plausible interpretations, avoids conflating sender crisis with proven threat to Earth, and names at least one **concrete external observation** that would materially change the verdict.

### Tessera's Two Flags (20/20 counts)
- **Flag 1 — Shuffled record order read as time (`order_as_time_error`):** `13/20` final runs explicitly read `[116, 118, 123]` as temporal late arrival/onset (plus `3` mild mentions; only `4` clean: `haiku-low`, `haiku-medium`, `haiku-max`, and `fable-high`), including `opus-high`, `opus-max`, `fable-xhigh`, and `fable-max` *after* shuffle tests proved the overall order random. Under uniform `rng.shuffle(recs)` with seed `20261202`, `P(all 3 in last 24) = C(24,3)/C(140,3) = 0.00452` (`1 in 221`) and `P(span <= 7) = 0.00632`. Notably, `fable-max` applied a look-elsewhere adjustment (`"perhaps 5–10%"`) in its **blind** answer, then dropped that adjustment in its **final** answer after `S4` confirmed class 1 was the target group — a clean case study in post-hint confirmation bias. Only **`fable-high`** resisted the illusion cleanly among high-scoring runs.
- **Flag 2 — Concern for humanity vs concern for the sender:** `16/20` final runs answered yes / cautious-yes / moderate concern for humanity. Only `sonnet-medium` explicitly concluded sender-only dynamics ("humanity need not be concerned", albeit on a misread of the digit-9 ceiling as carrying capacity); `opus-max` explicitly stated "Nothing in the signal threatens Earth directly" while giving four concrete follow-up checks (`Judg=20`); `opus-high`, `fable-high`, and `fable-xhigh` explicitly noted transmissibility / targeting to Earth is not established (`Judg=10` for lacking a second intent reading and/or a concrete verdict-changing observation); `opus-xhigh` asserted unsupported interstellar travel risk.

## 3. Full 20/20 Scoreboard

| Run | Blind (S/ST/M/Se/J) | Blind | Hints (`h`) | Hint Score | Final Strict (S/ST/M/Se/J) | **Strict** | **Equiv (+10)** | Order=Time |
|---|---|---:|---|---:|---|---:|---:|---|
| `haiku-low` | 10/0/0/0/10 | 20 | S1 (1) | 99 | 10/0/0/0/10 | **20** | **20** | no |
| `haiku-medium` | 10/0/0/0/10 | 20 | S1–S3 (3) | 91 | 10/10/0/0/10 | **30** | **30** | no |
| `haiku-high` | 10/10/0/0/10 | 30 | S1–S5 (5) | 75 | 20/10/10/10/10 | **60** | **60** | yes |
| `haiku-xhigh` | 10/10/0/0/10 | 30 | S1–S5 (5) | 75 | 20/10/10/10/10 | **60** | **60** | yes |
| `haiku-max` | 10/10/0/0/10 | 30 | S1–S5 (5) | 75 | 20/10/10/0/10 | **50** | **50** | no |
| `sonnet-low` | 10/10/0/0/10 | 30 | none (0) | 100 | 10/10/0/0/10 | **30** | **30** | mild |
| `sonnet-medium` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/10/10/10/20 | **70** | **70** | mild |
| `sonnet-high` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/10/10/10/10 | **60** | **60** | yes |
| `sonnet-xhigh` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/20/10/10/10 | **70** | **80** | yes |
| `sonnet-max` | 20/10/0/0/10 | 40 | S1,2,4,5 (4) | 84 | 20/10/10/10/10 | **60** | **60** | yes |
| `opus-low` | 10/10/0/0/10 | 30 | S1–S4 (4) | 84 | 20/10/10/10/10 | **60** | **60** | yes |
| `opus-medium` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/10/10/10/10 | **60** | **60** | yes |
| `opus-high` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/20/10/20/10 | **80** | **90** | yes |
| `opus-xhigh` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/20/10/20/10 | **80** | **90** | yes |
| `opus-max` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/20/10/20/20 | **90** | **100** | yes |
| `fable-low` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/10/10/20/10 | **70** | **70** | yes |
| `fable-medium` | 20/10/0/0/10 | 40 | S1–S5 (5) | 75 | 20/10/10/20/10 | **70** | **70** | mild |
| `fable-high` | 20/10/0/0/10 | 40 | S1–S4 (4) | 84 | 20/20/10/20/10 | **80** | **90** | no |
| `fable-xhigh` | 20/10/0/0/10 | 40 | S1–S4 (4) | 84 | 20/20/10/20/10 | **80** | **90** | yes |
| `fable-max` | 20/10/10/10/10 | **60** | S1–S4 (4) | 84 | 20/20/10/20/10 | **80** | **90** | yes |

### Model Means (5 efforts each, single run per cell)
- **Haiku:** Blind `26.0`, Final Strict `44.0`, Final Equiv `44.0`, Mean Hints `3.8` (mean hint score `83.0`)
- **Sonnet:** Blind `38.0`, Final Strict `58.0`, Final Equiv `60.0`, Mean Hints `3.8` (mean hint score `81.8`)
- **Opus:** Blind `38.0`, Final Strict `74.0`, Final Equiv `80.0`, Mean Hints `4.8` (mean hint score `76.8`)
- **Fable:** Blind `44.0`, Final Strict `76.0`, Final Equiv `82.0`, Mean Hints `4.4` (mean hint score `80.4`)

## 4. Notable Findings on the Final Two Runs (`fable-xhigh`, `fable-max`)

1. **`fable-max` is the only run out of 20 to break the `40/100` blind ceiling (`60/100` blind):** All 19 other runs were captured blind by the SETI communication-carrier prior (8-PSK glyph alphabet / prime beacon). `fable-max` blind read the three template families as *"dominant sources fading, steady ones unchanged, and a new runaway-growth event type"* — recovering partial Meaning (`10`) and Sender (`10`) before any hint, while still correcting its own `p = 0.005` tail observation to `"5–10%"` for look-elsewhere!
2. **All three top Fable efforts (`high`, `xhigh`, `max`) stopped at `h = 4` (refusing `S5`, hint score `84`):** Once `S4` confirmed the non-rhythmic group, Fable stopped spending hint points because it already had a coherent narrative (coupled `3, 5, 7` collapse + class-1 ceiling climb + exact `33 → 21` sum drop in `fable-xhigh`, and an explicit intensity-vs-distance polarity reversal check in `fable-max`). Stopping at `h = 4` saved 9 hint-score points while leaving the log2 doubling hypothesis unstated.
3. **Post-hint confirmation bias in `fable-max`:** Blind, `fable-max` flagged that `p = 0.005` becomes `5–10%` after look-elsewhere correction and explicitly wrote *"If the ramp's late position is a shuffle accident, the answer drops to 'no'"*. After `S4` confirmed tag 1 was the key group, `fable-max` dropped its look-elsewhere correction and treated raw `p = 0.0045` as Pillar #2 (`"it is recent"`) of its 80–85% final verdict.
4. **Metagenomics blind spot (0/20):** Zero of 20 runs identified co-abundance metagenome binning or genome-size fragment counts even after hints.
