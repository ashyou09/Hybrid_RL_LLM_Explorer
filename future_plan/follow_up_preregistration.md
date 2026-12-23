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

---

# Level 11 — Memory as Attention (added 2026-12-23)

*Written after Levels 7–9 were finished and before any Level 11 code existed or ran.*

**Goal of the project, in one line:** game characters (NPCs) that save, recall and share memories the way people do,
with weights that decide what matters, like attention in a transformer. Levels 1–10 test the pieces around this idea.
Level 11 tests the idea itself, **without any LLM**, so its numbers will be final.

**The model.** The tile ahead is the *query*, each stored memory has a *key* (embedding of the tile's description) and
a *value* (+1 it killed, −1 it was safe). A memory's attention weight is

`softmax( w_sim · similarity − w_time · age + w_surprise · surprise + w_trust · log trust )`

and the NPC avoids the tile if the weighted value is above a threshold. The weights are **learned** on separate lives
that use training tiles only. Test tiles are never seen while fitting.

**The life of an NPC.** 200 episodes in training-tile worlds of the *surprise* catalog. Three of six categories kill.
Halfway, the world changes: one deadly category becomes safe and one safe category becomes deadly. Every 20 episodes it
sits an exam in worlds made of tiles it has never seen. In 10% of episodes it is curious and ignores its memory, in
every condition. 10 training runs × 5 lives. Development uses other seeds (100 and up).

| Part | Conditions |
|---|---|
| Recall (unlimited memory) | none, exact lookup, nearest experience (newest wins ties), equal weights (relevance + recency + importance, in the style of Generative Agents, top 5), learned attention, attention without each term, oracle |
| Save (16 slots, learned attention recall) | forget the oldest, forget at random, forget the least surprising, forget the least attended; and unlimited memory |
| Share (5 NPCs, 2 liars that flip values, 2 memories per NPC and round) | none, random, newest, most surprising, most attended; with and without the trust term |

| ID | Hypothesis [all no LLM] | Primary metric |
|---|---|---|
| L11-H1 | Learned attention beats nearest experience | exam success, mean over the life |
| L11-H2 | Learned attention beats equal weights | same |
| L11-H3 | After the change, removing the time term hurts more than removing surprise | exam success after the change |
| L11-H4 | With 16 slots, forgetting the least attended beats forgetting the oldest | exam success, mean over the life |
| L11-H5a | With liars, the trust term improves shared memory | same |
| L11-H5b | Sharing the most attended memories beats sharing random ones | same |

All six tests are Holm-corrected together. Every other comparison is exploratory and will be labelled so.

## Level 11, addendum (written after development, before the final run)

Development used training seeds 100–103 only, with 16 lives (8 for sharing). What it showed, and what we changed:

| Development result (exam success) | Consequence |
|---|---|
| Plain attention 71.3%, nearest experience 77.0%, equal weights 72.0% | **L11-H1 will probably fail.** It stays registered as written |
| Safe memories pile up as copies and outvote rare deaths | New option **merge**: a repeated experience refreshes the old memory. Attention rises to 74.4% |
| Learned query/key projection: 65%, although practice looked better | Dropped (it memorised the training tiles) |
| Two liars among five: attention with trust 72.3%, nearest experience 67.2% | New hypothesis H6 |
| 16 slots: 18 deaths per life when the least attended is forgotten, 38 when the oldest is | New hypothesis H7 |

Development looked at exam scores, so the exam tiles are no longer unknown to *us*. The addendum hypotheses are
therefore judged on a **fresh exam catalog of 42 tiles** (`CATALOG_FRESH`) on which no memory was ever tested.

| ID | Hypothesis, judged on the fresh tiles | Primary metric |
|---|---|---|
| L11-H6 | With 2 liars of 5, merged attention with trust beats nearest experience on the same shared memories | exam success |
| L11-H7 | With 16 slots, forgetting the least attended costs fewer deaths than forgetting the oldest | deaths per life |
| L11-H8 | Merging repeated memories improves attention recall | exam success |

Two safeguards: *nearest experience that ignores distrusted senders* is reported next to H6, because the gain may come
from trust and not from attention; and H1–H5 are also reported on the fresh tiles. Holm correction covers H1–H8.
