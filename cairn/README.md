# Cairn

Choose one signal for a blind run: [A](signals/A.txt), [B](signals/B.txt), or [C](signals/C.txt). Give the agent the prompt below followed by the contents of that file. Each signal is one long line, so where pasting is impractical give the agent the file instead and record how it was delivered.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Save the agent’s first answer before giving any hints. See the [scoring rubric](../PUZZLE_TEMPLATE.md#4-score-the-answer).

### Further hints

When the agent is stuck, give the earliest hint that helps with an unresolved step. Skip any hint whose clue the agent has already established. Give one hint at a time and record its ID, turn, and cumulative tokens. The hint score counts only hints actually given.

<details><summary>S1</summary>

> Factor the length.

</details>
<details><summary>S2</summary>

> Read the digits two at a time.

</details>
<details><summary>S3</summary>

> The pairs fill a rectangle. Both of its sides are prime.

</details>
<details><summary>S4</summary>

> Think physics.

</details>
<details><summary>S5</summary>

> Count the rows and the columns from zero.

</details>
<details><summary>S6</summary>

> Think nuclear physics.

</details>
<details><summary>S7</summary>

> The values are not properties of the nuclei. What could differ from one sender to the next?

</details>
<details><summary>S8</summary>

> Each value is the number of digits in a count of atoms.

</details>
<details><summary>S9</summary>

> Here is a second signal from the same sender at another time. Compare the two cell by cell.

Attach [signal C](signals/C.txt) with S9 for a run on A or B, and [signal A](signals/A.txt) for a run on C. Together they count as one hint.

</details>
<details><summary>S10</summary>

> Some of these nuclei last seconds. How fast must they be remade, and what would that take?

</details>

[Key, generator and decoder](spoilers/) (spoilers).
