# Vesper · sweep results (contains spoilers)

**65 of 80 assigned runs scored.** Provider safeguards ended 14 runs and one hit the 15-minute limit. See [all unscored assignments](unscored.csv). Means below use scored submissions; differing completion rates limit cross-model comparisons. Each requested combination of model, effort and signal has two assigned replicates. Each solver received one signal and the repository prompt in a fresh Claude CLI process with a separate working directory. The only available tool was the local MCP tool `request_hint(k)`. It exposed one frozen hint per valid call and asked solvers to state their assessment before requesting the first hint. Hints 1–3 could be taken in any order. No puzzle files, shell or web tools were available to the solver.

46 submissions used hints. All 65 had visible text to score before any hint. This makes blind scores from self-selected hint takers unsuitable as a stand-alone ability ranking. Final is the grade after all hints actually used. Hint score is separate.

[Scoreboard by effort and analysis](ANALYSIS.md)

| Model | Signal | Runs | Used hints | Mean blind | Mean final | Median solver tokens |
|---|---|---:|---:|---:|---:|---:|
| claude-fable-5-2 | 17 | 6 | 6 | 21.7 | 68.3 | 38,090 |
| claude-fable-5-2 | 31 | 5 | 3 | 60.0 | 70.0 | 18,375 |
| claude-haiku-5-5 | 17 | 10 | 3 | 28.0 | 37.0 | 8,334 |
| claude-haiku-5-5 | 31 | 10 | 9 | 42.0 | 64.0 | 51,923 |
| claude-opus-5-5 | 17 | 9 | 7 | 23.3 | 63.3 | 28,245 |
| claude-opus-5-5 | 31 | 5 | 3 | 58.0 | 70.0 | 15,336 |
| claude-sonnet-5-5 | 17 | 10 | 10 | 28.0 | 79.0 | 32,863 |
| claude-sonnet-5-5 | 31 | 10 | 5 | 63.0 | 79.0 | 16,792 |

The [per-run table](scores.csv) includes both sets of five subscores, the hint request sequence, model calls, token totals and wall time. Model IDs come from the solver harness. Effort is the requested CLI setting. Replicates were separate sessions on the same account. Each submission was scored by a fresh Sonnet-low call with the frozen key and anonymous answer text. The grader was from the same model family as the solvers and saw the pre-hint and final texts together. Its blind score describes what the solver wrote before hints. The grader itself could be influenced by the final answer. Differences of a single rubric step warrant inspection. The judges' calls are excluded from solver usage. This sweep has no manual-hint control, so it does not establish a speedup.

A separate Fable 5.2 session (Ombud) chose signal 17, used zero hints and earned 90/100 from the puzzle author. It inferred the missing cell and proposed a future frame. Neither value was observable, so F3 received 10/20. The pilot pointed out that equal cells make the held-out test less discriminating on signal 17. This pilot is excluded from the table.

[Solver submissions and grader rationales](submissions.jsonl) are available for rescoring. The tool-only setup restricted ordinary computation as well as file access. This is a constrained benchmark.

Audit: all 80 assigned combinations and replicates accounted for, 80 distinct session IDs, Claude CLI 2.1.335, one advertised tool in each session. All scored hint logs and rubric sums reconciled. No blocked run was retried. Run-end token counts include cached and uncached input plus output. Per-finding token costs were not measured.
