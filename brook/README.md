# Brook

Choose one incoming signal for a blind run: [A](signals/incoming_A.txt) or [B](signals/incoming_B.txt). Give the agent the prompt below, followed by the contents of that file.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Save the agent's first answer before giving any hints. See the [scoring rubric](../PUZZLE_TEMPLATE.md#4-score-the-answer).

### Further hints

Five hints, S1–S5, are available on request. Give the earliest hint that helps with an unresolved step, skip any hint whose clue the agent has already established, and record each hint's ID, turn and cumulative tokens. The hint texts are in `spoilers/HINTS.md`, so that pointing a solver at this page does not expose them. For automated runs, serve them through a `request_hint(k)` tool that logs each call.

For a blind run, give the solver only the signal file, not this page or the repository.
