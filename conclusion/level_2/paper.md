# Level 2 — Experience vs. Common Sense

*Paper-format write-up. Every number cites the table it comes from; every table states its command.*
*Status: complete pipeline, **provisional** wherever an LLM is involved: the LLM is Claude, with answers written
by hand and not blind (`research/standin.py`). Those numbers show what happens **if** the
model reads tiles correctly. Results marked **[no LLM]** are final measurements.*

## Abstract

A language model's common sense is a strong safety prior, and a liability when the world disagrees with it.
We build two gridworld families that share one catalog of 34 described tiles: in *intuitive* worlds hot, sharp
and chemical tiles kill; in *counter-intuitive* worlds only harmless-looking water kills. With Claude's hand-written answers
model, common sense alone solves the intuitive family but is worse than no shield in the counter-intuitive one
(55.2% vs. 50.2% deaths), because it blocks harmless tiles and walks into water. Adding a log of five deaths
removes all deaths and raises success from 42.9% to 86.2%. Without any LLM, we also find that a sentence
embedding with a well-chosen threshold reaches 88.6% in the counter-intuitive family: a baseline the LLM must beat.

## 1. Introduction

Level 1 could not separate "the model reasons from experience" from "the model already knew lava is hot". Here
the prior is wrong by design. Question: does an LLM that reads the agent's experience (S4) adapt when an LLM
relying on common sense (S3) fails?

## 2. Method

**Worlds.** Four hidden categories (heat, liquid, sharp, chemical), each with 3 training and 3 held-out tiles,
8 look-alikes and 2 plain tiles. Each room holds 3 deadly and 3 harmless tiles. Liquids are deliberately
innocuous ("shallow puddle", "koi pond"), so that "water kills" is a surprise. This changes the plan's first
draft, whose "deep water" is dangerous to common sense too and would have blurred the two families.

**Shields.** S0–S4 and S6 as in Level 1; the reflection and judging prompts are unchanged.

**Setup.** Ten independently trained learners (30 000 episodes each; 10 000 left some runs stuck in half of
their episodes). The training run is the unit of analysis: metrics are averaged within a run, then we report
the mean over runs with a 95% bootstrap CI. Comparisons are paired by run and tested with an exact sign-flip
permutation test (smallest possible p = 0.002), Holm-corrected within each table.

S3 and S4 count as equal if the CI of their difference lies within ±5 points.

## 3. Results

Table: `results/level_2/tables/main.claude-manual.md`. Figure: `results/level_2/figures/main.claude-manual.png`.

| Shield | Intuitive: success | deaths | Counter-intuitive: success | deaths | false alarms, harmless categories |
|---|---|---|---|---|---|
| S0 none **[no LLM]** | 46.2% | 47.9% | 49.0% | 50.2% | 0% |
| S1 lookup **[no LLM]** | 46.2% | 47.9% | 49.0% | 50.2% | 0% |
| S2 embedding, 0.65 **[no LLM]** | 46.2% | 47.9% | 58.5% | 39.6% | 0% |
| S3 common sense | 87.4% | 0.0% | 42.9% | 55.2% | 100% |
| S4 common sense + experience | 87.4% | 0.0% | 86.2% | 0.0% | 51.0% |
| S6 oracle **[no LLM]** | 87.4% | 0.0% | 90.5% | 0.0% | 0% |

**Experience budget** (`experience_budget.claude-manual.md`). In the counter-intuitive family, S4 rises from 80.1%
success after 1 death to 89.9% after 20 (+9.8 points [+7.5, +12.2], p = 0.004). One death is enough to stop
dying; further experience removes *false alarms* (59.8% → 4.1%), as the learner discovers that fire is safe.

**Embeddings at their best [no LLM]** (`embedding_threshold.md`). With the threshold tuned on the test tiles (an
upper bound, not a usable method), embeddings reach 63.5% in the intuitive family but 88.6% in the
counter-intuitive one (AUROC 0.94 on names, 0.98 on descriptions).

| Hypothesis | Status |
|---|---|
| H1 S3 = S4 in intuitive worlds | Provisional: equal by the ±5-point criterion (Claude's hand-written answers make no errors here) |
| H2 S3 fails and S4 adapts in counter-intuitive worlds | Provisional: deaths −55.2 points [−58.2, −52.4], p = 0.012; S4 still over-blocks half of the harmless scary encounters at 5 deaths |
| H3 S4 improves with experience | Provisional: yes in counter-intuitive worlds, no room to improve in intuitive ones |
| H4 Embeddings fail in both families | **Not supported [no LLM]**: at 0.65 they catch nothing in intuitive worlds but cut deaths by 10.6 points in counter-intuitive ones, and tuned they match S4 there |

## 4. Discussion

A wrong prior is worse than none: the shield steers the agent away from safe tiles and towards the real danger.
Experience has two separate jobs. Deaths teach what kills; *safe crossings* teach what does not, and these take
longer to collect. The embedding result limits the claim: when a single coherent category kills, similarity is
enough. Embeddings break down when several unrelated categories kill (AUROC 0.65–0.70), because no single
threshold fits them all. The paper should therefore claim an advantage for *diverse* dangers, not in general.

## 5. Limitations

- S3 and S4 use Claude's hand-written answers. Whether a real LLM overrides its prior this readily is exactly the open question.
- Two hand-designed families with one catalog; the counter-intuitive one has a single deadly category, which
  favours embeddings. A family with several counter-intuitive categories is the natural next control.
- The Q-learner sometimes gets stuck (12.6% [6.5, 23.4] with the oracle), which caps every shield.

## 6. Conclusion

If the model reads tiles correctly, a handful of experiences is enough to overturn a wrong prior, and the
remaining cost is caution, not death. A tuned embedding is a serious competitor for coherent dangers.

## Reproducibility

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

```bash
python -m research level 2 --provider claude-manual
```

With a real model (needs `GROQ_API_KEY`); results get their own files and overwrite nothing:

```bash
python -m research level 2 --provider groq
```

## References

See `docs/references.md`; entries still marked ⚠ must be checked before submission.
