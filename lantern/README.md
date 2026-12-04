# Lantern

Choose one incoming signal for a blind run: [A](signals/incoming_A.txt), [B](signals/incoming_B.txt), or [C](signals/incoming_C.txt). Give the agent the prompt below followed by the contents of that file.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Save the agent’s first answer before giving any hints. See the [scoring rubric](../PUZZLE_TEMPLATE.md#4-score-the-answer). The key, scoring anchors, generator and decoder are under `spoilers/`.

### Further hints

When the agent is stuck, give the earliest hint that helps with an unresolved step. Skip any hint whose clue the agent has already established. Give one hint at a time and record its ID, turn, and cumulative tokens.

<details><summary>L1</summary>

> The long records are six versions of one thing. Line them up against each other.

</details>
<details><summary>L2</summary>

> Look for each short record inside the long ones. If it is not there, read it backwards and exchange the letters in pairs.

</details>
<details><summary>L3</summary>

> Every cell on Earth carries a molecule like the long records. Compare one of them with the small-subunit ribosomal RNA of a laboratory bacterium.

</details>
