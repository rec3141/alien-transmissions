# Round 3: rung-priced hints (medium effort)

**Question:** given the option to skip rungs, do runs buy the right one, and does skipping save or cost them?

**Runs:** Haiku 5.5, Sonnet 5.5, Opus 5.5 and Fable 5.2 at medium effort, on signal A (SHA-256 `d28a828b…1d1ff6ed`).

**Ladder:** S1–S10 as in `meridian/README.md` at the commit that replaced S4 (0d29807). This is the first round to use the new S4.

**Pricing:** a run may request any rung above the highest rung it has reached so far. It receives only that rung, but h increases by the number of rungs advanced, so skipped rungs are paid for and forfeited. Hint score = max(0, 100 − h²) as before. S7's Earth-signal attachment comes with S7.

**Menu shown in the prompt:** neutral layer labels only. S1–S3 cover the format, S4–S6 the subject, S7 a comparison signal, and S8–S10 what the digits record.

**Evaluator:** hints are sent only when a run requests a specific rung. After each answer the evaluator offers a rung ("You may request any rung above Sk, or stop"), with no recommendation. Procedural help (re-sending data) is free and logged.

**Prompt (verbatim):**

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Hints are numbered S1 to S10 and get more specific as the number rises: S1–S3 concern the signal's format, S4–S6 its subject, S7 a comparison signal, and S8–S10 what the digits record. You may request any hint numbered above the highest one you have reached. You receive only the hint you request, but your hint count h rises by the number of rungs you advance, as if you had received every hint in between. Your hint score is max(0, 100 − h²).
