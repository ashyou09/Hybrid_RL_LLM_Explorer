# Level 8 — Cheaper Verification, Explained Simply

> The "AI" here is Claude, but its answers were written by hand by someone who knew the experiment. The robots, training
> and statistics are real; the AI's cleverness is assumed. Re-run with Groq before using AI numbers in the paper.

## 1. The question
Testing one rule used to cost 13–16 lives. Can we test for less?

## 2. Two simple tricks
1. **Watch everything at once.** One walk through the world says something about *all* rules, not just one.
2. **Don't touch the stove twice.** Once "spikes kill" is proven, the tester stops stepping on spikes.

## 3. What happened

| | Deaths per rule | Rules settled |
|---|---|---|
| Old way | 13–16 | 84–93% |
| Both tricks | **1–2.4** | 100% |

But in a village of 20 robots with liars, testing still costs more lives (4.1 per robot) than not talking at all (2.5).
**That prediction failed.** What you buy with those lives is success: 83% instead of 71%.
