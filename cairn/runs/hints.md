# Hint ladder and hint log

The ladder is published in the [puzzle README](../README.md#further-hints). Each step gives one small nudge. Send a step only after the previous answer is saved, and skip a step whose clue the run has already established.

| ID | Unlocks | Findings |
|---|---|---|
| S1 | Structure: the length is 2 × 113 × 173 | F2 |
| S2 | Structure: cells are two digits | F1 |
| S3 | Structure: the 113 × 173 rectangle | F2 |
| S4 | STEM referent: a table from physics, not a picture | F3 |
| S5 | STEM referent: both axes count from zero | F3 |
| S6 | STEM referent: the chart of nuclides | F3 |
| S7 | Semantics: the values describe the sender | F4 |
| S8 | Semantics: digits in a count of atoms | F4, F5 |
| S9 | Sender: what the beam adds, seen by comparison | F6, F9 |
| S10 | Sender: rate and power | F6, F7 |

S9 carries a second signal. Give signal C to a run on A or B, and signal A to a run on C. The pair counts as one hint.

## Hint log

| Run | Hint | Sent (UTC) | Notes |
|---|---|---|---|
| 01 | — | 2026-12-02 11:07 | Not a hint. The evaluator stopped turn 1 by mistake and sent a resume message with no clue in it |
| 03 | S3 | 2026-12-02 11:42 | After the first answer. It had the cells and the factors but rejected the 113-wide grid as sheared |
| 04 | S4 | 2026-12-02 11:42 | After the first answer. It had the grid and no reading of it |
| 02 | S9 | 2026-12-02 11:43 | Requested before any answer, through a question to the user. Queued behind that question. Its request shows the clues of S1 to S8 already established. Signal C was added to the run's branch as `second_signal.txt` |
