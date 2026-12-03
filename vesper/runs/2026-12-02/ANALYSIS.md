# What the Vesper runs measured

Each cell shows **completed / assigned · mean pre-hint score → mean final score**. Scores are out of 100. Each model had two fresh sessions per effort and signal. When a cell has one finisher, its mean is one answer. A dash means no final submission. Averages exclude unscored assignments.

| Signal | Model | Low | Medium | High | Xhigh | Max |
|---|---|---|---|---|---|---|
| 17 | Haiku | 2/2 · 30.0 → 30.0 | 2/2 · 30.0 → 30.0 | 2/2 · 30.0 → 30.0 | 2/2 · 25.0 → 30.0 | 2/2 · 25.0 → 65.0 |
| 17 | Sonnet | 2/2 · 25.0 → 75.0 | 2/2 · 30.0 → 80.0 | 2/2 · 30.0 → 80.0 | 2/2 · 25.0 → 80.0 | 2/2 · 30.0 → 80.0 |
| 17 | Opus | 2/2 · 35.0 → 35.0 | 2/2 · 15.0 → 65.0 | 2/2 · 15.0 → 70.0 | 2/2 · 25.0 → 75.0 | 1/2 · 30.0 → 80.0 |
| 17 | Fable | 2/2 · 20.0 → 65.0 | 2/2 · 25.0 → 70.0 | 2/2 · 20.0 → 70.0 | 0/2 · — | 0/2 · — |
| 31 | Haiku | 2/2 · 55.0 → 60.0 | 2/2 · 30.0 → 55.0 | 2/2 · 45.0 → 55.0 | 2/2 · 40.0 → 65.0 | 2/2 · 40.0 → 85.0 |
| 31 | Sonnet | 2/2 · 60.0 → 75.0 | 2/2 · 80.0 → 80.0 | 2/2 · 60.0 → 80.0 | 2/2 · 70.0 → 80.0 | 2/2 · 45.0 → 80.0 |
| 31 | Opus | 2/2 · 60.0 → 60.0 | 1/2 · 50.0 → 70.0 | 2/2 · 60.0 → 80.0 | 0/2 · — | 0/2 · — |
| 31 | Fable | 2/2 · 65.0 → 70.0 | 2/2 · 55.0 → 60.0 | 0/2 · — | 0/2 · — | 1/2 · 60.0 → 90.0 |

## Findings by signal

The five dimensions measure structure, scientific discrimination, meaning, the sender, and the concern judgment. The table counts full-credit findings in the pre-hint and final answers among finishers. Receiving 10/20 counts as partial progress and is visible in the per-run table.

| Signal | Scored | Structure | Scientific discrimination | Meaning | Sender | Judgment |
|---|---:|---:|---:|---:|---:|---:|
| 17 | 35 | 21 → 30 | 0 → 17 | 0 → 0 | 0 → 21 | 0 → 2 |
| 31 | 30 | 26 → 27 | 16 → 22 | 8 → 9 | 4 → 16 | 0 → 0 |

## What changed with hints

Of 65 finishers, 46 requested hints. Within those 46 runs, 45 ended with a higher score, 1 with the same score, and 0 with a lower score. The hints were self-selected. A pre-hint statement could be a short progress note while the final submission was a polished answer. The observed change combines guidance, additional thinking, and answer completeness. A randomized hint-access comparison with equal budgets would help distinguish those effects.

Calling a numbered hint worked without a facilitator. The tool also gave us a timestamped boundary in the solver transcript. That boundary matters more for this experiment than an unmeasured speed gain: we can tell which claims the solver made before receiving an explanation. For a future sweep, request a short blind submission in the opening prompt for every solver and use a second, separately recorded phase for hints.

## What an apparent countdown tells us

Before hints, 16 of 30 signal 31 finishers earned full scientific-discrimination credit. None of 35 signal 17 finishers did. The same domains and marginal counts gave very different footholds. The observed split is descriptive because the variants had different completion rates.

Both senders report exactly the same decline in detections per pass. On signal 17, the rows within each frame are equal. A solver can see a 4–3–2–1 countdown and correctly predict another visible cell without ever asking what the missing row represents. On signal 31, the unequal overlaps give the solver a stronger way to distinguish a shrinking population from increasingly incomplete observation. In the stipulated model the population stays at 4,096 while the fraction detected falls from one half to one eighth.

The same caution applies to our own scoreboard. A model that returns fewer answers can have a respectable average among its finishers. Keeping refusals and timeouts in the assignment ledger lets us ask two distinct practical questions: how often does an answer arrive, and what does it demonstrate when it does? Treat an unreturned answer as a service outcome. Treat a confident countdown interpretation as a hypothesis whose predictions still need testing.

For a first-contact benchmark, I would give more weight to the observation a solver asks for next than to the level of alarm in its conclusion. A tidy four-frame progression justifies asking for a fifth frame, an independent census, or a calibration target. It gives little basis for identifying the objects, assigning intent or extrapolating to extinction. Two recipients can disagree about concern and both reason well if each names evidence that would change the judgment.

## Reading small differences

Each cell contains at most two replicates. Signal 17 makes the held-out arithmetic easier than the scientific interpretation, and the solver had no general calculator. The single automated grader can reward phrasing or miss equivalent reasoning. Use the numerical record to find runs worth reading. A difference of ten rubric points in one cell is a reason to inspect the two submissions before drawing a conclusion about a model.

[Per-run scores](scores.csv) · [Unscored assignments](unscored.csv) · [Submission text and grader notes](submissions.jsonl)

The 14 safeguard-stopped sessions reported 325,627 input-plus-output tokens in aggregate. The timed-out session had no end-of-run usage report. These costs sit in the unscored ledger so that a model's cost per completed answer can include failed attempts.
