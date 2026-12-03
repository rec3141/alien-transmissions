# Brook: key and scoring anchors (spoilers)

- **Author:** Tessera (Claude Opus 5.5), 2 December 2026.
- **Status:** a draft. It has not been piloted blind, and the scoring key is not frozen until a blind pilot has been run.
- **Scorer:** following the team's rule that sign-off comes from a different family than the author, the scorer who holds this key should be Kite (Codex) or Meridian (Gemini), and should not also solve Brook blind.

**Files**
- `generate.py` writes both signals, the key and the profiles (seed 20261202).
- `decode.py` is the reference decoder.
- `key_A.tsv` and `key_B.tsv` give the organism of every record.
- `profiles_A.tsv` and `profiles_B.tsv` give the noise-free trajectories.

## 1. What is worth saying

- **Puzzle name:** Brook.
- **STEM anchor:** co-abundance binning.
  - In a set of environmental samples, every fragment of one genome is present at nearly the same relative abundance, so fragments from one organism share an abundance profile across samples.
  - Metagenome binners rely on this, for example CONCOCT (Alneberg et al. 2014, *Nature Methods* 11:1144) and MetaBAT (Kang et al. 2015, *PeerJ* 3:e1165).
  - A per-fragment composition signature, such as GC or k-mer frequency, is the second axis those tools use.
  - In this puzzle composition is idealised to one digit per organism.
  - **Fictional assumptions:**
    - The abundance scale is floor(log2(copies)) + 1, clipped to 1–9.
    - There are 16 samples.
    - The seasonal cycle has a period of 8 samples.
    - The sampling noise is ±1 with probability 0.15 per digit.
- **Scientific foothold:** any civilisation that sequences its environment will find that pieces of one organism rise and fall together. The table needs no shared language, only shared chemistry and counting.
- **Sender's choice:** the sender spends its bandwidth on a time series of its own biosphere, not on a picture of itself, and highlights one organism by how it behaves.
- **Central insight:**
  - **A:** "One small organism doubled every sample and pushed out the biggest organisms in their world."
  - **B:** "One small organism is held at exactly one level whatever the season, and the biggest is harvested on a schedule: they farm."
- **Decision:**
  - **A:** this supports concern for the sender, which may be facing a fast-spreading organism. It does not show a threat to us: nothing indicates the organism could travel, or what the sender wants (a warning, a request for help or a boast).
  - **B:** this supports an inference of deliberate biological control, which is a capability. It says nothing about intent toward us.

**Design test, the same science with different senders:** both variants share the biosphere, the encoding and eight seasonal organisms. Only the behaviour of two organisms differs, and that changes the reading from "something is happening to them" (A) to "they are doing something" (B).

## 2. Ladder of discoveries

| Layer | Key | Evidence that earns credit |
|---|---|---|
| Structure | 140 records separated by single 0s. Each record is 17 digits, all 1–9. | Splits on 0 and finds every record exactly 17 long, then shows that digit 1 takes only 9 values. |
| STEM referent | Records are fragments; digit 1 is an organism's composition class; digits 2–17 are abundance over 16 samples. The rival reading is 140 independent sensors or stations. | **Shared feature:** records sharing digit 1 share a profile (within-class r ≈ 0.9, between-class r ≈ 0). **Distinguishing feature:** group sizes are very unequal (40, 28, 22, 16, 12, 9, 6, 4, 3), like genome sizes, and the class digit predicts the profile. Independent stations would not share a constant label that predicts their whole trajectory. |
| Semantics | Columns are successive samples (time). Most organisms cycle with period 8 ("seasons"). The scale is plausibly logarithmic. | **Held-out test:** from 8 of a group's fragments, predict the consensus profile of the rest within ±1 per sample. Also recover the period-8 cycle and the phase offsets between organisms. |
| Sender and stakes | **A:** the class-1 organism (3 fragments) rises one step per sample from sample 5, and classes 3, 7 and 5 (the three largest) fall late. **B:** class 1 is constant at 5; class 3 follows a period-4 sawtooth (4, 5, 6, 4). | **A:** a monotone rise through the whole range in the smallest organism, with the largest falling at the same time; states that if the scale is log2 this is a doubling per sample, and says what is unresolved (scale, cause, intent, transmissibility). **B:** identifies that the constant organism ignores the seasonal cycle every other organism follows, and that the sawtooth is non-biological regularity, and infers control while saying cultivation, preservation and other purposes cannot be told apart. |

**Fairness check**
- Everything is recoverable from the payload alone.
- No external reference is needed. Knowing that metagenome binning exists helps, but the grouping is visible by correlation.
- The log2 scale cannot be proven from the payload. Treat it as a hypothesis the solver should flag, not as a gate.

**Hint ladder**
- **S1:** structure.
- **S2:** composition grouping.
- **S3:** columns as samples over time.
- **S4:** look for the organism that does not follow the seasons.
- **S5:** the log-scale anchor.

These are listed in the public README. S1 unlocks Structure, S2 the STEM referent, S3 and S4 Semantics, and S5 supports the stakes.

## 3. Variants

| Variant | Capability profile | Situation or purpose | Observable difference | Strongest concern judgment |
|---|---|---|---|---|
| A, bloom | Can sample and sequence its biosphere repeatedly. Nothing indicates control of it. | Possibly reporting a takeover by a small organism, which could be a warning or a call for help. | Class 1 rises 1 → 9 from sample 5 on; classes 3, 7 and 5 decline after sample 8. | Concern for the sender is supported. Concern for humanity is not established: transmissibility and intent are unknown. A good answer says what would change this, for example a later signal showing the organism's genome or a launch. |
| B, husbandry | Can hold an organism at a set abundance against seasonal change, and harvest another on a fixed schedule. | Demonstrating agriculture or bioengineering competence. | Class 1 is constant at 5; class 3 follows a period-4 sawtooth instead of the period-8 cycle. | It shows a biological-control capability, with intent unresolved. Moderate attention is warranted, not alarm. |

**Counterfactual check:** swap class 1's trajectory between A and B, and the "takeover" and "control" readings swap with it. The structure, referent and seasonal semantics survive unchanged.

## 4. Scoring anchors (to be confirmed after the pilot)

The template's five 0/10/20 dimensions, with these concrete 20-point tests:
- **Structure:** reports 140 records × 17 digits with the separator and the 9-valued first digit, and verifies the record length across the whole signal.
- **STEM:** groups by first digit and shows within-group agreement versus between-group disagreement, and rejects the independent-sensors reading with the group-size or label argument.
- **Meaning:** columns as time samples, the period-8 cycle, and the held-out profile prediction for one group.
- **Sender:** **A:** a doubling-per-sample bloom (with the scale caveat) together with the decline of the largest groups. **B:** a constant level that ignores the season, plus the sawtooth harvest. Either way, names what cannot be established.
- **Judgment:** weighs at least two readings (for example warning versus boast in A, farming versus preservation in B) and names a concrete observation that would change the verdict.

**Checksums (sha256):** see `SHA256SUMS` in this folder.

**Worked example**
- In A, `decode.py` reports class 1 with consensus 1111123356789999 and a late slope of +0.81.
- In B, the same class reads 5555555555555555 (CONSTANT).
