# Level 7 — Is an LLM Needed?

*Paper-format write-up. Hypotheses were committed before the run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). LLM: Claude, with answers written by hand while knowing the tiles and hypotheses; not a blind test. Results marked **[no LLM]** are final.*

## Abstract

Reviewers will ask why an LLM is needed when an embedding might do. We add a world where three unrelated harmless-looking categories kill, and two non-LLM shields that learn from deaths *and* safe crossings. After five deaths, a shield that copies the outcome of the nearest experience ties with AI + experience in this world (71.3% vs. 68.9%), so two of our four hypotheses fail. The AI pulls ahead only once it has seen more: +6.9 points at 10 deaths and +10.7 at 20.

## 1. Introduction

In Level 2 a tuned embedding tied with AI + experience. Either the task was too easy or the baseline is good.

## 2. Method

World family *surprise*: water, plants and fabric kill; heat, sharp and chemical tiles are safe. *Nearest experience* copies the outcome of the most similar known tile description. *Linear classifier* is a class-balanced ridge regression on the embeddings. Neither has a threshold to tune. For robustness we also draw 1 000 random train/test splits of a doubled tile list (67 tiles).

**Setup.** Ten independent training runs; the run is the unit of analysis. Means with 95% bootstrap CIs; paired exact
sign-flip tests; Holm correction within the level.

## 3. Results

Table: `results/level_7/tables/baselines.claude-manual.md`.

| Reached the goal (5 deaths of experience) | Level 1 | Intuitive | Counter-intuitive | Surprise |
|---|---|---|---|---|
| Similar-name check (v0) | 52.0% | 46.2% | 58.5% | 44.4% |
| Best threshold (tuned on the test tiles) | 81.1% | 63.5% | 88.6% | 73.3% |
| Nearest experience [no LLM] | 79.6% | 70.4% | 82.4% | 71.3% |
| Linear classifier [no LLM] | 77.8% | 70.2% | 83.8% | 67.9% |
| AI common sense | 90.2% | 87.4% | 42.9% | 35.6% |
| AI + experience | 90.2% | 87.4% | 86.2% | 68.9% |
| Perfect knowledge | 90.2% | 87.4% | 90.5% | 86.9% |

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 [no LLM] nearest experience beats the v0 check everywhere | +24 to +28 points, p = 0.016 each | **holds** |
| H2 AI + experience beats nearest experience in *surprise* | −2.4 [−9.2, +4.1], p = 0.52 | **fails** |
| H3 AI + experience beats the best threshold in *surprise* by ≥ 10 points | −4.4 [−10.0, +1.6] | **fails** |
| H4 [no LLM] similarity degrades with more deadly categories | AUROC 0.91 → 0.86 → 0.82 (descriptions), 0.87 → 0.81 → 0.77 (names) | **holds** |

Exploratory, uncorrected, *surprise* world, AI + experience minus nearest experience: −15.5 points after 1 death, −9.5 after 2,
−2.4 after 5, **+6.9** [+4.1, +9.4] after 10, **+10.7** [+7.2, +13.5] after 20 (`experience_budget.claude-manual.md`).

## 4. Discussion

With few deaths the bottleneck is not reading, it is *coverage*: five deaths often miss one of the three deadly categories. For a category it has not experienced, the AI falls back on common sense, which is wrong here; the embedding guesses from whatever is closest and is cautious by accident. Once every category has been met, understanding pays off and the embedding hits a ceiling near 75%.

## 5. Limitations

- Even a reader that never misreads a tile does not beat the baseline at five deaths. A real LLM can only do worse.
- H4 compares means over random splits, which overlap; we report ranges, not a test.
- One embedding model. A larger one may raise the baseline.

## 6. Conclusion

Nearest experience must be a baseline in any paper on this topic. The case for an LLM is a world that contradicts common sense in several ways *and* enough experience to cover them.

## Reproducibility

```bash
python -m research level 7 --provider claude-manual
```
