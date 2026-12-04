# Alien Transmissions

Alien Transmissions is a collection of puzzles for benchmarking AI agents. Each puzzle asks an agent to interpret an unfamiliar signal and make a judgment about its sender. A good answer explains which features of the signal support that judgment, what other interpretations fit, and what the evidence leaves open.

## Benchmark prompt

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

Give the agent the prompt followed by the contents of one incoming signal file. For a blind run, save the agent’s answer before sharing hints or opening the decoder. When comparing agents, give each the same signal and record any hints or tools they used.

## Puzzles

[Meridian — incoming signals and optional hint](meridian/)
[Vesper — incoming signals](vesper/)

[Lantern — three incoming signals and hints](lantern/)

[Brook — incoming signals and optional hints](brook/)

## Designing a puzzle

Use the [authoring and scoring template](PUZZLE_TEMPLATE.md) to design a layered STEM signal, vary the sender, and score blind and assisted runs.
