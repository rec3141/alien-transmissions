# Cairn signal B: blind run notes (scorer's working file)

Rubric: PUZZLE_TEMPLATE §4, with five dimensions scored 0, 10 or 20 (Structure, STEM, Meaning, Sender, Judgment). Tokens are cumulative output (thinking) from the session's result events.

| Run | Model / effort | Turns (model calls) | Out tok (think) | Blind reading | S | STEM | M | Snd | J | Total | Hints | Hint score |
|---|---|---:|---:|---|---|---|---|---|---|---:|---:|---:|
| 01 | fable high | 2 (26) | 130,732 (99,065) | Chart of nuclides holding counts of atoms. A 12-Jupiter body in solar proportions, held in a thermal-neutron flux of 10¹⁰ per cm² per second for 1,500 to 4,000 years, with fast-particle bombardment. "Concerned … because of what it describes" | 20 | 20 | 20 | 20 | 10 | 90 | 0 | 100 |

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
