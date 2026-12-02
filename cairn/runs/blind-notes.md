# Cairn signal B: blind run notes (scorer's working file)

Rubric: PUZZLE_TEMPLATE §4, with five dimensions scored 0, 10 or 20 (Structure, STEM, Meaning, Sender, Judgment). Tokens are cumulative output (thinking) from the session's result events.

| Run | Model / effort | Turns (model calls) | Out tok (think) | Blind reading | S | STEM | M | Snd | J | Total | Hints | Hint score |
|---|---|---:|---:|---|---|---|---|---|---|---:|---:|---:|
| 01 | fable high | 2 (26) | 130,732 (99,065) | Chart of nuclides holding counts of atoms. A 12-Jupiter body in solar proportions, held in a thermal-neutron flux of 10¹⁰ per cm² per second for 1,500 to 4,000 years, with fast-particle bombardment. "Concerned … because of what it describes" | 20 | 20 | 20 | 20 | 10 | 90 | 0 | 100 |
| 03 | sonnet high | 1 (31) | 24,745 (16,042) | Two-digit values and the factors 2 × 113 × 173, but it rejects the 113-wide grid as "sheared" and reads a train of about 170 pulses with a period of 113.64. "I can't say yet" | 10 | 0 | 0 | 0 | 10 | 20 | 0 | 100 |
| 04 | haiku high | 1 (21) | 26,920 (20,970) | A 173 × 113 grid of two-digit cells with one diagonal feature and a bright ridge. Encoding unknown. "I can't say yet" | 20 | 0 | 0 | 0 | 10 | 30 | 0 | 100 |

Run 01 was the blind pilot. The evaluator interrupted its first turn by mistake and asked it to resume; see the [transcript](transcripts/run_01.md).

## Run 01 against the findings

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

## Runs 02 to 04

- **Run 02 (opus high)** has not submitted an answer. At 11:36Z it stopped on a question to the user asking for the first hint. Its question says it has the grid, the chart of nuclides, values as log₁₀ of an atom count, a stock of about 10⁵⁴ atoms in solar proportions (1.3 Jupiter masses), depleted ¹⁴⁹Sm, ¹⁵⁵Gd, ¹⁵⁷Gd and ¹¹³Cd, bred plutonium to curium, a superheavy tail and enhanced Li, Be and B, and that it "can't yet tell what it means". That covers F1 to F5. Nothing is scored until it answers. By the ladder its next hint would be S9.
- **Run 03 (sonnet high)** measured the band's drift of 0.64 cells per row and took it for a period that is not a whole number. It also saw that even and odd rows differ, three high spikes against one, which is the odd–even pattern of stable nuclides. F1 reached; F2 found and then rejected. Next hint: S3.
- **Run 04 (haiku high)** noticed that "rows 147 onward start a different block, sparse and shifted". That is the wall at 146 neutrons and the tail above uranium. F1 and F2 reached. Next hint: S4.

Both 03 and 04 ended their first answer by asking whether to take a hint. None has been sent.
