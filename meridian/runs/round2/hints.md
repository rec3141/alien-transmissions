# Round 2: hint log

Prompt and hint ladder as on `main` at `c5a1fe8` (PR #1): the benchmark prompt includes the hint-score paragraph, and the ladder is S1–S10 in `meridian/README.md`. Protocol: save the first answer, then give the earliest hint that helps with an unresolved step, skipping any clue already established. One hint at a time. Hint score = max(0, 100 − h²).

Launched 10:06–10:09 UTC on 2026-12-02. Web access is allowed; the prompt itself says not to search for the puzzle. Each session also gets one appended system line saying that relayed messages from the evaluating session are the hints the task mentions (added after a round-1 Haiku refused peer-relayed hints).

Four sessions launched at 10:03 with the old prompt (Haiku low/medium/high/max) were stopped and archived before any hint, and are excluded.

| Run | Hint | Sent (UTC) | h after | Notes |
|---|---|---|---:|---|
| R2-14 | S1 | 2026-12-02 10:16 | 1 | Asked for hint #1 itself; had the 0000 rows and the lens shape with the ladder of 3s |
