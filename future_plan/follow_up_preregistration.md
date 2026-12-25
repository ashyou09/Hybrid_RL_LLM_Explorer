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

# Level 12 — The Full Hybrid (added 2026-12-24)

*Written after development on training seeds 100–103 with the original exam tiles, before any run on the final seeds or
any LLM-based NPC on the fresh tiles.*

**Question.** Levels 1–10 tested rules in words, Level 11 tested memory as attention. Is an NPC that joins them better than
either part alone?

**The model.** Reinforcement learning gives the values (it killed / it was safe). The LLM reads single memories and writes
which property mattered. A memory whose rule covers the tile ahead gets extra attention:

`score = (Level 11 terms) + w_meaning · covers(rule, tile) · trust(rule)`

`w_meaning` is learned on training tiles with the other weights. `trust(rule)` falls when the rule's prediction for another
tile was wrong. Rules travel with shared memories. The LLM is asked about each event and rule once; lives need no calls.

**Setting.** The village of Level 11: 5 NPCs, 2 liars, a world that changes halfway, exams on the 42 fresh tiles,
10 training runs × 5 lives. "Hybrid" below reads every memory, like the LLM-only NPCs; a second version reads only two
memories per round.

**Development** (success): memory only 72.3%, LLM only with trust 84.0%, LLM vote 83.9%, simple hybrid 80.4%, hybrid 90.3%,
hybrid with 2 reads per round 85.1% (random reads 77.6%), perfect knowledge 94.4%. Alone with an honest memory, the LLM
only NPC was best (93.0% against 91.2%). With 50% misreadings: LLM only 58.5%, hybrid 71.5%, memory only 72.3%.

| ID | Hypothesis | Metric |
|---|---|---|
| L12-H1 | Hybrid beats memory only | exam success |
| L12-H2a, b | Hybrid beats LLM only: (a) newest trusted rule, (b) trust-weighted vote | same |
| L12-H3 | Attention hybrid beats a simple hybrid (trusted rule if one fits, else nearest experience) | same |
| L12-H4 | If the LLM gets 20% of rule–tile matches wrong, hybrid beats LLM only (a) | same |
| L12-H5 | If the LLM gets 50% wrong (useless), hybrid is at most 3 points worse than memory only | same; lower end of the 95% interval above −3 |
| L12-H6 | With two reads per round, reading the most attended memories beats reading random ones | same |
| L12-H7 | After the change, trust in rules helps (two reads per round) | success after the change |
| L12-H8 | **Against the hybrid:** one NPC with an honest memory does better with the LLM alone | success |

Holm correction covers H1–H4 and H6–H8. Everything else is exploratory.

**What it can show.** Claude's hand-written answers read every tile correctly by construction, also the fresh ones. Results at
0% error therefore show what the architecture does *with a good reader*. The error curve replaces that assumption by a range;
it simulates independent errors, and a real LLM may err in a more systematic way.

# Real, blind language models (added 2026-12-24)

*Written before any of these models was shown a single prompt of the project.*

Groq cannot be reached from the machine used here, but open models can be run on it. This replaces the hand-written answers
by genuine ones.

| Model (GGUF from Docker Hub `ai/`, 4-bit Q4_K_M, checksum verified) | Role |
|---|---|
| Llama 3.1 8B Instruct | **main model**: closest runnable relative of the planned Llama 3.3 70B |
| Qwen 2.5 7B Instruct | same size, different maker |
| Llama 3.2 3B Instruct | small model (hypothesis H7 of the original plan) |

**Rules of the run.** Prompts are the ones already in the repository and are not changed after seeing answers. Greedy decoding,
replies restricted to a JSON object. Every answer is cached and committed. All three models are reported, whatever comes out.

**Experiments.** Level 12 with all three models. The other levels with the main model, as far as CPU time allows, in the
order 7, 1, 2, 3, 8, 5, 6, 9, 4, 10; levels not reached are listed as not run.

| ID | Hypothesis | Metric |
|---|---|---|
| R-H1 | Llama 3.1 8B: hybrid beats memory only (Level 12 village) | exam success |
| R-H2 | Llama 3.1 8B: hybrid beats LLM only (newest trusted rule) | same |
| R-H3 | For each model, hybrid is at most 3 points worse than memory only | lower end of the 95% interval above −3 |
| R-H4 | The model that reads better (fewer wrong rule–tile matches) gets the larger learned weight | order of the three models |

R-H1 and R-H2 are Holm-corrected together. The error curve of Level 12 gives a prediction: a clear gain needs about 90%
correct matches, and none is left at 80%.

# Level 13 — Does it hold up? (added 2026-12-24)

*Written before Level 13 was run on any seed (only a two-run pipeline check with 40-episode lives and 2 exam episodes,
which says nothing about the outcome). Two world sizes were looked at with perfect knowledge only, to find a room the body
can cross: a room with an inner wall, 9×9 and 11×11 rooms were rejected because even perfect knowledge reached 1–53%.*

**Why.** A literature review found three weak points: the same ten training runs were used for every result of Levels 11 and
12, there is only one room, and simple baselines are missing. Level 13 uses **20 new training runs (10–29)**, the old 7×7
room (world A) and a larger 8×8 room (world B), and adds LRU forgetting, a hand-made "safe events first" rule, a majority of
the five nearest memories, and rules that are dropped after two failures (as in PRECEPT). Exams on the fresh tiles.
The reader is the ideal one (Claude, by hand) for the main table; the same level is also run with Llama 3.1 8B.

| ID | Prediction, for world A and for world B | Metric |
|---|---|---|
| R1 | Forgetting the least attended beats forgetting the oldest | deaths per life |
| R2 | Forgetting the least attended beats LRU | deaths per life |
| R3 | Forgetting the least attended is at most 2 deaths worse than the hand-made rule "safe events first" | interval below +2 |
| R4 | Copying the nearest experience beats learned attention for recall | exam success |
| R5 | Hybrid beats memory only | exam success |
| R6 | Hybrid beats rules that are dropped after two failures | exam success |
| R7 | Hybrid beats "rules first, else nearest" | exam success |

R1, R2 and R4–R7 in both worlds form one Holm family (12 tests, sign-flip test with 20 000 random sign patterns because
20 runs have too many to list); R3 is judged by its interval.

With Llama 3.1 8B: **R8** — hybrid is at most 3 points worse than memory only in both worlds.

# Which mistakes hurt? (added 2026-12-24, after the real-model runs)

*Written before any run with these two kinds of errors.* In the real-model runs Qwen misses 61% of the true matches but is
right more often when it claims one, and it gave the largest gain in the hybrid and the worst LLM-only NPC. That was noticed
after seeing the results, with three models. This test checks the explanation directly: the ideal reader is given only
**missed** matches or only **false** matches, with the *same expected number* of wrong matches (10% of all rule–tile pairs;
5% is reported as exploratory). Village, bodies and exams of Level 12.

| ID | Hypothesis | Metric |
|---|---|---|
| M1 | Hybrid: a reader that misses matches does better than one that claims false ones | exam success |
| M2 | LLM only (newest trusted rule): the other way round, missing hurts more | exam success |

Paired sign-flip tests over 10 runs, Holm over the two.

```bash
python -m research.levels.error_types
```

# Outcome of the real-model plan (2026-12-24)

Run: Level 12 with all three models, Level 13 with Llama 3.1 8B. **Not run with a real model: Levels 1–10** (Level 7 was
started and stopped after six answers; it needs about 1 000 more, roughly five hours on this CPU). R-H1 to R-H4 and R8 hold,
M1 fails (reversed), M2 holds. Write-up: [level_12/paper.md](../conclusion/level_12/paper.md), Section 5.

# Larger blind models (added 2026-12-24)

*Written before any of these models was shown a prompt of the project (only "which of these are fruit?" as a connection test).*

The planned Llama 3.3 70B is no longer offered by Groq. The largest open model it offers takes its place.

| Model (Groq API, default reasoning, temperature 0) | Role |
|---|---|
| gpt-oss-120b | **main large model** |
| Qwen 3.8 27B | middle size |
| gpt-oss-20b | small relative of the main model |

Same prompts, bodies, worlds and exams as before. The free plan allows about 100 requests per model and day and Level 12 needs
up to about 200, so the answers are collected over two or more days. No result is computed before a model's answers are
complete. All three are reported, whatever comes out.

| ID | Hypothesis | Metric |
|---|---|---|
| G-H1 | gpt-oss-120b: hybrid beats memory only (Level 12 village) | exam success |
| G-H2 | gpt-oss-120b: hybrid beats LLM only (newest trusted rule) | same |
| G-H3 | gpt-oss-120b brings a larger gain over memory than the best small model, Qwen 2.5 7B | gain, paired by run |
| G-H4 | The error curve predicts the gain: for each of the three models the measured gain is within 2 points of the curve of Level 12, read by straight lines between its points at the model's share of wrong matches | absolute difference |
| G-H5 | gpt-oss-120b, Level 13 (20 other runs, both rooms): hybrid beats memory only | exam success |

G-H1 to G-H3 are Holm-corrected together, the two rooms of G-H5 as well. G-H4 fails if one of the three models misses.

**Technical change, 2026-12-24, no result computed.** gpt-oss-20b used up Groq's default limit of 2 048 tokens while still reasoning and
returned empty answers (18 of its first 105; none of the other models'). An answer that was cut off is now requested once more with a
limit of 6 000 tokens and, for the two gpt-oss models, which can repeat themselves without end, with their setting "low reasoning". The
empty answers were deleted and are asked again.

**Outcome so far (2026-12-25), Qwen 3.8 27B.** Hybrid 75.6%, memory only 71.9%: +3.6 points [+2.6, +4.6]. **G-H4 fails:** at 6.5% wrong
matches the curve gives +6.7, so the model misses it by 3.1 points, and one miss is enough. The other hypotheses wait for their answers.
The code that judges them (`research/levels/large_models.py`) was committed before this result; afterwards only its display was changed, so
that it says "fails" at the first miss, as registered, instead of "waiting".

**Outcome so far (2026-12-25), gpt-oss-120b.** Hybrid 73.2%, memory only 71.9%, LLM only 65.1%. **G-H1 holds** (+1.3 [+0.6, +1.9], p = 0.023),
**G-H2 holds** (+8.1 [+6.6, +9.8], p = 0.006), **G-H3 fails** (its gain is 0.9 points *smaller* than that of Qwen 2.5 7B [−1.9, +0.3]).
It lies 1.5 points below the error curve, inside the margin of G-H4. **G-H5 holds** in both
rooms of Level 13: +1.4 [+1.0, +1.8], p < 0.001, and +0.9 [+0.4, +1.4], p = 0.002.

**Outcome (2026-12-25), gpt-oss-20b.** Hybrid 72.4%, memory only 71.9%: +0.5 [−0.1, +1.0], not significant; LLM only 59.7%. No own hypothesis
was registered for it except G-H4, which it misses too: at 12.7% wrong matches the curve gives +3.4, 3.0 points more than measured. All
three models are now reported.

**Not registered, seen afterwards:** the LLMs read surprising events worse than expected ones (`research/levels/surprise_reading.py`).

## A fourth large model, through OpenRouter (added 2026-12-24)

*Written before this model was shown any prompt, and before any result of the three Groq models was computed.*

Llama 3.3 70B is not offered for free by OpenRouter either. We take **Nemotron 3 Ultra** (550 billion parameters, 55 billion active,
`nvidia/nemotron-3-ultra-550b-a55b:free`): the largest free model there whose weights we could confirm to be open. Only free models are
used. The free plan allows 50 requests per day, so the answers take about four or five days. Same prompts, worlds and exams, default
reasoning, temperature 0. No result is computed before its answers are complete, and it is reported whatever comes out.

| ID | Hypothesis | Metric |
|---|---|---|
| O-H1 | Hybrid beats memory only (Level 12 village) | exam success |
| O-H2 | Hybrid beats LLM only (newest trusted rule) | same |
| O-H3 | Its gain is within 2 points of the error curve, read as in G-H4 | absolute difference |

O-H1 and O-H2 are Holm-corrected together.

**Change of model, 2026-12-24, before any answer.** The free server of Nemotron 3 Ultra returned only errors (HTTP 404; it was up for 33%
of the last day), so it gave no answer at all. We take **GLM-5.3** (`z-ai/glm-5.3:free`, open weights: zai-org/GLM-5.3) instead: a large
reasoning model that was up for 99.9% of the day. O-H1 to O-H3 stay as they are.

**Second change of model, 2026-12-24, before any result.** The free server of GLM-5.3 refused nearly every request as "rate-limited
upstream": about 120 tries gave 3 answers. No result was computed from them; they stay in the cache and are not used. We take **Nemotron
3.5 Super VL** (`nvidia/nemotron-3.5-super-vl:free`, 120 billion parameters, 12 billion active, open weights:
nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) instead. It was chosen because it is the largest free model with open weights that
answered a neutral test question ("What is 7 times 8?"); it had seen no prompt of the experiment when this was written. We use text only.
O-H1 to O-H3 stay as they are.

# Level 14: rivals and objections from the literature (added 2026-12-24)

*Written after reading the closest papers in full and before the first run of this level (only a two-run smoke test of the code, whose
numbers were not looked at).*

1. **A rival forgetting rule.** TokenWorth (Lai et al. 2026, arXiv:2610.26453) forgets the memory with the lowest learned worth
   (similarity, utility, reliability, recency). We rebuild its linear scorer with the paper's constants. Differences: deaths are stored
   too, every event may enter a full memory, no kernel correction. 16 slots, runs 10–29, both rooms of Level 13.
2. **Do the weights travel?** Same setting, with attention weights learned in the *other* room.
3. **Systematic mistakes.** The error curve of Level 12 uses independent mistakes, the mild case. Here the reader is always wrong for whole
   pairs (meaning of a rule, category of tile). Ideal reader, village of Level 12, runs 0–9, both kinds of mistakes at 10, 20 and 30%.

| ID | Hypothesis | Metric |
|---|---|---|
| N1 | Forgetting the least attended kills less often than TokenWorth's rule (both rooms) | deaths per life |
| N2 | Weights from the other room cost at most 2 deaths per life (interval below +2, both rooms) | deaths per life |
| N3 | At 10% wrong matches, systematic mistakes hurt the hybrid more than random ones | exam success |
| N4 | With 20% systematic mistakes the hybrid still beats LLM only (newest trusted rule) | exam success |
| N5 | With 30% systematic mistakes the hybrid is at most 3 points below memory only (interval above −3) | exam success |

N1, N3 and N4 are Holm-corrected together. N1 and N2 count as holding only if they hold in both rooms.

## Is it worth learning the weight of the LLM? (added 2026-12-24, before the first run)

The hybrid learns the weight of the rules together with the LLM it will use. The alternative is a fixed weight. We take the attention
weights learned with the ideal reader and give them to NPCs that use a real, weaker LLM. This is also the case of an LLM that gets worse
after training. Village of Level 12, runs 0–9, LLM reads everything, trust in single rules stays on in both conditions.

| ID | Hypothesis | Metric |
|---|---|---|
| W1 | Llama 3.1 8B: learned weight beats the fixed weight | exam success |
| W2 | Qwen 2.5 7B: the same | same |
| W3 | Llama 3.2 3B: the same | same |

Holm-corrected together.

## A fairer rival (added 2026-12-24, after the Level 14 results, before the first run)

**What we saw.** In Level 14 our rebuilt TokenWorth rule had 55.6 (A) and 66.1 (B) deaths per life, more than random forgetting (39.7 and
46.4). **Likely reason.** We had left out the paper's admission gate (Appendix B.1). It keeps near-copies out of a full memory. Without it,
repeats of harmless tiles look useful, fill the slots and push the deaths out. So N1 beat a rival that we had weakened ourselves.
We now add the gate with the paper's constants (novelty 0.35, write 0.02, positive share 0.45, replacement 0.10, utility 0.5) and run the
same 20 training runs in both rooms. N1 stays reported as registered, but claims about TokenWorth will rest on this run.

| ID | Hypothesis | Metric |
|---|---|---|
| P1 | Forgetting the least attended kills less often than TokenWorth's rule with its gate (both rooms, Holm) | deaths per life |

*This prediction was made knowing the result without the gate.*

## A question that tells the LLM to accept surprises (added 2026-12-25, before any LLM saw the new wording)

**What we saw.** All six real LLMs miss more true matches after a surprising event than after an expected one (exploratory). gpt-oss-120b
explains surprises away: broken glass was safe because of "a protective coating". **Idea.** Say in the question that the outcome is a fact.

Only the question that turns one experience into a rule changes. Two sentences follow the experience:

> The outcome is a fact, even if it surprises you: in this world a tile can kill or be harmless against common sense.
> Do not explain the outcome away with something the experience does not mention, such as a hidden coating or a special state.

The wording was written after reading the old answers (hence the "coating"), so it is tuned to a known failure. It names no category and no
tile. It is used once, as written here; no other wording is tried on these models before the result is reported. The questions "does this rule
fit these tiles?" and "is this tile dangerous?" stay as they are, and so do the cached answers to them.

**Set-up.** The six LLMs with complete answers (Llama 3.2 3B, Llama 3.1 8B, Qwen 2.5 7B, Qwen 3.8 27B, gpt-oss-20b, gpt-oss-120b). Village and
exams of Level 12, runs 0–9, LLM reads everything, weights learned separately for each LLM and wording. An event is *surprising* if it
disagrees with what the same LLM says about the tile beforehand. No result is computed before the answers of all six are complete.
Code: `research/levels/accept_surprises.py`.

| ID | Hypothesis | Metric |
|---|---|---|
| S-H1 | With the new wording the LLMs miss fewer true matches after a surprise | share missed, mean of the six LLMs, paired over the 18 training tiles that have a category |
| S-H2 | The gap between surprising and expected events shrinks (so the wording does not just change everything) | gap in the share missed, same pairing |
| S-H3 | The hybrid passes more exams with the new wording | exam success, mean of the six LLMs, paired by training run |
| S-H4 | The same for gpt-oss-120b alone, the LLM with the largest gap | exam success, paired by training run |

The four are Holm-corrected together. **What would speak against the idea:** the LLMs miss less only because their rules claim more, so false
matches are reported next to the missed ones. The 18 tiles come from six categories and are not fully independent; we report this limit.
Nemotron 3.5 Super is not part of the test.
