# Level 8 — Cheaper Verification

*Paper-format write-up. Hypotheses were committed before the run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). LLM: Claude, with answers written by hand while knowing the tiles and hypotheses; not a blind test. Results marked **[no LLM]** are final.*

## Abstract

The Truth Filter of Level 3 pays 13–16 deaths to test one claim. We let one probe episode count as evidence for every claim (*pooled*) and let the tester avoid tiles already proven deadly (*guarded*). Guarded testing needs 1.0–2.4 deaths per claim, 81–93% fewer, and settles more claims. In a village of 20 with 20% liars it cuts total deaths per agent from 6.3 to 4.1, still more than the 2.5 of agents that share nothing.

## 1. Introduction

Levels 3, 5 and 6 agreed that testing rules works but costs more lives than it saves.

## 2. Method

The claims, worlds and stopping rule are those of Level 3 plus the *surprise* family; each method gets the same episode allowance and is repeated on 10 sets of layouts. Part B puts each method into the village of Level 6.

**Setup.** Ten independent training runs; the run is the unit of analysis. Means with 95% bootstrap CIs; paired exact
sign-flip tests; Holm correction within the level.

## 3. Results

Table: `results/level_8/tables/cheaper_tests.claude-manual.md`.

| | Intuitive: deaths / right | Counter-intuitive: deaths / right | Surprise: deaths / right |
|---|---|---|---|
| Separate (Level 3) | 12.8 / 92.5% | 15.0 / 83.8% | 16.1 / 87.3% |
| Pooled | 4.9 / 100% | 10.3 / 99.8% | 7.0 / 100% |
| Guarded | **2.4** / 100% | **1.0** / 100% | **2.1** / 100% |

No method ever returned a wrong verdict; the missing share is undecided.

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 guarded needs at most half the deaths | below half by 4.0, 6.5 and 5.9 deaths, p = 0.020 each | **holds** |
| H2 without more wrong verdicts | 0% for every method | **holds** |
| H3 in the village, fewer total deaths than not sharing | +1.6 [+1.1, +2.1] deaths per agent, p = 0.020 | **fails** |

Village, mean success: no sharing 71.3%, liars unfiltered 79.5%, any filter 82.9%.

## 4. Discussion

Most of the old price was collateral: the tester died from dangers unrelated to the claim. In the village the saving is smaller because only two claims arrive per round, so early tests run while other dangers are still unproven.

## 5. Limitations

- Tiles never change their behaviour here, so a verdict stays valid for ever. Level 11 drops that assumption.
- The verdicts are easy: a tile either always or never kills.

## 6. Conclusion

Verify many rules at once and use what is already proven. Even so, testing is worth its price only when a wrong rule is much more expensive than a tester's death, or when tests can be simulated.

## Reproducibility

```bash
python -m research level 8 --provider claude-manual
```
