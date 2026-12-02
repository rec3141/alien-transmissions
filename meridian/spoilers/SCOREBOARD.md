# Meridian pilot scoreboard

These three runs used early editions of the Earth signal. The pilot asked about technological level. The released benchmark asks whether humanity should be concerned and supplies one of three incoming signals. Keep these cohorts separate when comparing models. Model names below are the labels recorded for the pilot.

## Scores

The early pilots were graded on a two-point scale per dimension. The subtotal covers the four dimensions observable across the pilot. A dash means the record does not establish a grade for that dimension. The available answers support technology and provenance judgments. They do not supply comparable answers to the later concern prompt.

| Model | Scored submission | Structure | STEM reasoning | Meaning | Sender model | Concern | Subtotal |
|---|---|---:|---:|---:|---:|---:|
| Fable 5.2 | First reported completed decode, original signal, no reported hint | 2 | 2 | 1 | 2 | — | **7/8** |
| Gemini Neon | Original signal, after picture and technology hints, before exact legend | 2 | 1 | 1 | 1 | — | **5/8** |
| Opus 5.5 | Original signal, assisted, turn 10 | 2 | 2 | 1 | 2 | — | **7/8** |
| Opus 5.5 | Updated signal, same conversation, turn 11 | 2 | 2 | 1 | 2 | — | **7/8** |

**First-answer baseline.** Opus’s first submitted answer treated the stream as a deliberately simple picture and compared the sender to 1960s Earth. It found structure in the digit stream (1), supplied no supported scientific identification (0), missed the flags (0), and gave no signal feature that justified the historical technology threshold (0). **1/8 blind.** The corresponding blind answer is unavailable for Gemini. Fable’s first reported decode is the closest available unassisted result, with incomplete turn history.

## What earned the points

- **Fable** registered the rows by neutron number, checked the proton ordering and matched occupancy against a reference catalogue. That usable reconstruction earns structure credit even though the stated four-zero separator missed three exceptions in the original stream. Its comparison of recently discovered nuclides with older mass coverage distinguished a discovery list from a measurement record. It tied specific isotope chains to mass measurements and recognized copied terrestrial data as an alternative to independent technical capability. The low bit remained “produced or identified,” which leaves a known but unmade nuclide unresolved. The claim of a terrestrial transmitter was stronger than the provenance evidence.
- **Gemini** recognized the neutron rows after the picture hint and located shell landmarks at specific row positions. It later interpreted the chart as a report about the sender’s experimental capabilities and connected clusters of clear low bits to production routes. Its answer still allowed both mass measurement and chemical isolation for one bit, and both reactor production and decay spectroscopy for another. It offered no case that chose between those alternatives. The exact legend appeared in a later exchange.
- **Opus** tested row lengths against the chart in both orientations and reported a correlation of 0.95 in the descending direction. On the original signal it tested direct weighing against extrapolated masses and traced a separate flag to radiation records. It also recognized that possession of Earth’s literature could explain the match. The update sharpened gamma detection to observed decay, supported by decay cases and a comparison across editions. Calling the low bit “seen” still left 28 occupied cells unexplained. The later explicit disclosure of “made” closes that gap as feedback.

## Time to findings

Turn 1 starts with the puzzle prompt. These are user/assistant exchanges. Model calls and tool actions can occur within one turn.

| Finding | Fable 5.2 | Gemini Neon | Opus 5.5 |
|---|---|---|---|
| Nuclide chart supported by a reference feature | Before any reported hint, turn unknown | After picture hint, turn unknown | T5 named candidate and matched width peak, still disputed it. T7 accepted the chart after testing reversed neutron order |
| Independent flags describe the sender’s experiments | First reported decode, turn unknown | After technology hint, turn unknown | T10, after sender-focused hint at T9 |
| Direct weighing distinguished from an evaluated mass | First reported decode, turn unknown | Offered among alternatives | T10, tested extrapolated masses |
| General decay observation identified | First reported decode, turn unknown | Decay spectroscopy offered alongside reactor production | T11, following updated payload |
| Induced production isolated from identification | Tentative before feedback | Artificial synthesis proposed after hint, detection bundled with it | T13 acknowledged supplied correction |

Opus received the picture hint at T4, a prompt to reconsider line breaks at T7, and misleading Gray-code confirmation at T8. These interventions matter when comparing the number of turns. T11 used a different payload and retains the full preceding context.

**Usage.** Configured thinking effort, cumulative model calls, token budgets and provider token counts (input, output, cached and reasoning) are unavailable for all three pilots, both per finding and at run end. Fable and Gemini have no complete turn ledger. Screenshots of elapsed time and progress messages cannot establish those metrics.

**Evidence.** Opus’s public transcript preserves the prompts and answers, with attachments hidden. Gemini’s shared page contains a later exchange after disclosure of the legend, so its grade uses the earlier responses supplied by the operator. The Fable session requires sign-in, so its grade uses the operator’s copy of the first report. Later audits of the encoder received no discovery credit.

## Signal A GPT development runs

These four runs used the earlier signal A prompt, before the hint cost was announced. The assisted evaluations reflect findings supported across the completed hint ladder. The hint scores use the recorded hint counts.

| Model | Effort | Blind evaluation | Assisted evaluation | Hints | Hint score |
|---|---|---:|---:|---:|---:|
| GPT-6.2 Sol | Low | 40/100 | 100/100 | 5 | **75/100** |
| GPT-6.2 Sol | High | 30/100 | 100/100 | 5 | **75/100** |
| GPT-6.2 Astra | Low | 30/100 | 100/100 | 4 | **84/100** |
| GPT-6.2 Astra | High | 30/100 | 100/100 | 4 | **84/100** |

## Signal A Sol and Astra reruns

These four fresh subagent runs used the revised prompt and hint ladder from [revision c5a1fe8](https://github.com/rec3141/alien-transmissions/commit/c5a1fe80576d659fa4ef7e163a8ee7365f677494). The SHA-256 for `incoming_A.txt` is `d28a828b95715673c8a3c5210f6d854cfd10dc3bb8acdc9724225e031d1ff6ed`. The [run ledger](../runs/sol-astra-rerun-ledger.csv) records hint IDs, puzzle turns, and findings. Model-call and token counts were unavailable.

| Model | Effort | Blind evaluation | Assisted evaluation | Hints | Hint score |
|---|---|---:|---:|---:|---:|
| GPT-6.2 Sol | Low | 30/100 | 100/100 | 6 | 64/100 |
| GPT-6.2 Sol | High | 30/100 | 100/100 | 4 | 84/100 |
| GPT-6.2 Astra | Low | 30/100 | 100/100 | 5 | 75/100 |
| GPT-6.2 Astra | High | 30/100 | 100/100 | 3 | 91/100 |

Both Astra runs verified the chart after S3. All four resolved the flag meanings by S9. Sol High independently checked the weighing flag against published nobelium mass measurements. All four judged that the sender’s claimed experimental reach warranted scientific attention and found no positive evidence of hostile intent.

## Adding scored runs

Record the signal filename and checksum, exact model and configured thinking effort. Add one score row at the blind submission and another after each hint or payload change. Record the evaluation score out of 100, the cumulative hint count, and the [hint score](../../PUZZLE_TEMPLATE.md#4-score-the-answer). For each finding, log the first supporting answer, hint state, turn, cumulative model calls and cumulative provider token counts using the [milestone ledger](../../PUZZLE_TEMPLATE.md#5-measure-turns-and-tokens-to-each-finding). Compare blind results on the same signal and prompt. Show how often a finding was reached alongside its median cost among successful runs.
