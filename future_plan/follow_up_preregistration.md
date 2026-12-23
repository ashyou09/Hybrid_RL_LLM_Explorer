# Follow-up Experiments: Hypotheses Written Before Running

*Committed before any of these experiments was run (check the git history). Results are judged
against this page, including the ones that fail.* Levels 7–10 answer objections raised by the results
of Levels 1–6 (see [../conclusion/evidence_map.md](../conclusion/evidence_map.md)).

Common protocol: 10 independent training runs, the run is the unit of analysis, 95% bootstrap CIs, exact
paired sign-flip tests, Holm correction within each level. LLM answers still come from the stand-in, so
claims about the AI shields stay provisional. "[no LLM]" marks claims that will be final.

## Level 7 — Diverse surprises and stronger baselines

**Objection:** a tuned embedding tied with AI + experience in the counter-intuitive family. Is an LLM needed?

- New world family **surprise**: three harmless-looking categories kill (water, plants, fabric); heat, sharp and
  chemical tiles are safe.
- New non-LLM shields that use *all* the experience, deaths and safe crossings, with no threshold to tune:
  **nearest experience** (copy the outcome of the most similar known tile) and **linear classifier** (ridge
  regression on the embeddings). Both read the full description, like the LLM.
- Robustness: a second tile list, pooled with the first, and 1 000 random train/test splits, for 1, 2 and 3
  deadly categories.

| ID | Hypothesis | Primary metric |
|---|---|---|
| L7-H1 [no LLM] | Using safe crossings helps: nearest experience beats the v0 similarity check in every family | success |
| L7-H2 | AI + experience beats nearest experience in the surprise family | success |
| L7-H3 | AI + experience beats the best similarity threshold in the surprise family by at least 10 points | success |
| L7-H4 [no LLM] | Similarity gets worse as more unrelated categories kill (AUROC falls from 1 to 3 categories) | AUROC over random splits |

## Level 8 — Cheaper verification

**Objection:** the Truth Filter costs more lives than it saves.

- **Pooled** testing: one probe episode is evidence for every claim at once.
- **Guarded** testing: pooled, and the tester avoids tiles already proven deadly.

| ID | Hypothesis | Primary metric |
|---|---|---|
| L8-H1 | Guarded testing needs at most half the deaths per claim of separate testing | probe deaths per claim |
| L8-H2 | It does so without more wrong verdicts | share of wrong verdicts |
| L8-H3 | In a village of 20 with 20% liars, guarded testing costs fewer deaths per agent in total than not sharing | all deaths per agent, testing included |

## Level 9 — Smarter liars, trust ablation, fair bandwidth baselines

**Objections:** a liar that always flips is easy to catch; trust weights were set by hand; "230× smaller than
raw logs" is an easy comparison.

- 5 agents, 2 of them colluding. Attacks: *flip* everything; *sleeper* (honest for 3 rounds, then retracts and
  flips); *hide* (only calls dangers safe); *scare* (only calls safe tiles dangerous).
- Trust score without each of its four terms.
- Bytes: rule packets vs. raw logs, compressed logs, a table of outcome counts, and the Q-table.

| ID | Hypothesis | Primary metric |
|---|---|---|
| L9-H1 | Under *flip*, trust beats believing everything | success, mean over rounds |
| L9-H2 | *Sleeper* hurts trust more than *flip* does | success, mean over rounds |
| L9-H3 | Of the four trust terms, removing past accuracy hurts most | success, mean over rounds |
| L9-H4 | Rule packets are still at least 10× smaller than compressed logs | bytes |

## Level 10 — A better body

**Objection:** even with perfect knowledge, 10–13% of episodes end stuck, which caps every shield.

- Train the learner for the job: in 30% of training episodes tile names are hidden and tiles that already killed
  it are blocked, as a shield would do.

| ID | Hypothesis | Primary metric |
|---|---|---|
| L10-H1 [no LLM] | Shield-aware training at least halves the stuck rate with the perfect shield | stuck rate |
| L10-H2 | The ranking of the shields does not change with the better body | order of success rates |
