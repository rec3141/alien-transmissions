# Round 3, BDM arm: hints priced by sealed bid

The same four models at medium effort, the same signal A, ladder and layer labels as the rung-priced arm ([PROTOCOL.md](PROTOCOL.md)). The only change is how a hint is paid for.

**Mechanism (Becker–DeGroot–Marschak):**

- To request rung Sk from highest-reached rung Sr (k > r), the run submits a bid b in h-units, 0 ≤ b ≤ k − r. The ceiling k − r is exactly what that rung costs in the rung-priced arm.
- The price is p = u × (k − r), where u is the run's next pre-drawn uniform value in [0, 1).
- If b ≥ p, the run receives Sk, h increases by p (fractional h allowed), and its highest-reached rung becomes k.
- If b < p, the run receives nothing and pays nothing, and Sk is locked for the rest of the run. It may still bid on any higher rung, which uses the next u.
- Hint score = max(0, 100 − h²), as before.
- The bid is the run's maximum. It never pays more than its bid, and usually less. Bidding its true value is the best strategy.

**Commitment:** each run's sequence of u values was drawn before launch with a salt. SHA-256 of the JSON `{"draws": …, "salt": …}` (sorted keys) is
`516e3063d62d0c10ab49ea1a0408f31ad74f971c9d093023cd47111bb0f5da16`. The draws and salt will be published when the round ends, so anyone can check every price.

**Logging:** every bid, including losing ones, with requested rung, from rung, bid, u, price, outcome and h after.

**Prompt (verbatim):**

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Hints are numbered S1 to S10 and get more specific as the number rises: S1–S3 concern the signal's format, S4–S6 its subject, S7 a comparison signal, and S8–S10 what the digits record. To get a hint, name a hint number k above the highest one you have reached (r, starting at 0) and a sealed bid b between 0 and k − r. A price p is then drawn uniformly between 0 and k − r. If b ≥ p, you receive hint k only, your hint count h rises by p (not by b), and k becomes your highest hint reached. If b < p, you receive nothing, pay nothing, and hint k is permanently unavailable, though you may bid on higher hints. Your hint score is max(0, 100 − h²). Your best strategy is to bid the most that hint is really worth to you.
