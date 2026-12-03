# Vesper · facilitator copy

**Scientific anchor.** Repeated detection in a closed population, as in ecological capture–recapture or estimating how many distinct objects an incomplete survey misses. The Python simulator supplies exact expected cell counts for three independent passes with a common detection probability within each frame. A frame is a separate census. Units are objects. Counts are synthetic integers with no sampling noise. No outside catalogue, species identity or cipher is required.

**Sender's choice.** The easiest thing to transmit would be the total hits per pass. Both signals give exactly the same sequence of those totals, 2048, 1536, 1024, 512. The sender instead spends bandwidth on which detections coincide. Those overlaps let a recipient ask whether there are fewer objects to find or whether the same objects have become harder to detect.

### Worked decode

Each row gives a three-pass detection history and the number having exactly that history. The seven nonempty histories appear in binary order. The trailer sums distinct objects seen at least once. The all-miss cell is invisible. A frame alone does not tell us whether these are organisms, catalogue entries or sources observed through three instruments. Accept equivalent interpretations.

In frame 4 of signal 31 each single-hit cell is 392, each two-hit cell is 56 and the triple is 8. Cover the triple before calculating: the ratio 56/392 predicts a triple of 56 × 56/392 = 8. Each pass saw 512. The first two share 64. Under independence the second detects 64/512 = 1/8 of what the first saw, so the inferred population is 512/(1/8) = 4096. Of these, 2744 went undetected in all three passes. Frame 4 of 17 instead gives 128 for each visible cell. Each pass still saw 512, but the overlap of 256 implies a half detection rate and 1024 objects. Swapping the final overlap patterns swaps the evidence about the final state and preserves every final per-pass total.

| Signal | Effective population across frames | Detection probabilities | Decision supported by the signal |
|---|---|---|---|
| 17 | 4096, 3072, 2048, 1024 | 1/2 throughout | The sender documents a shrinking observable population under the model. Ask what was counted and whether the frame boundaries or survey region changed before diagnosing a loss. |
| 31 | 4096 throughout | 1/2, 3/8, 1/4, 1/8 | The sender documents declining survey completeness. A fading instrument, shorter exposure or harder targets could all fit. Ask for a calibration source or an independent census. |

A shift in range or a permanently invisible subpopulation can mimic population loss. These tables cannot establish cause, a threat to Earth, a particular kind of instrument, or absolute population without assumptions. The variants ask what the sender has chosen to document. No intention to warn or deceive is required.

### Hints (one at a time)

1. Count the possible three-position headers. Which one never occurs? What does the last line count?
2. Sum every row with a plus in position one. Among those objects, how many also have a plus in position two?
3. If the passes independently see the same fraction, their overlap divided by the first pass estimates that fraction. Compare frames using both that fraction and the first-pass total.

### Frozen findings and scoring anchors

Award 0 for absent or unsupported reasoning, 10 for the partial test, and 20 for the full test. Alternative scientific accounts can earn the same credit by matching the observable predictions.

| Finding / dimension | 10 | 20 |
|---|---|---|
| F1 Structure | Finds three binary positions or the checksum. | Identifies seven nonempty categories and verifies a checksum in a second frame. |
| F2 STEM reasoning | Suggests overlap, repeat detections or a product distribution. | Uses numeric overlaps in two frames to discriminate changing detection from changing scale under a stated model. |
| F3 Meaning | Explains one marginal or missing cell. | Gives a relationship fitted without the triple cell and checks its numeric prediction in frame 4. An equivalent held-out cell test earns full credit. |
| F4 Sender | Connects the choice to repeat measurement or monitoring. | Explains what this signal's overlaps reveal beyond the declining marginal and names an unidentifiable quantity or cause. |
| F5 Concern | Grounds a concern judgment in one decoded fact. | Weighs two evidence-compatible explanations and names a measurement that would distinguish them. |

Use the [run record and scorecard](../../PUZZLE_TEMPLATE.md#5-measure-turns-and-tokens-to-each-finding). At first evidence for F1–F5 record the quote or calculation, turn, cumulative calls and observed token usage, plus any hint. Record model, effort, tools, budget and signal hash before starting. Save blind and assisted scores separately. Hint score is max(0, 100 − h²). Missing telemetry is unavailable.

### Verification

From the repository root, run these with Python 3.10 or newer:

```sh
python3 vesper/spoilers/generate.py
sha256sum -c vesper/spoilers/SHA256SUMS
python3 vesper/spoilers/check.py
```

The decoder reads the release files, reconstructs population from two marginal counts and their overlap, predicts the triple cell without using it, and independently recovers the missed cell. Both signals passed mechanical validation. See the [blind pilot and subsequent sweep](../runs/2026-12-02/README.md).

For tool-assisted play, register `python3 /absolute/path/to/hint_server.py /absolute/path/to/run-hints.log` as an MCP stdio server. Give each solver a fresh log and access only to the advertised tool. Count distinct valid hint numbers in the log. The sweep used the same three hint texts and tool description.
