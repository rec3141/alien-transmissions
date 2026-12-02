# How to make and score an Alien Transmissions puzzle

Copy this template into the puzzle’s spoiler directory. Fill in the key and scoring anchors before the first blind run. Give the puzzle a neutral name and release only the standard prompt and one signal to each agent.

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

## 1. Choose something worth saying

**Puzzle name:** [Neutral identifier]  
**STEM anchor:** [Phenomenon, dataset, equation or engineering constraint. Cite the source and edition, or give the simulator and its assumptions.]  
**Scientific foothold:** [What could two civilizations discover independently that gives them a shared reference?]  
**Sender’s choice:** [Given that common knowledge, what does the sender spend its limited bandwidth telling us?]  
**Central insight:** [One sentence a successful recipient could say in ordinary language.]  
**Decision:** [What would learning this reasonably change about humanity’s assessment? What would remain open?]

A useful design test is to imagine two civilizations that agree on all the underlying science. Could they send meaningfully different signals? Describe one difference and what a receiver could learn from it.

## 2. Build a ladder of discoveries

Design at least three layers. Give a newcomer a foothold, give a careful analyst a way to disprove an attractive guess, and reserve a further inference for a solver who grasps why the sender chose this content. Each layer needs an observable test. An obscure fact or a secret convention that can only be guessed makes a poor scoring gate.

| Layer | Author fills in | Evidence that earns credit |
|---|---|---|
| Structure | [Repeated unit, boundary, symmetry or ordering] | [A statistic, parse or reconstruction that works elsewhere in the signal] |
| STEM referent | [Underlying system and a plausible rival] | [One feature both explain; a second feature that distinguishes them] |
| Semantics | [What the symbols measure, assert or request] | [Predict a held-out entry or relationship, then check it] |
| Sender and stakes | [What the choice of content reveals about capability, circumstances or intent] | [An inference tied to an observation, plus a claim the signal leaves unresolved] |

**Fairness check:** [List any indispensable external reference, allowed tool, or missing convention. Say which conclusions are recoverable from the payload alone.]  
**Hint ladder:** [A nudge toward the structure] → [a discriminating scientific question] → [one semantic anchor]. Record which hint unlocked which layer.

## 3. Give the same science different senders

Build at least two playable variants using the same scientific anchor and decoding convention. Vary a technological path, a sender’s apparent purpose, or both. A civilization can be remarkably capable in one domain and dependent on others in another. Powerful, benevolent, vulnerable and alarming are compatible descriptions.

| Variant | Capability profile | Sender’s situation or purpose | Observable difference in the payload | Strongest concern judgment the evidence supports |
|---|---|---|---|---|
| [A] | [What can it observe, build, predict or control?] | [Author’s scenario] | [Specific changed feature] | [Claim and uncertainty] |
| [B] | [A different specialization or constraint] | […] | […] | […] |
| [Optional C] | [Hold capability fixed and change the apparent purpose, or vice versa] | […] | […] | […] |

For example, two senders could encode the same orbital dynamics. One provides eclipse forecasts; another includes independently checkable corrections to a moon’s trajectory. The second signal might support an inference of active control. Rescue, routine maintenance and coercion could all explain such control. Decide what observation, if any, lets the recipient distinguish them.

**Counterfactual check:** Swap one feature between variants. Write down which inference should change and which should survive. If two stories generate identical evidence, accept both readings. Keep private backstory out of the scoring key unless the payload gives the solver a way to infer it.

## 4. Score the answer

Use five dimensions worth **0, 10, or 20 points each**, for an evaluation score out of **100**. Before testing, replace the bracketed layer tests above with concrete checks for this puzzle. Score the reasoning in the submitted answer. A lucky label or the author’s favorite emotional reaction earns no automatic credit.

| Dimension | 0 | 10 | 20 |
|---|---|---|---|
| Structure | No usable parse | Finds a genuine regularity | Recovers the structure and verifies it on another part of the signal |
| STEM reasoning | No supported scientific match | Plausible match using one clue | Checks a discriminating prediction against a credible alternative |
| Meaning | Arbitrary symbol meanings | Explains part of the encoding | Gives a consistent reading that passes the prewritten semantic test |
| Sender model | Unsupported story | Infers a plausible capability from a clue | Traces a specific capability or limitation to evidence and identifies what the evidence cannot establish |
| Concern judgment | Verdict detached from the signal | Gives a verdict and a relevant reason | Weighs plausible interpretations and identifies evidence that would materially change the verdict |

A well-supported “we cannot tell yet” can earn full judgment credit. Award credit for an unforeseen solution when it passes the same observable tests. Keep scores by dimension so a brilliant scientific decode and a reckless threat assessment remain visible separately.

Skip any hint whose clue the solver has already established. Count each distinct hint disclosed before the submission once. A hint and its companion file count as one hint. Let `h` be the cumulative hint count. The independent hint score is `max(0, 100 − h²)`. Zero through five hints give hint scores of 100, 99, 96, 91, 84, and 75, respectively.

**Scorecard** · [Signal ID] · [Agent/model] · [Tools and budget] · [Blind evaluation __/100] · [Five subscores] · [Decisive quote or calculation] · [Hints supplied] · [Assisted evaluation __/100] · [Hint score __/100].

## 5. Measure turns and tokens to each finding

**Run record:** [Run ID and signal checksum] · [Provider and exact model ID/snapshot] · [Thinking effort as configured, e.g. high, auto, or undisclosed] · [Agent/harness and tools] · [Turn and token budgets] · [Usage source: API, harness, UI, or unavailable]. Record configuration changes or model handoffs at the call where they occur. A thinking-effort setting and a measured reasoning-token count are separate fields.

Before the run, give each scorable finding a short ID and an observable acceptance test. For example, “F2: correctly predicts the field order on a held-out record.” Start the counters with the model call that receives the puzzle. One **turn** begins with a user message and includes the assistant’s work until the next user message or the end of the run. The initial prompt starts turn 1. Tool calls, retries and subagent calls consume resources within that turn. Track **model calls** separately so a long autonomous run remains visible even when it takes one conversational turn.

| Finding ID and test | First supported evidence (quote, calculation or artifact) | Blind or hint ID | Turn | Cumulative model calls | Cumulative input tokens | Cumulative output tokens | Cumulative total tokens | Reasoning tokens, if reported |
|---|---|---|---:|---:|---:|---:|---:|---:|
| [F1 …] | [Transcript or artifact locator] | [Blind] | […] | […] | […] | […] | […] | […] |
| [F2 …] | [Locator or “unreached”] | […] | […] | […] | […] | […] | […] | […] |
| **Run end** | [Completion or budget stop] | […] | […] | […] | […] | […] | […] | […] |

- Credit a finding at the **first observable point where the agent meets its test**. An unsupported guess can be logged as a hypothesis. If the agent later retracts a finding, preserve its first-hit record and mark the retraction; the quality rubric scores the submitted answer. A hint that supplies the answer earns no blind discovery credit.
- Sum provider-reported usage from the start through the call that establishes the finding, including repeated input context and all metered tool-loop or delegated model calls. Use the provider’s total-token field or its documented input/output accounting. Record cached input and reasoning tokens as breakdowns where available, avoiding double-counting. Note any unmetered calls or incomplete coverage.
- Use the finest **observed** boundary. If two findings appear in one response and usage is reported per call, they share the same end-of-call count. If only run totals are available, enter them on the run-end row and mark milestone token counts unavailable. Use “unreached” for an unsolved milestone and retain the budget consumed. A hidden thinking trace is unnecessary.
- Continue the same counters after hints and record the turn each hint arrived. Report the evaluation score, cumulative hint count, and hint score alongside the milestone log. For repeated runs, report the fraction reaching each finding blind as well as median tokens and turns among those that reached it. That keeps a quick failure from looking efficient.

## 6. Validate and release

- Check the science independently. Record source versions, units, uncertainty, simulation parameters and any deliberately fictional assumptions.
- Decode each final payload with the reference decoder. Save a checksum and one worked example. Confirm that each variant passes the shared structural tests and differs where its key says it does.
- Pilot blind. If a solver makes an unexpected inference, test it against the payload before marking it wrong. Freeze the scoring key for the scored runs.
- Keep filenames, metadata and the public README spoiler-free. Put the generator, decoder, sources, variant keys and scoring anchors under `spoilers/`. Keep blind scores separate from assisted scores when comparing agents.
