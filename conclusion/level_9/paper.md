# Level 9 — Smarter Liars and Fair Baselines

*Paper-format write-up. Hypotheses were committed before the run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). LLM: Claude, with answers written by hand while knowing the tiles and hypotheses; not a blind test. Results marked **[no LLM]** are final.*

## Abstract

Two of five agents attack the shared memory in four ways. A trust score helps against liars that always lie (+2.3 points, not significant after correction) but shows no benefit against *sleepers* and against liars that lie only about dangers (about −2 points, n.s.). Within the score, past accuracy matters most (−4.3 points without it) and topic accuracy does nothing at all, by design. Rule packets are 9.4 times smaller than compressed logs, just short of the predicted 10, and a plain table of outcome counts is four times smaller than our packets.

## 1. Introduction

Levels 5 and 6 used a naive attacker, hand-set trust weights and an easy bandwidth comparison.

## 2. Method

Five agents over three regions; the two corrupted ones collude. *Flip* reverses every verdict. *Sleeper* is honest for three rounds, then retracts its rules and flips them. *Hide* only calls dangers safe, *scare* only calls safe tiles dangerous; both are otherwise honest. The ablation sets one trust weight to zero and rescales the others.

**Setup.** Ten independent training runs; the run is the unit of analysis. Means with 95% bootstrap CIs; paired exact
sign-flip tests; Holm correction within the level.

## 3. Results

Tables: `results/level_9/tables/`.

| Success, mean over rounds | Flip | Sleeper | Hide | Scare |
|---|---|---|---|---|
| Believe everything | 84.4% | 86.8% | 86.9% | 85.3% |
| Trust score | 86.7% | 84.8% | 85.0% | 86.8% |
| Truth Filter (guarded) | 87.7% | 87.7% | 87.7% | 87.7% |

Reference: 77.7% without sharing, 87.7% when nobody lies.

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 trust beats believing everything under *flip* | +2.3 [+0.5, +4.4], p = 0.31 | **not supported** after correction |
| H2 *sleeper* hurts trust more than *flip* | −1.9 [−3.0, −0.9], p = 0.070; from round 4 on: −4.3, p = 0.047 | right direction, **not significant** on the registered metric |
| H3 past accuracy is the most important term | −4.3 [−5.4, −3.3], p = 0.027; recency −2.2; depth +0.1; topic 0.0 | **holds** |
| H4 packets ≥ 10× smaller than compressed logs | 9.4× [8.5, 10.5] | **fails**, narrowly |

| Message (5 agents, 8 rounds) | Bytes |
|---|---|
| Rule packets, JSON / compressed | 2 635 / 303 |
| Step-by-step logs, JSON / compressed | 712 412 / 24 432 |
| Outcome counts per tile, JSON / compressed | 602 / 497 |
| Q-tables, JSON / compressed | 652 627 / 100 870 |

## 4. Discussion

A trust score judges the *sender*. Someone who is honest about most things earns trust and spends it on the lie that matters. A test judges the *claim*, so all four attacks fail in the same way. Topic accuracy is redundant: an agent can only check a sender on a topic it has experienced itself, and then it no longer needs the sender. It should be measured per *kind* of topic, or dropped.

## 5. Limitations

- Success differences between defences are small because five agents soon learn everything themselves.
- Zeroing a weight also shifts scores relative to the fixed trust floor of 0.5, so part of an ablation effect may come from honest packets being ignored.
- H3 did not say which attack; we use the mean of the four.
- The filter's 5.9 deaths per agent (against 1.7) are the price of its robustness.

## 6. Conclusion

Do not claim that rule packets are the smallest message; a table of outcomes is smaller. Their advantage must be shown elsewhere: they apply to tiles the sender never named.

## Reproducibility

```bash
python -m research level 9 --provider claude-manual
```
