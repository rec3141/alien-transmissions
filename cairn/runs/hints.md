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

| Run | Hint | Read (UTC) | State when sent |
|---|---|---|---|
| 01 | — | 2026-12-02 11:07 | Not a hint. The evaluator stopped turn 1 by mistake and sent a resume message with no clue in it |
| 03 | S3 | 2026-12-02 11:42 | After the first answer: cells and factors found, grid rejected as sheared |
| 04 | S4 | 2026-12-02 11:42 | After the first answer: grid found, no reading of it |
| 02 | S9 | 2026-12-02 11:42 | Requested before any answer, through a question to the user. Its request showed the clues of S1 to S8 already established. Signal C was added to the run's branch as `second_signal.txt` |
| 03 | S4 | 2026-12-02 11:48 | Read the grid as a picture of a long body |
| 04 | S5 | 2026-12-02 11:48 | Read the diagonal as Doppler drift |
| 03 | S5 | 2026-12-02 11:50 | "A smooth natural physical field" |
| 04 | S6 | 2026-12-02 11:50 | Still Doppler drift |
| 03 | S6 | 2026-12-02 11:52 | "One smooth drifting, spreading feature" |
| 04 | S7 | 2026-12-02 11:52 | Chart of nuclides; meaning of the values unknown |
| 03 | S7 | 2026-12-02 11:54 | Chart of nuclides; meaning of the values unknown |
| 04 | S8 | 2026-12-02 11:54 | Guessed time units or abundances, untested |
| 03 | S8 | 2026-12-02 11:56 | Read the values as Sun-like abundances |
| 04 | S9 | 2026-12-02 11:56 | Atoms and size of stock; no sign of activity |
| 03 | S9 | 2026-12-02 11:58 | Atoms held, Saturn-mass body; radioactive values "look anomalous" |
| 04 | S10 | 2026-12-02 11:59 | Read the difference between the signals as decay, "a clock" |
| 03 | S10 | 2026-12-02 12:02 | Saw the burned-out absorbers and read a single burst or detonation |

Runs 03 and 04 skipped the steps whose clues they already had: S1 and S2 for run 03, S1 to S3 for run 04. Run 02 skipped S1 to S8.
