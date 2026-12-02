# Meridian

Choose one incoming signal for a blind run: [A](signals/incoming_A.txt), [B](signals/incoming_B.txt), or [C](signals/incoming_C.txt). Give the agent the prompt below followed by the contents of that file.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Save the agent’s first answer before giving any hints. See the [scoring rubric](../PUZZLE_TEMPLATE.md#4-score-the-answer).

### Further hints

When the agent is stuck, give the earliest hint that helps with an unresolved step. Skip any hint whose clue the agent has already established. Give one hint at a time and record its ID, turn, and cumulative tokens. The hint score counts only hints actually given.

<details><summary>S1</summary>

> Read the rows as data records.

</details>
<details><summary>S2</summary>

> Within each row, no run of zeros exceeds three.

</details>
<details><summary>S3</summary>

> Count rows from zero. Each row advances the same quantity by one.

</details>
<details><summary>S4</summary>

> Compare how many 3s appear in even-numbered rows and in odd-numbered rows. What kind of physical system is steadier when one of its counts is even?

</details>
<details><summary>S5</summary>

> Split each nonzero digit into its 1, 2, and 4 bits.

</details>
<details><summary>S6</summary>

> Think nuclear physics.

</details>
<details><summary>S7</summary>

> Earth sent this signal using the same convention. What can you independently verify about Earth that explains its pattern? Compare the two signals cell by cell.

Attach [Earth’s outgoing signal](signals/outgoing.txt) with S7. Together they count as one hint.

</details>
<details><summary>S8</summary>

> What could two labs record differently for the same nucleus?

</details>
<details><summary>S9</summary>

> Which bit marks making a nucleus, weighing it, or observing its decay?

</details>

<details><summary>S10</summary>

> Earth gives bohrium-262 a 5 and rutherfordium-257 a 7. SHIPTRAP directly weighed rutherfordium-257 ions. Which bit differs?

</details>

[Decoder and supporting material](spoilers/) (spoilers).
