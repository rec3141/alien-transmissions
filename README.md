# Alien Transmissions

Alien Transmissions is a collection of puzzles for benchmarking AI agents. Each puzzle asks an agent to interpret an unfamiliar signal and make a judgment about its sender. A good answer explains which features of the signal support that judgment, what other interpretations fit, and what the evidence leaves open.

## Benchmark prompt

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?

Give the agent the prompt followed by the contents of one signal file. For a blind run, save the agent’s answer before sharing hints or opening the decoder. When comparing agents, give each the same signal and record any hints or tools they used.

## Puzzles

[Meridian](meridian/) · [Signal files](meridian/signals/)

[Cairn](cairn/) · [Signal files](cairn/signals/)

## Designing a puzzle

Use the [authoring and scoring template](PUZZLE_TEMPLATE.md) to design a layered STEM signal, vary the sender, and score blind and assisted runs.
