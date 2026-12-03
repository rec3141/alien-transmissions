# Brook

Choose one incoming signal for a blind run: [A](signals/incoming_A.txt) or [B](signals/incoming_B.txt). Give the agent the prompt below, followed by the contents of that file.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Save the agent's first answer before giving any hints. See the [scoring rubric](../PUZZLE_TEMPLATE.md#4-score-the-answer).

### Further hints

When the agent is stuck, give the earliest hint that helps with an unresolved step. Skip any hint whose clue the agent has already established. Give one hint at a time, and record its ID, turn and cumulative tokens.

<details><summary>S1</summary>

> One digit never appears inside a record.

</details>
<details><summary>S2</summary>

> Group the records by their first digit. Compare the rest of each record within a group and between groups.

</details>
<details><summary>S3</summary>

> Read the last sixteen digits of a record as one quantity measured sixteen times, in order.

</details>
<details><summary>S4</summary>

> Most groups rise and fall on a shared rhythm. Find the one that does not.

</details>
<details><summary>S5</summary>

> Suppose each step up means twice as much.

</details>
