# Level 10 — A Better Body

*Paper-format write-up. Hypotheses were committed before the run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). No table here depends on the LLM for its hypotheses; rows of the AI shields do.*

## Abstract

Even with a perfect shield, 10–13% of episodes end stuck. We predicted that practising with a shield during training would halve this. It does the opposite: stuck episodes rise in every world (up to 25.4% from 9.5%), although successful walks become a third shorter. The ranking of the shields does not change.

## 1. Introduction

The stuck rate caps every shield in Levels 1–9, so a better body would sharpen all comparisons.

## 2. Method

In 30% of training episodes tile names are hidden and tiles that already killed the learner are blocked, as a novice with a shield would experience it. Blocked tiles look different from merely unfamiliar ones. All shields use the *same* knowledge with both bodies. An exploratory third body is the standard one that sees blocked tiles as walls.

**Setup.** Ten independent training runs; the run is the unit of analysis. Means with 95% bootstrap CIs; paired exact
sign-flip tests; Holm correction within the level.

## 3. Results

Table: `results/level_10/tables/perfect_shield.md` **[no LLM]**.

| Stuck, perfect shield | Level 1 | Intuitive | Counter-intuitive | Surprise |
|---|---|---|---|---|
| Standard training | 9.8% | 12.6% | 9.5% | 13.1% |
| Shield-aware training | 12.3% | 20.6% | 25.4% | 17.5% |
| Standard, blocked tile shown as a wall | 10.0% | 14.8% | 11.2% | 16.7% |
| Steps to the goal, standard → aware | 22.0 → 15.2 | 23.4 → 15.6 | 24.4 → 15.8 | 24.9 → 15.5 |

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 the stuck rate is at least halved | it rises; counter-intuitive +15.9 points [+6.3, +27.8], p = 0.023 | **fails**, in the opposite direction |
| H2 the ranking of the shields does not change | Kendall's tau-b = 1.00 in all four worlds | **holds** |

Without a shield the shield-aware body also dies more often (Level 1: 61.3% vs. 45.8%).

## 4. Discussion

A likely explanation, not tested: the standard body has never seen an unfamiliar tile, so it acts at random in front of one, and random moves break loops. The shield-aware body has a fixed habit there; it walks faster, but when the habit is a loop it repeats it until time runs out. It also learned that unblocked tiles are safe, so it relies on the shield.

## 5. Limitations

- One mixing share (30%) and one learning rule. A memory of visited cells or a recurrent policy may solve what practice does not.
- The agent sees only three neighbouring cells, so some loops cannot be noticed.

## 6. Conclusion

The body stays the ceiling of our success numbers. Because the ranking is stable, comparisons between shields are not an artefact of one body.

## Reproducibility

```bash
python -m research level 10 --provider claude-manual
```
