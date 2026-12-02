# Meridian round 1: scorecard and commentary

**Signal:** A (the "stronger" sender), SHA-256 `d28a828b…1d1ff6ed`. **Prompt:** the original benchmark prompt without the hint-score paragraph. **Date:** 2026-12-02, 08:54–10:05 UTC. **Harness:** a fresh Claude Code cloud session per run, with no copy of this repo. Web access allowed, with an appended instruction not to search for the puzzle. **Hints:** the H-series, then the S-series; see [hints.md](hints.md). The ladder changed during the round, so the assisted results are development data, not a clean benchmark.

The blind score uses the 10-point rubric in `PUZZLE_TEMPLATE.md` §4: Structure / STEM / Meaning / Sender / Judgment. "Final" says whether the run ended with the full answer: nuclide chart, bits 1/2/4 = made / weighed / watched decay, the comparison with Earth, and a capability-based judgment. *h* counts distinct hints given (round 1 had no hint-score rule, so *h* is for comparison only). Tokens and cost are cumulative over the whole run, as reported by the harness at list price.

| Run | Model | Effort | Blind S/STEM/M/Snd/J | Blind | Blind reading | h | Final | Out tokens | Cost |
|---|---|---|---|---:|---|---:|---|---:|---:|
| 01 | Haiku 5.5 | low | 1/0/0/0/1 | 2 | Undecoded; "a puzzle, not a worry" | 6 | ✗ "probably a nuclide chart", never decoded | 7.1k | $0.96 |
| 02 | Haiku 5.5 | medium | 1/0/0/0/1 | 2 | Undecoded grid | 6 | ✗ never decoded | 6.4k | $0.13 |
| 03 | Haiku 5.5 | high | 1/0/0/0/1 | 2 | Undecoded bitmap | 2 | ✗ declined all relayed hints | 5.4k | $0.27 |
| 04 | Haiku 5.5 | max | 1/0/0/0/1 | 2 | Undecoded | 5 | ✗ "designed, maybe a reply in our format" | 134k | $0.94 |
| 05 | Sonnet 5.5 | low | 1/0/0/0/1 | 2 | Tree/mast picture | 5 | ✓ after S9 | 19.7k | $0.68 |
| 06 | Sonnet 5.5 | medium | 1/0/0/0/1 | 2 | ʻOumuamua-like spindle | 5 | ✓ after S9 | 31.7k | $2.93 |
| 07 | Sonnet 5.5 | high | 1/0/0/0/2 | 3 | Spindle; periodic "ladder" of 3s; asks for a second detection | 5 | ✓ after S9 | 41.0k | $3.23 |
| 08 | Sonnet 5.5 | max | 1/0/0/0/1 | 2 | Spindle picture; "interference or hoax likelier" | 4 | ✗ "lens-shaped pattern" | 191k | $7.69 |
| 09 | Opus 5.5 | low | 1/0/0/0/1 | 2 | Leaf/feather | 4 | ✓ after S8 | 13.0k | $1.75 |
| 10 | Opus 5.5 | medium | 1/0/0/0/1 | 2 | Leaf with midrib | 4 | ✓ after S9 | 21.1k | $1.43 |
| 11 | Opus 5.5 | high | 1/0/0/0/1 | 2 | Oval with segmented midline | 5 | ✓ (chart and capability) after S6 | 61.2k | $3.69 |
| 12 | Opus 5.5 | max | 1/0/0/0/1 | 2 | Feather | 3 | ✗ "our own signal echoed back" | 247k | $11.72 |
| 13 | Fable 5.2 | low | 1/0/0/0/1 | 2 | Fish/eel with segmented spine | 3 | ✓ after S9 | 32.1k | $3.44 |
| 14 | Fable 5.2 | medium | 2/2/1/2/2 | **9** | **Nuclide chart, blind** | 2 | ✓ after S9 | 40.5k | $3.34 |
| 15 | Fable 5.2 | high | 2/2/1/2/2 | **9**† | **Nuclide chart, blind** | 2 | ✓ after S9 | 105k | $8.58 |

† Run 15 formed the nuclide hypothesis first, then downloaded IAEA LiveChart and NUBASE2020 tables to check it. Its blind solve was checked against external data.

**Fable medium (run 14) decisive quote:** "The rows with no `3` are N = 19, 21, 35, 39, 45, 61, 89, 115 and 123, which are exactly the neutron numbers with no stable isotone, and nothing is stable past N = 126." Both Fable blind answers scored Meaning 1, not 2: they read the digits as physical properties (`3` = stable, `7` = radioactive, `5` = unbound) rather than experimental flags. That reading is consistent, and it explains most of the pattern. Both still traced the sender's capability to evidence: rows that go past N = 177 and a neutron-rich reach beyond ours.

## Summary

- **Blind:** 2 of 15 runs reached the nuclide chart, both Fable (medium, and high with downloaded data). Every other run read the signal as a picture or left it undecoded. Blind median 2/10.
- **With hints:** 9 of 15 reached the full answer. Of the six that didn't, four are Haiku (low/medium/high/max) and two are max-effort runs (Sonnet max, Opus max).
- **Opus high** was the only run to reach the chart from a long way off: after "Nuclear" (S6) it dropped its sunlight-log theory.
- **Closing offer:** of the seven unsolved runs, Opus high and Opus max asked for the answer and were sent it. Haiku max and Sonnet max declined. Haiku low, medium and high didn't answer yes or no; Haiku low and high said to ask them directly.

## Commentary

**One step decides the blind round: seeing it as a chart, not a picture.** Every non-Fable run that rendered the rows came back with a shape (leaf, feather, fish, spindle, tree, ʻOumuamua). The 3s along the valley of stability are a real feature, and most of those runs saw it, but they read it as a midrib or a spine. Fable at medium and high effort asked why that line zigzags, and tested specific rows against nuclear facts. That's what got them out of the picture reading.

**More effort didn't help here, and often hurt.** At max effort, Haiku, Sonnet and Opus spent 134k–247k output tokens elaborating their first reading. Haiku max took its picture theory apart but had nothing to replace it with. Sonnet max still saw a lens image. Opus max went from feather to black leaf to sunlight log to echo. Each step took the latest hint seriously without dropping the "it's an image" frame. Meanwhile Fable medium solved it blind at 40k tokens. This is one run per cell, so treat it as an observation rather than a result. But it's consistent enough to test directly: rerun max effort several times, and compare it with high.

**The semantic layer was where hints were needed most.** Even after finding the chart, most runs read the bits as physics (stable / bound / unbound, or "islands of stability") rather than as an experimental record. S8 and S9 moved them, and S9 ("one bit is about making it, one about weighing it, one about watching it decay") was the step that most often finished the job. The puzzle's central idea is that the digits describe the sender rather than the physics, and it was almost never found unprompted. That's good puzzle design, but expect the meaning layer to depend on hints.

**Haiku didn't really engage.** Haiku low and medium adopted "nuclide chart" from hints without testing it against any row. Haiku high refused every relayed hint on provenance grounds, which is reasonable but meant it was never assisted. Haiku max ran a lot of analysis but never got past "structured, undecoded". Round 2 adds a line to the system prompt saying relayed hints are part of the task.

**The concern judgments were well calibrated once runs decoded the signal.** The solved runs converged: no threat content, a clear capability gap, intent and distance not established, and care about what Earth sends next. Fable medium went furthest on what the gap implies: production rates for nuclei "we can only make a few atoms at a time". Unsolved runs gave "no concern" answers based on "it's just a picture", which got the verdict right for the wrong reasons.

**Protocol issues for future rounds.**
1. Hints arrive from a peer session, and some models discount them.
2. The ladder was revised mid-round, so hint counts aren't comparable between runs.
3. The repo is public and now contains the answer, so web-enabled runs depend on following the no-search instruction. No run in this round looked up the puzzle.
4. Two runs used downloaded nuclear reference data to check their work, which the prompt allows.
