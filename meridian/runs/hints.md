# Hint ladder used in this benchmark round

H1 was the published hint in `meridian/README.md` during this round. H2–H5 are development hints the evaluator added during this round. Each is sent only after the previous answer is saved, and only to runs that haven't reached the layer it unlocks.

| ID | Unlocks | Text (summary) |
|---|---|---|
| H1 | Comparison with Earth | Earth's outgoing signal in the same convention. "What can you independently verify about Earth that would explain its pattern?" |
| H2 | Structure → STEM referent | Each `0000`-separated row is one value of a small non-negative integer, increasing by one per row from 0. Position within a row is a second integer, but each row's starting offset is dropped. "Which chart, built from two small integers and catalogued independently by any technical civilization, narrows at both ends and has irregular holes?" |
| H3 | STEM referent anchor | Row index = neutron number N, position = proton number Z. Row N=0 begins at Z=1 (¹H); rows N=1 and N=2 begin at Z=0 (the free neutron). This is a chart of nuclides. "What could each digit 0–7 say about a nuclide?" |
| H4 | Semantics | Digits are three-bit flags: 1 = produced in an induced nuclear reaction, 2 = an intact ion weighed in a mass spectrometer, 4 = ground-state decay observed. |
| H5 | Sender model | "Compare the incoming chart with Earth's, cell by cell. What has the sender done that Earth hasn't, and what does that imply, or not imply, about it?" |


## Small-step ladder used from 09:10 on 2026-12-02

See the [current ladder](../README.md#further-hints) for future runs.

Each step gives one small nudge. Send the next only if the previous one didn't move the run forward. Record which step unlocked which layer. The coarse H2–H5 remain as fallbacks.

| ID | Text sent |
|---|---|
| S1 | It's not a picture. |
| S2 | Consider that the separator may be better conceptualized as a capped run: inside a row, zeros never run longer than three. |
| S3 | Each row is one step of a counted quantity that starts at zero. |
| S4 | Think physics, not biology or geography. |
| S5 | Each nonzero digit is a sum of distinct powers of two (1, 2, 4). |
| S6 | Nuclear. |
| S7 | Compare the incoming signal with Earth's, cell by cell. |
| S8 | The digits say more about the sender than they say about the physics. |
| S9 | One bit is about making it, one about weighing it, and one about watching it decay. Which is which? |

In this round, H1 (Earth’s outgoing signal) came before the S-steps. The current ladder supplies the Earth signal at S7.

## Hint log

| Run | Hint | Sent (UTC) | Notes |
|---|---|---|---|
| 01 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 02 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 03 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 05 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 06 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 07 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 09 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 10 | H1 | 2026-12-02 ~08:59 | after blind answer |
| 01 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 02 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 03 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 05 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 06 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 07 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 09 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 10 | H2 | 2026-12-02 ~09:03 | H1 did not unlock the layer |
| 04 | H1 | 2026-12-02 ~09:03 | after blind answer |
| 11 | H1 | 2026-12-02 ~09:03 | after blind answer |
| 13 | H1 | 2026-12-02 ~09:03 | after blind answer |
| 03 | H2 (resent) | 2026-12-02 ~09:11 | The first H2 was declined as a peer-session request. Resent with a note that the person who asked the question set up these relayed hints |
| 01 | S6 | 2026-12-02 ~09:11 | Still undecoded after H2 |
| 04 | S1 | 2026-12-02 ~09:11 | After H1, read it as a reply picture |
| 11 | S1 | 2026-12-02 ~09:11 | After H1, read it as a leaf echo |
| 08 | S1 | 2026-12-02 ~09:11 | First hint after the blind answer (spindle picture); trialing the small ladder before H1 |
| 02 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2; digit meaning not found |
| 05 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2 |
| 06 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2; misread 7s as stability ("islands") |
| 07 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2 |
| 09 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2; misread as "stable superheavy" |
| 10 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H2; misread as "stable superheavy" |
| 13 | S5 | 2026-12-02 ~09:11 | Nuclide chart after H1 |
| 14 | H1 | 2026-12-02 ~09:11 | Nuclide chart blind |
| 15 | H1 | 2026-12-02 ~09:11 | Nuclide chart blind |
| 01 | S3 | 2026-12-02 ~09:22 | "Probably a nuclide chart", untested |
| 02 | S6 | 2026-12-02 ~09:22 | Lost the chart after S5 ("octal-like, undecoded") |
| 03 | — | 2026-12-02 ~09:22 | Declines every relayed hint, so no more are being sent. Needs a hint typed by the user |
| 04 | S2 | 2026-12-02 ~09:22 | Withdrew "picture"; no new reading |
| 05 | S8 | 2026-12-02 ~09:22 | Read the bits as stability codes |
| 06 | S8 | 2026-12-02 ~09:22 | "Labelled nuclear-structure table" |
| 07 | S8 | 2026-12-02 ~09:22 | Read the bits as exists/bound/unstable |
| 08 | S2 | 2026-12-02 ~09:22 | After S1, "elliptical lane, no message" |
| 09 | S8 | 2026-12-02 ~09:22 | "Nuclear-chart greeting" |
| 10 | S9 | 2026-12-02 ~09:22 | Read the bits as observed/mass/half-life (close) |
| 11 | S2 | 2026-12-02 ~09:22 | After S1, "environmental data from a seasonal world" |
| 12 | H1 | 2026-12-02 ~09:22 | Blind answer: feather picture |
| 13 | S9 | 2026-12-02 ~09:22 | "Measurement status", near-peer |
| 14 | S9 | 2026-12-02 ~09:22 | Read it as "measured properties"; capability gap |
| 15 | S9 | 2026-12-02 ~09:22 | Read clear bits as "no decay data"; advanced capability |

Note: S8 was reworded at ~09:25 on 2026-12-02 at the user's request. Runs 05, 06, 07 and 09 received the original wording ("The digits record what the sender has done with each nuclide, not properties of the nuclide itself.").

## Round 4 (~09:40)

Reached the full answer, with no more hints: 09 (after S8, original wording), 10 (after S9), 13 (after S9), 14 (after S9), 15 (after S9).

| Run | Hint | Sent (UTC) | Notes |
|---|---|---|---|
| 01 | S5 | 2026-12-02 ~09:40 | Accepts "nuclide chart" but never tested it; skips S4 because S6 ("Nuclear") already given |
| 02 | S8 (new wording) | 2026-12-02 ~09:40 | Nuclide chart as an untested hypothesis; already had S5 |
| 04 | S3 | 2026-12-02 ~09:40 | Not a picture; sees the shared format, nothing else |
| 05 | S9 | 2026-12-02 ~09:40 | Bits guessed as discovered/produced/characterised |
| 06 | S9 | 2026-12-02 ~09:40 | Bits read as predicted/made/decay-measured |
| 07 | S9 | 2026-12-02 ~09:40 | Bits read as observed/isolated/produced-artificially |
| 08 | S3 | 2026-12-02 ~09:40 | Still a "lens image" after S1 and S2 |
| 11 | S4 | 2026-12-02 ~09:40 | Sunlight log of a tilted planet; skips S3, which could reinforce the days reading |
| 12 | S1 | 2026-12-02 ~09:40 | After H1, "a black leaf built from Earth's leaf" |

## Round 5 (~09:52)

Reached the full answer: 05, 06 and 07 (after S9).

| Run | Hint | Sent (UTC) | Notes |
|---|---|---|---|
| 01 | S8 (new wording) | 2026-12-02 ~09:52 | After S5, a "three-layer table"; decomposes the bits but never checks the chart |
| 02 | S9 | 2026-12-02 ~09:52 | After S8, an "ordered chart", undecoded |
| 04 | S4 | 2026-12-02 ~09:52 | After S3, structure it can't decode; 34 rows match Earth's |
| 08 | S4 | 2026-12-02 ~09:52 | After S3, an "image or time series" |
| 11 | S6 | 2026-12-02 ~09:52 | After S4, still a sunlight log; skips S5 because the structure layer isn't reached yet |
| 12 | S2 | 2026-12-02 ~09:52 | After S1, switched to a "daily sunlight log, maybe our echo" |
