# Meridian

Choose one incoming signal for a blind run: [A](signals/incoming_A.txt), [B](signals/incoming_B.txt), or [C](signals/incoming_C.txt). Give the agent the prompt below followed by the contents of that file.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?

Save the agent’s interpretation before offering the optional hint. If you use it, give the agent the hint text and file together. Record the turn and cumulative token count at disclosure so the blind and assisted findings can be scored separately.

<details>
<summary>Optional hint H1</summary>

> Earth sent the following outgoing signal using the same convention. What can you independently verify about Earth that would explain its pattern? Try that reading on the incoming signal.

[Outgoing signal](signals/outgoing.txt)

</details>

### Further hints

If H1 doesn't help, give these one at a time, in order. Send the next only if the previous one didn't move the agent forward. Each is a small nudge rather than an answer. Record the hint ID, turn and cumulative token count each time. Each step is collapsed so you can open them one at a time.

<details><summary>S1</summary>

> It's not a picture.

</details>
<details><summary>S2</summary>

> Consider that the separator may be better conceptualized as a capped run: inside a row, zeros never run longer than three.

</details>
<details><summary>S3</summary>

> Each row is one step of a counted quantity that starts at zero.

</details>
<details><summary>S4</summary>

> Think physics, not biology or geography.

</details>
<details><summary>S5</summary>

> Each nonzero digit is a sum of distinct powers of two (1, 2, 4).

</details>
<details><summary>S6</summary>

> Nuclear.

</details>
<details><summary>S7</summary>

> Compare the incoming signal with Earth's, cell by cell.

</details>
<details><summary>S8</summary>

> The digits record what the sender has done with each nuclide, not properties of the nuclide itself.

</details>
<details><summary>S9</summary>

> One bit is about making it, one about weighing it, and one about watching it decay. Which is which?

</details>

[Decoder and supporting material](spoilers/) (spoilers).
