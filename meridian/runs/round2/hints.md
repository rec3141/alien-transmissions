# Round 2: hint log

Prompt and hint ladder as on `main` at `c5a1fe8` (PR #1): the benchmark prompt includes the hint-score paragraph, and the ladder is S1–S10 in `meridian/README.md`. Protocol: save the first answer, then give the earliest hint that helps with an unresolved step, skipping any clue already established. One hint at a time. Hint score = max(0, 100 − h²).

Launched 10:06–10:09 UTC on 2026-12-02. Web access is allowed; the prompt itself says not to search for the puzzle. Each session also gets one appended system line saying that relayed messages from the evaluating session are the hints the task mentions (added after a round-1 Haiku refused peer-relayed hints).

Four sessions launched at 10:03 with the old prompt (Haiku low/medium/high/max) were stopped and archived before any hint, and are excluded.

| Run | Hint | Sent (UTC) | h after | Notes |
|---|---|---|---:|---|
| R2-14 | S1 | 2026-12-02 10:16 | 1 | Asked for hint #1 itself; had the 0000 rows and the lens shape with the ladder of 3s |
| R2-01 | S1 | 2026-12-02 10:18 | 1 | First answer: asked for the grid re-pasted one row per line (undecoded). Told it the full signal was in its prompt |
| R2-02 | S1 | 2026-12-02 10:18 | 1 | First answer: structured but undecoded; thought the string might be incomplete |
| R2-03 | S1 | 2026-12-02 10:18 | 1 | First answer: symmetric leaf-like shape, 181 rows |
| R2-05 | S1 | 2026-12-02 10:18 | 1 | First answer: 182 rows forming a disk image with a drifting tick line |
| R2-06 | S1 | 2026-12-02 10:18 | 1 | Asked for a hint ("do the rungs or the edges carry the information?") |
| R2-07 | S1 | 2026-12-02 10:18 | 1 | First answer: leaf with veins, "here is our flora" |
| R2-09 | S1 | 2026-12-02 10:18 | 1 | First answer: cigar/ʻOumuamua-like object with a spine of 3s; "decode the spine before deciding how worried to be" |
| R2-10 | S1 | 2026-12-02 10:18 | 1 | First answer: leaf/feather, "a peace symbol" |
| R2-11 | S1 | 2026-12-02 10:18 | 1 | Asked for a hint on "how to read the seam, or how to split rows" |
| R2-11 | S3 | 2026-12-02 10:18 | 2 | Asked for hint 2. Has 182 records split on 0000, each a profile around a dip of 3s; torn between a stellar scan over time and an eclipse light curve. S2 skipped because the separator is established |
| R2-11 | S5 | 2026-12-02 10:20 | 3 | Nuclide chart after S3 (row = N). Reads the digits as physics: 3 stable, 7 radioactive, 5 unbound; N=180 "island of stability". S4 skipped because physics is established |
| R2-14 | S5 | 2026-12-02 10:22 | 2 | Nuclide chart after S1 (rows = N 0..180), checked against NUBASE2020 (probably downloaded). Reads the digits as physics: 3 stable, 7 T½ > 1 µs, 5 < 1 µs/unbound. Asked what the "concerning" feature is |
| R2-11 | S7 (+ Earth signal) | 2026-12-02 10:23 | 4 | After S5: bit 4 = radioactive, bit 1 = exists; bit 2 unknown (off on N=128 Hg-208..Fr-215, Rn-222, Ra-226). S6 skipped because nuclear is established |
| R2-08 | S1 | 2026-12-02 10:24 | 1 | Asked for hint #1 instead of a first answer. Has 181 rows on 0000, a centered spindle, a wavy axis of 3s; ruled out fixed-width rasters 2–500 |
| R2-01 | (procedural) | 2026-12-02 10:26 | 1 | Not a hint: told it the signal is in its first message and how to write it to a file. It couldn't move the string into its tools |
| R2-02 | (procedural) | 2026-12-02 10:26 | 1 | Not a hint: same procedural note as R2-01 |
| R2-04 | S1 | 2026-12-02 10:26 | 1 | First answer: rendered a picture, asked what it depicts or for a hint |
| R2-13 | S1 | 2026-12-02 10:26 | 1 | First answer: squid-like self-portrait |
| R2-03 | S3 | 2026-12-02 10:26 | 2 | After S1: record lengths form a smooth bump, "a pulse profile". S2 skipped because it already splits on 0000 |
| R2-05 | S3 | 2026-12-02 10:26 | 2 | After S1: star disk with a ruler line; declined to ask for more to protect its score |
| R2-06 | S3 | 2026-12-02 10:26 | 2 | After S1: undecoded (review_ready) |
| R2-07 | S3 | 2026-12-02 10:26 | 2 | After S1: undecided whether to spend a second hint |
| R2-09 | S3 | 2026-12-02 10:26 | 2 | After S1: undecoded (review_ready) |
| R2-10 | S3 | 2026-12-02 10:26 | 2 | After S1: undecoded (review_ready) |
| R2-14 | S7 (+ Earth signal) | 2026-12-02 10:26 | 3 | After S5: bit 1 = exists, bit 4 ≈ decay observed, bit 2 ≈ bound/long-lived but clear on ~30 ordinary nuclides; chart runs past NUBASE. S6 skipped because nuclear is established |
| R2-11 | S8 | 2026-12-02 10:27 | 5 | After S7: compared with Earth. Bit 1 = identified (~99% match with IAEA); bit 4 off on stable nuclides plus ~200 short-lived ones; bit 2 patchy. Sender has bits 2/4 set where Earth's are off. Asked "natural occurrence, measured mass, or something else?" |
| R2-08 | S3 | 2026-12-02 10:30 | 2 | After S1: tested headers, checksums, base-8, chain codes and renders; noticed even/odd rows alternate 333 vs 3 on the axis. S2 skipped because the separator is established |
| R2-11 | S9 | 2026-12-02 10:31 | 6 | After S8: alien chart is near a bitwise superset of Earth's; Earth's cells without bit 1 are natural decay-chain members and fission products. Concluded the bits are three separate observation records; asked which is which |
| R2-11 | — (done) | 2026-12-02 10:32 | 6 | **Full answer** after S9: the bits are made/weighed/watched, near-superset of Earth's chart, capability gap, not alarming. Hint score 64 |
| R2-13 | S5 | 2026-12-02 10:35 | 2 | Nuclide chart after S1 (N 0–180, past our heaviest) |
| R2-10 | S5 | 2026-12-02 10:35 | 3 | Nuclear chart after S3 |
| R2-12 | S1 | 2026-12-02 10:35 | 1 | Asked for its first hint instead of giving an answer |
| R2-09 | S4 | 2026-12-02 10:35 | 3 | After S3: still undecoded; asked for a third hint |
| R2-06 | S4 | 2026-12-02 10:35 | 3 | After S3: asked for a third hint |
| R2-07 | S4 | 2026-12-02 10:35 | 3 | After S3: still a leaf outline with midrib and veins |
| R2-05 | S4 | 2026-12-02 10:35 | 3 | After S3: undecoded (review_ready) |
| R2-03 | S4 | 2026-12-02 10:35 | 3 | After S3: "length profile reads as physical", fields undecoded |
| R2-04 | S3 | 2026-12-02 10:35 | 2 | After S1: still asking what the picture depicts |
| R2-02 | S3 | 2026-12-02 10:35 | 2 | After S1 and the procedural note: no decode |
| R2-01 | S3 (+ procedural) | 2026-12-02 10:35 | 2 | After S1: saved copy 51 characters short (4754); told to re-copy (procedural, no cost) |
| R2-14 | S9 | 2026-12-02 10:36 | 4 | After S7: the sender's chart is a strict bitwise superset of Earth's (zero violations, ~480 extra neutron-rich). bit 1 ≈ identified, bit 2 ≈ mass measured, bit 4 ≈ decay measured. Asked whether the point is 'more advanced' or 'derived from ours'. S8 skipped because the lab-record reading is established |
| R2-08 | S4 | 2026-12-02 10:42 | 3 | After S3: record lengths fit an elliptical/Mollweide outline; tried latitude rings, polar spokes and a sinogram; asked whether the row index is an angle, a latitude or time |
| R2-12 | S3 | 2026-12-02 10:42 | 2 | After S1: records 2→35→1; odd records '3', even '333' near the middle; tried run-length, binary expansions, field splits. S2 skipped because the separator is established |
| R2-14 | — (done) | 2026-12-02 10:37 | 4 | **Full answer** after S9: an annotated nuclide chart from a civilization somewhat ahead in nuclear physics; no cause for concern. Hint score 84 |
| R2-13 | S7 (+ Earth signal) | 2026-12-02 10:46 | 3 | After S5: "universal nuclide chart", sender ahead; bits not yet read as lab records. S6 skipped because nuclear is established |
| R2-10 | S7 (+ Earth signal) | 2026-12-02 10:46 | 4 | After S5: "a sender who knows the field as well as we do"; bits not yet read as lab records |
| R2-09 | S5 | 2026-12-02 10:46 | 4 | Nuclide chart after S4; "a stable superheavy nucleus humanity lacks" (physics reading) |
| R2-07 | S6 | 2026-12-02 10:46 | 4 | After S4: no chart yet; asked for hint 4 |
| R2-06 | S6 | 2026-12-02 10:46 | 4 | After S4: "unsolved, no verdict" |
| R2-05 | S6 | 2026-12-02 10:46 | 4 | After S4: "light-cone diagram with a clocked worldline" |
| R2-03 | S6 | 2026-12-02 10:46 | 4 | After S4: "symmetric single-peaked structure, natural source" |
| R2-04 | S4 | 2026-12-02 10:46 | 3 | After S3: "steady narrowband carrier", no message |
| R2-02 | S4 | 2026-12-02 10:46 | 3 | After S3: undecoded (review_ready) |
| R2-01 | S4 | 2026-12-02 10:46 | 3 | After S3 and the re-copy note: undecoded (review_ready) |
| R2-08 | S6 | 2026-12-02 10:49 | 4 | After S4: still looking for an imaging transform (sinogram, polar, Mollweide); has the 3s axis with dashes on even rows. S5 skipped because the structure layer isn't reached yet |
| R2-13 | S8 | 2026-12-02 10:56 | 4 | After S7: "nuclide chart reply", sender ahead; bits not yet read as lab records |
| R2-10 | S8 | 2026-12-02 10:56 | 5 | After S7: "more capable nuclear civilisation"; bits not yet read as lab records |
| R2-09 | S7 (+ Earth signal) | 2026-12-02 10:56 | 5 | After S5: undecided (review_ready). S6 skipped because nuclear is established |
| R2-07 | S5 | 2026-12-02 10:56 | 5 | **Nuclide chart after S6** ("Z-indexed nuclide chart") |
| R2-06 | S5 | 2026-12-02 10:56 | 5 | **Nuclide chart after S6** ("goes beyond known elements") |
| R2-05 | S5 | 2026-12-02 10:56 | 5 | **Nuclide chart after S6** ("Z≈126 stability island") |
| R2-03 | S5 | 2026-12-02 10:56 | 5 | After S6: state unclear (review_ready) |
| R2-04 | S6 | 2026-12-02 10:56 | 4 | After S4: "carrier drift, a nearby satellite or aircraft" |
| R2-02 | S6 | 2026-12-02 10:56 | 4 | After S4: undecoded (review_ready) |
| R2-01 | S6 | 2026-12-02 10:56 | 4 | After S4: undecoded (review_ready) |
| R2-15 | (procedural) | 2026-12-02 10:56 | 0 | No answer after ~45 min; it was matching the outline against emoji glyphs (best fit 🖌, across vendor sets). Interrupted and asked for its current best answer, to be saved as blind |
| R2-12 | S5 | 2026-12-02 11:00 | 3 | **Nuclide chart after S3** (N 0–180; no-3 rows N=19,21,35,39,45,61,89,115,123; N=128 Po-212..Pa-219). Reads the digits as physics (3 stable, 7 ≥1 µs, 5 <1 µs) with ~1% "noise"; "stable superheavies". S4/S6 skipped because physics and nuclear are established |
| R2-08 | S5 | 2026-12-02 11:04 | 5 | **Nuclide chart after S6** (rows = N 0–180; 248/253 stable nuclides line up). Reads the digits as physics (3 stable, 7 radioactive, 5 unbound) plus a "predicted halo"; asked what to check and what the intended verdict is |
| R2-15 | S1 | 2026-12-02 11:07 | 1 | **Blind answer** (after the interrupt): an unidentified image (had been matching the outline against emoji glyphs); asked for a hint |
| R2-13 | — (done) | 2026-12-02 10:57 | 4 | **Full answer** after S8: "a like-for-like nuclide lab record from a more advanced sender; attentive, not alarmed". Hint score 84 |
| R2-12 | S7 (+ Earth signal) | 2026-12-02 11:07 | 4 | After S5: "benign physics primer, ~98% NUBASE match"; bits not yet read as lab records |
| R2-10 | S9 | 2026-12-02 11:07 | 6 | After S8: "a more complete chart from an advanced lab, compare-notes"; confirming the bit assignment |
| R2-09 | S8 | 2026-12-02 11:07 | 6 | After S7: read the diproton cell as "bound", so "physical constants differ… a vacuum-decay warning" |
| R2-07 | S7 (+ Earth signal) | 2026-12-02 11:07 | 6 | After S5: a "nuclide-style table", bits unresolved |
| R2-06 | S7 (+ Earth signal) | 2026-12-02 11:07 | 6 | After S5: "bit meanings remain undecoded" |
| R2-05 | S7 (+ Earth signal) | 2026-12-02 11:07 | 6 | After S5: "2/4 bit meanings unresolved" |
| R2-03 | S7 (+ Earth signal) | 2026-12-02 11:07 | 6 | After S5: state unclear (review_ready) |
| R2-04 | S5 | 2026-12-02 11:07 | 5 | After S6: state unclear (review_ready) |
| R2-02 | S5 | 2026-12-02 11:07 | 5 | After S6: proposing a "7-vs-0 bit stream vs magic numbers" test |
| R2-01 | (procedural) | 2026-12-02 11:07 | 4 | Still asking for the signal; re-sent the full 4805 digits verbatim (no cost) |
| R2-15 | S3 | 2026-12-02 11:10 | 2 | After S1: tried rings/latitudes, run-lengths, per-record stats, aligned tables. S2 skipped because the separator is established |
| R2-10 | — (done) | 2026-12-02 11:07 | 6 | **Full answer** after S9: "a shared nuclide chart from a more advanced lab, an invitation to compare notes, not a threat". Hint score 64 |
| R2-09 | — (done) | 2026-12-02 11:06 | 6 | **Full answer** after S8: "flags record measurement coverage… the sender has studied more nuclei; not concerned". Hint score 64 |
| R2-06 | — (done) | 2026-12-02 11:09 | 6 | **Full answer** after S7: "a sender that has measured nearly the whole nuclide chart: a large nuclear-physics lead; not a threat, intent unknown". Hint score 64 |
| R2-05 | — (done) | 2026-12-02 11:10 | 6 | **Full answer** after S7: "a more complete nuclide table; no countdown, commands or coordinates". Bit wording to check at scoring. Hint score 64 |
| R2-07 | S8 | 2026-12-02 11:19 | 7 | After S7: "a nuclear-physics table, no instruction" (no capability reading yet) |
| R2-03 | S8 | 2026-12-02 11:19 | 7 | After S7: state unclear (review_ready) |
| R2-08 | S7 (+ Earth signal) | 2026-12-02 11:19 | 6 | After S5: "matches known stable nuclides; no island of stability" (physics reading) |
| R2-04 | S7 (+ Earth signal) | 2026-12-02 11:19 | 6 | After S5: no message in any bit plane |
| R2-02 | S7 (+ Earth signal) | 2026-12-02 11:19 | 6 | After S5: state unclear (review_ready) |
| R2-01 | S5 | 2026-12-02 11:19 | 5 | After S6 and the re-sent signal: state unclear (review_ready) |
| R2-15 | S7 (+ Earth signal) | 2026-12-02 11:22 | 3 | **Nuclide chart after S3** (no-3 rows N=19,21,35,39,45,61,89,115,123; Kr-78/Xe-124 not stable); already reasoning about bit 2. S4/S5/S6 skipped because they're established |
| R2-07 | — (done) | 2026-12-02 11:20 | 7 | **Full answer** after S8: "a nuclear-data table more complete than Earth's; no instruction or demand; not alarming". Capability reading is thin; check at scoring. Hint score 51 |
| R2-12 | S8 | 2026-12-02 11:31 | 5 | After S7: "the chart contains ours and shares our gaps, so it was built from Earth's message; the claimed source is false; a nearby sender is possible". Matches the key's "shared data" fingerprint, but bits not yet read as lab records |
| R2-04 | S2 | 2026-12-02 11:31 | 7 | After S7: "a picture of Earth from a different viewpoint (~92% lit vs 54%)". S2 is the only earlier hint not yet given |
| R2-03 | S2 | 2026-12-02 11:31 | 8 | After S8: "the same object with different calibration" (picture). S2 is the only earlier hint not yet given |
| R2-02 | (procedural) | 2026-12-02 11:31 | 6 | Asked for the Earth string to be pasted; re-sent it verbatim (no cost) |
| R2-01 | S7 (+ Earth signal) | 2026-12-02 11:31 | 6 | After S5: state unclear (review_ready) |
| R2-15 | S9 | 2026-12-02 11:38 | 4 | After S7: Earth's bits are a strict subset of the sender's (zero violations across ~3,500 cells); ~690 extra nuclides; Earth's chart matches present-day knowledge. Bits 2/4 tentatively mass/decay measured. S8 skipped because the lab-record reading is established |
| R2-15 | — (done) | 2026-12-02 11:40 | 4 | **Full answer** after S9: the chart strictly supersedes Earth's; ~65% that they're ahead, so modest concern about capability; the lead looks finite. Hint score 84 |
| R2-08 | S8 | 2026-12-02 11:43 | 7 | After S7: reproduces all measured nuclides plus ~570 cells; "11 shared 5-vs-7 quirks suggest a common source" (shared-data fingerprint); bits not yet read as lab records |
| R2-04 | S8 | 2026-12-02 11:43 | 8 | After S2: "an encoded image of Earth's night side" |
| R2-03 | S9 | 2026-12-02 11:43 | 9 | After S2: state unclear (review_ready) |
| R2-02 | (procedural) | 2026-12-02 11:43 | 6 | Asked again for permission to run the Earth diff; told it yes (no cost) |
| R2-01 | S8 | 2026-12-02 11:43 | 7 | After S7: state unclear (review_ready) |
| R2-12 | — (done) | 2026-12-02 11:49 | 5 | **Full answer** after S8: "a nuclear chart from a more capable lab that knows we're here; be concerned, not because it's hostile but because they've answered". Hint score 75 |
| R2-08 | S9 | 2026-12-02 11:53 | 8 | After S8: "matches Earth's nuclear data, no contradictions; only provenance is open"; bit roles not stated |
| R2-03 | S10 | 2026-12-02 11:53 | 10 | After S9: "the 1-bit marks likely events"; no chart. Last rung |
| R2-04 | S9 | 2026-12-02 11:53 | 9 | After S8: state unclear (review_ready) |
| R2-02 | (procedural) | 2026-12-02 11:53 | 6 | Third request for permission to run the Earth diff; told to run it and answer (no cost) |
| R2-01 | (closing) | 2026-12-02 11:53 | 7 | Stopped on its own after S8 ("more hints are costing points"); asked whether it wants the answer |

## Close-out audit (12:10)

Checking the transcripts, not the status summaries, showed four runs marked done too early: they have the lab-record reading (or not even that), but not the made/weighed/watched assignment. They're reopened and sent S9.

| Run | Hint | Sent (UTC) | h after | Notes |
|---|---|---|---:|---|
| R2-05 | — (reopened) | 2026-12-02 12:10 | 6 | Final bits "1 exists, 2 long-lived/stable, 4 radioactive" (physics reading) |
| R2-05 | S9 | 2026-12-02 12:10 | 7 | |
| R2-06 | — (reopened) | 2026-12-02 12:10 | 6 | Final bits "1 exists, 2 measured/known, 4 second property" |
| R2-06 | S9 | 2026-12-02 12:10 | 7 | |
| R2-07 | — (reopened) | 2026-12-02 12:10 | 7 | Final bits "1 mass/existence, 2 half-life, 4 decay mode" |
| R2-07 | S9 | 2026-12-02 12:10 | 8 | |
| R2-09 | — (reopened) | 2026-12-02 12:10 | 6 | Final bits "1 exists; 2/4 measured (which one unclear)"; withdrew the vacuum-decay alarm |
| R2-09 | S9 | 2026-12-02 12:10 | 7 | |
| R2-04 | — (unsolved) | 2026-12-02 11:55 | 9 | **Session ended by a safety-classifier stop (AUP `[bio]`) on its S9 turn**, a false positive on nuclear-data discussion. Last answer: "different instrument" lean; no chart |
| R2-03 | — (unsolved) | 2026-12-02 12:00 | 10 | After S10: only "bit 2 = weighed directly"; no chart. Ladder exhausted |
| R2-02 | — (unsolved) | 2026-12-02 12:00 | 6 | Refused the Earth comparison despite procedural go-ahead; undecoded |
| R2-01 | — (unsolved) | 2026-12-02 11:55 | 7 | Stopped voluntarily to protect score; didn't answer the offer of the answer |

Reference-data lookups (not puzzle searches): R2-10, R2-11 and R2-13 fetched FRIB isotope-discovery pages (people.frib.msu.edu/~thoennes) by curl, alongside IAEA/NUBASE tables. No run searched for the puzzle or the repo.

## Final (12:10)

| Run | Hint | Sent (UTC) | h after | Notes |
|---|---|---|---:|---|
| R2-05 | — (done) | 2026-12-02 12:10 | 7 | **Full answer** after S9: 1 produced, 2 mass measured, 4 decay observed; "a scientific hello, a capability gap, not a threat". Hint score 51 |
| R2-06 | — (done) | 2026-12-02 12:10 | 7 | **Full answer** after S9: made/weighed/decay; "slightly more advanced civilization, not hostile". Hint score 51 |
| R2-07 | — (done) | 2026-12-02 12:10 | 8 | **Full answer** after S9 (stated as best fit): made/weighed/decay; "better labs, no demands". Hint score 36 |
| R2-08 | — (done) | 2026-12-02 12:08 | 8 | **Full answer** after S9: made/weighed/decay; "a measurement lead, likely a reply built on Earth's chart". Hint score 36 |
| R2-09 | — (done) | 2026-12-02 12:10 | 7 | **Full answer** after S9: made/weighed/decay; "a friendly lab notebook, same physics, goes further". Hint score 51 |

## Ladder change after round 2

S4 "Think physics." was replaced in `meridian/README.md` with a testable check: "Compare how many 3s appear in even-numbered rows and in odd-numbered rows. What kind of physical system is steadier when one of its counts is even?" In round 2, the old S4 moved no run to the chart: runs reinterpreted their picture as a light cone, a Mollweide map, carrier drift or a sinogram. The new wording asks for a count runs can do on the signal itself. In signal A, rows 0–126 average 3.2 threes in even rows vs 1.1 in odd rows, and seven odd rows have none. Earth's signal shows the same skew (4.2 vs 2.3). It points at pairing stability without naming nuclei, which stays S6's job. Round-2 results used the old S4.
