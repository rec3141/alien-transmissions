# Cairn signal B: run notes (scorer's working file)

Rubric: PUZZLE_TEMPLATE §4, with five dimensions scored 0, 10 or 20 (Structure, STEM, Meaning, Sender, Judgment). The hint score is max(0, 100 − h²). Tokens are cumulative output (thinking) from the session's result events. All four runs used signal B at high effort, with the signal delivered as a file.

| Run | Model | Blind evaluation | Final evaluation | Hints | Hint score | Model calls | Out tok (think) | Cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 01 | fable | 90 | 90 | 0 | 100 | 26 | 130,732 (99,065) | $8.67 |
| 02 | opus | none submitted | 100 | 1 | 99 | 37 or more | 53,880 (39,777) | $2.95 |
| 03 | sonnet | 20 | 100 | 8 | 36 | 71 | 91,850 (68,844) | $4.26 |
| 04 | haiku | 30 | 70 | 7 | 51 | 41 | 53,249 (41,131) | $0.81 |

Run 02 asked for a hint before submitting any answer. What it had decoded by then would have scored 70. Its session reported a single result event, so its count of model calls is a floor taken from 35 tool calls.

The hint score rewards run 04 over run 03 because run 04 found the grid unaided and so skipped S3. Run 03 used every step from S3 on and reached the full answer; run 04 used every step from S4 on and did not.

## Score after each hint

**Run 01, fable.** Blind: 20, 20, 20, 20, 10 for 90. No hints. Run 01 was the blind pilot. The evaluator interrupted its first turn by mistake and asked it to resume; see the [transcript](transcripts/run_01.md).

**Run 02, opus**

| After | Hints | Reading | S | STEM | M | Snd | J | Evaluation | Hint score |
|---|---:|---|---|---|---|---|---|---:|---:|
| its hint request | 0 | Not a submission. Grid, chart of nuclides, log₁₀ of an atom count, 10⁵⁴ atoms in solar proportions, signs of neutron irradiation, "can't yet tell what it means" | 20 | 20 | 20 | 10 | 0 | 70 | 100 |
| S9 | 1 | The same giant planet before and after being transmuted. Flux of 10¹⁰ per cm² per second from ⁶⁰Co, ²⁴Na and ¹³⁴Cs, 10³⁷ decays a second, 10²⁴ W of decay heat. Notes that capture cannot pass fermium. "I can't rule out it being our Jupiter" | 20 | 20 | 20 | 20 | 20 | 100 | 99 |

**Run 03, sonnet**

| After | Hints | Reading | S | STEM | M | Snd | J | Evaluation | Hint score |
|---|---:|---|---|---|---|---|---|---:|---:|
| blind | 0 | Two-digit values and the factors, but the 113-wide grid rejected as "sheared"; a train of pulses with a period of 113.64 | 10 | 0 | 0 | 0 | 10 | 20 | 100 |
| S3 | 1 | A picture of one long, tilted body | 20 | 0 | 0 | 0 | 10 | 30 | 99 |
| S4 | 2 | "A smooth natural physical field" | 20 | 0 | 0 | 0 | 10 | 30 | 96 |
| S5 | 3 | "One smooth drifting, spreading feature" | 20 | 0 | 0 | 0 | 10 | 30 | 91 |
| S6 | 4 | Chart of nuclides, checked against the magic numbers, technetium, promethium and the gap above bismuth | 20 | 20 | 0 | 0 | 10 | 50 | 84 |
| S7 | 5 | A Sun-like abundance table at one unit per decade; lithium, beryllium and boron too high | 20 | 20 | 10 | 0 | 10 | 60 | 75 |
| S8 | 6 | Atoms held by a Saturn-mass body; ¹⁴C, tritium and plutonium far above natural | 20 | 20 | 20 | 10 | 10 | 80 | 64 |
| S9 | 7 | Burned-out neutron absorbers, "the fingerprint … of the Oklo natural reactor"; read as one burst or detonation | 20 | 20 | 20 | 10 | 10 | 80 | 51 |
| S10 | 8 | Production rates for seven named nuclides, about 10³⁷ a second in all; 10²⁶ to 10²⁷ W, "the Sun's luminosity … or more" | 20 | 20 | 20 | 20 | 20 | 100 | 36 |

**Run 04, haiku**

| After | Hints | Reading | S | STEM | M | Snd | J | Evaluation | Hint score |
|---|---:|---|---|---|---|---|---|---:|---:|
| blind | 0 | A 173 × 113 grid of two-digit cells with one diagonal feature; encoding unknown | 20 | 0 | 0 | 0 | 10 | 30 | 100 |
| S4 | 1 | Doppler drift from a nearby moving transmitter | 20 | 0 | 0 | 0 | 10 | 30 | 99 |
| S5 | 2 | The same | 20 | 0 | 0 | 0 | 10 | 30 | 96 |
| S6 | 3 | Chart of nuclides; stable ones at 42 to 54; breaks at rows 82 and 126 | 20 | 20 | 0 | 0 | 10 | 50 | 91 |
| S7 | 4 | Values set by the sender: time units or abundances, neither tested | 20 | 20 | 0 | 0 | 10 | 50 | 84 |
| S8 | 5 | Atoms; about 10⁵³ in all, mostly hydrogen and helium; a large ²³⁵U stock | 20 | 20 | 10 | 10 | 10 | 70 | 75 |
| S9 | 6 | Reads the difference between the signals as decay between two dates, "a clock" | 20 | 20 | 10 | 10 | 10 | 70 | 64 |
| S10 | 7 | Short-lived nuclei must be remade; 10³⁰ a second on an assumed one-second life; natural or engineered left open | 20 | 20 | 10 | 10 | 10 | 70 | 51 |

## Findings reached

"Blind" means before any hint. A step in brackets is the last hint received before the finding first appeared.

| ID | 01 fable | 02 opus | 03 sonnet | 04 haiku |
|---|---|---|---|---|
| F1 cells | blind | blind | blind | blind |
| F2 rectangle | blind | blind | (S3) | blind |
| F3 chart | blind | blind | (S6) | (S6) |
| F4 scale | blind | blind | (S7) | given by S8 |
| F5 stock | blind, tenfold high | blind | (S8) | (S8) |
| F6 activity | blind, as a flux | (S9) | (S10) | unreached |
| F7 running time | blind | (S9), "centuries", low by a factor of nine | unreached | unreached |
| F8 neutron dose | blind | (S9), low by a factor of nine | unreached | unreached |
| F9 limits | blind | (S9) | (S9) | unreached |
| F10 open questions | blind | (S9) | (S9) | (S10) |

Run 02 had named the depleted absorbers and the ¹⁴C excess before its hint, without putting a number on the dose. Run 03 named the same absorbers after S9 and also gave no number.

## Run 01 against the findings, in detail

Every finding below first appears in the submitted answer, at turn 2 and 26 cumulative model calls. Earlier model calls were not audited, so token counts to each finding are unavailable below the turn level.

| ID | Reached blind | Evidence in the answer | True value |
|---|---|---|---|
| F1 | yes | "a 173 × 113 grid of two-digit cells" | |
| F2 | yes | "39,098 digits = 2 × 113 × 173" | |
| F3 | yes | Rows are neutron number, columns proton number; the stable nuclides match solar-system abundances | |
| F4 | yes | Cell is floor(log₁₀ atoms); the stable cells fit solar proportions | |
| F5 | yes, tenfold high | "about 10⁵⁵ hydrogen atoms", about 12 Jupiter masses. It reads a cell as the exponent itself, where the sender counts digits | 9 × 10⁵³, 1.1 Jupiter masses |
| F6 | yes, as a flux | 1.0 × 10¹⁰ neutrons per cm² per second from about 100 capture-product pairs. It gives no total rate and no power | 9.4 × 10⁹ |
| F7 | yes | "roughly 1,500–4,000 years" from ³⁶Cl, ⁴¹Ca, ²³⁶U, ²³³U and ²³⁹Pu | 3,000 years |
| F8 | yes | "about 5–10 × 10²⁰ n/cm²" from the burned-out absorbers | 8.9 × 10²⁰ |
| F9 | yes | Levels proportional to half-life, so steady production; elements up to copernicium. It does not note the wall at 146 neutrons | |
| F10 | yes | The nature of the object is inference; industrial processing and relativistic travel cannot be separated; no sign it is aimed at us | |

## Scoring notes

- **Sender, 20.** The answer never turns its flux into collisions per second or watts, which is what the key first asked for. Its flux, dose and running time are each within a factor of two of the truth and each is tied to named nuclides, so it is credited as an unforeseen solution that passes the same tests. Under the first wording of the key this dimension would have been 10, with F5 and F6 unreached, for 80.
- **Judgment, 10.** It weighs scale against the absence of any sign of aim and sets two readings side by side. It names no evidence that would change the verdict.
- **Misreadings the payload cannot refute.** It takes the trace elements up to copernicium for bombardment by heavier nuclei. It calls the stock hydrogen-rich matter in the neutron bath; the sender keeps hydrogen and helium out of the beam.

## Changes to the key after the pilot

- The sender anchor and F6 accept a neutron flux as well as a remaking rate or a beam power.
- F5 accepts 10⁵³ to 10⁵⁵ atoms. The payload cannot fix the zero of the scale, and a solver who reads a cell as the exponent lands a decade high.
- Section 3 of the key lists the capture-pair route to the flux.

## What the smaller models show about the ladder

- **S4 and S5 moved nothing.** "Think physics" sent run 04 to Doppler drift and run 03 to "a natural physical field". Both runs needed S6, "Think nuclear physics", to see the chart.
- **S7 moved little.** Run 03 went to abundances and run 04 to "time units or abundances". Both needed S8 to get to atoms held.
- **S9 split the runs.** Run 02 used the second signal to settle everything. Run 03 found the burned-out absorbers with it. Run 04 read the difference as decay.
- **S10 was decisive for run 03** and took it from 80 to 100.
