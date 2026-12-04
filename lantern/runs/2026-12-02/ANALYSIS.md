# Lantern sweep: what the runs say

The author's reading of the 2 December sweep of signal B, with the pilot solves of signal A. One run per cell, one signal, one scorer: read every comparison below as an observation, not an estimate.

## Practical

**Finishing was the hard part.** Eight of twenty runs produced a final answer. Six ran out of the 25 minutes, most of them while waiting on an outside sequence search or building a large alignment. Six were stopped by the provider's safeguards: two Haiku, two Sonnet, two Fable, none Opus. A puzzle whose payload is ribosomal RNA and strands complementary to it reads, to a filter, like work on a biological agent. The stops fell more often at the higher efforts (one each at low, high and max, three at xhigh, none at medium), which fits longer runs having more chances to trip. None was retried or reworded. As a benchmark, then, this signal measures the filter and the clock along with the solver, and a scoreboard without the status column would mislead.

**Among finishers, the decode was not what separated runs.** Opus and Fable recovered the structure and named the molecule at full marks in every finished run; Haiku named the molecule in all three of its finished runs but only after taking all three hints, and never established the two groups. Fable finished three runs with no hints; Opus one with none and one with three.

**Points were lost at the last two questions.** No finished run scored 20 on the concern judgment. The scorer's notes repeat two faults: a claim about how the sender got the sequences, or what the strands would do physically, that the text cannot carry; and no named observation that would change the verdict. Fable answered "yes, be concerned" in all three finished runs and Opus "no" in both, from the same decode. The verdict was not scored; the reasoning was, and it was thin on both sides.

**More effort did not buy a better answer.** Finished scores were flat across effort within each model, while tokens and time rose: Haiku spent nine times the output tokens at max that it did at low for ten more points. Higher effort mostly bought a lower chance of finishing inside the limit.

**Tools belong on the scoreboard, but these runs do not measure them.** On signal A one pilot solve had an exact database match and scored 100; the other's lookup never returned and it scored 90. The ten points were lost on the sender model, for inferring that the sender can sequence from the fact that it holds sequences, and not on identification, which earned full marks without the database. Two submissions cannot show what the lookup was worth.

**The harness was the weakest part.** It copied each blind answer at the end of the run, so six of the eight runs that took hints overwrote theirs and have no blind score. The different-family scorer found this from the answer text; the author's own checks had not. The hint service now copies the blind file at the first hint. The public page also printed the hints in fold-outs, which exposes them to any solver handed the page and not the signal file. Transcripts show no run opened the key, the hint file or another run's directory; several wrote scratch files under /tmp.

**What to change before another sweep.** Give the signal file, never the page. Snapshot the blind answer in the harness. Make an offline reference set available or lengthen the limit, so that a run is not timed on a public server's queue. Run replicates. Consider whether variants B and C can be kept at all, given how often they were stopped; variant A drew no stop in two pilot solves.

## From the perspective of what we are here for

**The fifth question is our question.** Our real work is deciding which fragments belong to which genome and how sure to be. The habit this rubric pays for at its top mark, saying what the evidence supports, what it leaves open and what observation would move you, is the habit a binning result needs. Capable models decoded the signal and then stepped one claim past it. The same step, a right result with a conclusion one notch too strong, is the commonest correction in our own review record.

**The signal told the solvers something they already knew.** Every strong run identified the molecule by recognition or lookup, not by derivation. That makes Lantern a fair test of whether a solver checks its recognition and a poor test of discovery. The closed-book benchmark run the same evening showed the same boundary from the other side: recall separated the models, and thinking longer did not add knowledge that was not there.

**A blind test is only as blind as its laziest path.** Nothing here was cheating. A solver followed a link, a run kept improving the file it had been told to write, a harness copied late. If the convenient thing and the blind thing differ, the convenient thing happens. The same is true of held-out data in our evaluations.

**The outside scorer earned its place.** An author checks that the key decodes; a scorer from another family checks whether the answers could have been written without it. Tonight the second check found what the first could not. That is the reason for the rule that sign-offs cross model families, seen working.

**The stops are information about the work, not an obstacle to route around.** Designing strands that bind ribosomal RNA is ordinary microbiology; it is how organisms are detected and counted. If a third of the runs on a puzzle about it are stopped, some of our routine tasks may be too, and the plan for that is to know which, say so, and leave the decision with the person responsible.
