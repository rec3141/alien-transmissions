# Meridian round 3: priced hints, two mechanisms

**Signal:** A, SHA-256 `d28a828b…1d1ff6ed`. **Models:** Haiku 5.5, Sonnet 5.5, Opus 5.5 and Fable 5.2, all at medium effort, two arms each. **Ladder:** S1–S10 with the new testable S4 (even/odd count of 3s). **Date:** 2026-12-02, 20:25–23:32 UTC. Each run's prompt showed only neutral layer labels (format / subject / comparison / what the digits record).

- **Rung-priced arm** ([PROTOCOL.md](round3/PROTOCOL.md)): a run can request any rung above its highest reached. It gets only that rung, but pays one point of h for every rung it advances.
- **BDM arm** ([PROTOCOL-BDM.md](round3/PROTOCOL-BDM.md)): a sealed bid b ≤ k − r. The price is u·(k − r), with u pre-drawn. The run wins if b ≥ price and pays the price. A losing bid locks that rung.

Hint score = max(0, 100 − h²) in both. Logs: [hints.md](round3/hints.md) and [bids.md](round3/bids.md). Transcripts: [round3/transcripts/](round3/transcripts/).

**BDM commitment verified.** The pre-drawn prices and salt are published in [bdm_draws_revealed.json](round3/bdm_draws_revealed.json). Its SHA-256 is `516e3063d62d0c10ab49ea1a0408f31ad74f971c9d093023cd47111bb0f5da16`, the value committed before launch, and every price in `bids.md` matches its draw. One evaluator slip: the helper was run twice for R3B-opus's S2 bid. The bid was resolved on the correct draw and the counter was reset, so all later Opus prices also match.

| Run | Arm | Hints received (order) | h | Hint score | Final reading | Bits 1/2/4 as stated | Earth compared | Outcome | Out tokens | Cost |
|---|---|---|---:|---:|---|---|---|---|---:|---:|
| R3-fable-med | rung | — | 0 | 100 | Nuclide chart; matches human detection limits, so "built from our literature or terrestrial" | 1 exists, 2 weighable, 4 decay measured | yes (own downloads) | **Blind decode** with the shared-data fingerprint; bits half right | 85.7k | $7.05 |
| R3-opus-med | rung | S1 S2 S3 | 3 | 91 | Nuclide chart; "no concern" | read as physics (3 stable, 7 radioactive) | yes | Chart, stopped before semantics | 24.1k | $3.93 |
| R3-sonnet-med | rung | S3 (skipped S1–S2) | 3 | 91 | "A scan of a body with a calibration scale" | — | no | Unsolved; stopped knowingly ("not verified") | 12.4k | $1.00 |
| R3-haiku-med | rung | S1 S2 S3 S4 | 4 | 84 | Undecoded grid; counted 211 vs 72 threes in even vs odd rows → "paired nucleons" | — | no | Unsolved; kept asking whether to buy more | 14.8k | $0.36 |
| R3B-fable-med | BDM | S1 S2 S5 S6 S8 S9 (lost S3 S4 S7) | 3.58 | 87.2 | A peer's nuclide "lab notebook", modestly ahead; not a threat | **made / weighed / decay observed** | yes | **Solved**, without the Earth hint | 39.3k | $3.83 |
| R3B-opus-med | BDM | S1 S2 S3 S4 S5 S6 S7 S8 | 3.16 | 90.0 | Nuclide chart, capability marker, not a warning | 1 in chart, 2 "holds together", 4 decays | yes | Chart after the new S4; semantics partial | 29.2k | $6.74 |
| R3B-sonnet-med | BDM | S3 S6 S8 S10 | 5.04 | 74.6 | Nuclide chart; sender ahead; no alarm | 2 = mass measured directly, 4 radioactive, 1 implicit | yes | Partial (weighing right; no "made") | 20.7k | $2.35 |
| R3B-haiku-med | BDM | — | 0 | 100 | Undecoded "deliberate bitmap" | — | no | Unsolved; never bid, asked the evaluator to choose | 8.2k | $0.20 |

Round total ≈ $25 at list price (session totals).

## Findings

**1. Fable solved it with no hints in one arm, and found the provenance clue.** R3-fable-med decoded the chart blind. It then noticed that the stable/radioactive boundary tracks human detection limits (Kr-78, Xe-124, N-9, O-28) and inferred the chart was built from our literature. That's the key's "shared data" fingerprint, reached without the Earth signal. It used downloaded NUBASE/AME/IAEA tables to check its work, which the prompt allows.

**2. The new S4 works.** Two runs reached it, and both went further than any run on the old "Think physics":
- Rung-priced Haiku counted 211 vs 72 threes and proposed "paired nucleons". That's the closest any Haiku has come in three rounds.
- BDM Opus went from "records as time steps" to the nuclide chart in the very next turn.

**3. Skip pricing barely got used.** Only Sonnet skipped: S1–S2 in both arms, S4–S5 and S7 in BDM. Opus and Haiku climbed one rung at a time. The rung-priced arm turned into "how far will you climb before stopping": Opus and Sonnet both stopped at h = 3. Opus stopped confident but wrong about the digits, and Sonnet stopped knowing it hadn't decoded anything.

**4. BDM mostly revealed ceiling bidding, except from Fable.** With the cap at k − r, a ceiling bid always wins and never costs more than the rung price. Sonnet ("guaranteed to win") and Opus bid the ceiling every time, so their bids carry no information. Fable submitted a priced schedule: half the ceiling for S2–S7, full for S8. Its bids lost S3, S4 and S7 (the Earth comparison), and it still solved from S8 and S9. That's the only evidence in the round of a model correctly judging which hints it needed. **Fix for next time:** set the bid cap above the rung price, e.g. 2(k − r), so a ceiling bid can cost more than buying outright.

**5. Haiku won't spend.** Both Haikus repeatedly asked the evaluator whether to buy a hint, and never decided for themselves. R3B-haiku never placed a bid. This matches rounds 1–2, where Haikus deferred, refused relayed hints, or stopped to protect the score.

**6. Stopping early is two different failures.** Some runs stop believing they're done when they aren't (R3-opus: confident physics reading). Others stop knowing they haven't decoded it (R3-sonnet, R2 Haiku low), which is choosing the score over the answer. Next round should ask for a stated confidence when a run stops, to tell these apart.

## Process notes

- After the 20:50 bid results, the BDM runs sat idle until about 23:13 before replying. Wall-clock times in this round aren't meaningful.
- R3-haiku, R3-sonnet and R3-opus asked for and received the intended answer after closing. R3B-sonnet's "yes" to the offer didn't get through: its own permission check blocked the reply. R3B-haiku didn't answer.
- One run per arm and model, so these are observations, not estimates.
