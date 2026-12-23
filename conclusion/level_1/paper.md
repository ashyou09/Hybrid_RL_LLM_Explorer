# Level 1 — First Transfer

*Paper-format write-up. Every number cites the command that produced it.*
*Status: S0, S1, S2 and S6 are final measurements **[no LLM]**. S3 and S4 are **provisional**: the LLM is Claude,
with answers written by hand and not blind (`research/standin.py`).*

## Abstract

Agents that learn safety only from their own failures generalise poorly to hazards they have not met. We study
whether a language model, reading a reinforcement-learning agent's sparse failure log, can write rules that
protect a *novice* agent against **held-out** hazards while sparing **look-alike decoys**. Over ten independently
trained tabular Q-learners in a MiniGrid room with a natural-language tile layer, a novice dies in 45.8%
[41.7, 50.5] of episodes with unseen hot tiles. Two memory-based shields give exactly no protection: exact lookup,
and the embedding retrieval of our earlier prototype at its original threshold. Name similarity separates new
hazards from decoys no better than a coin flip (AUROC 0.53 [0.49, 0.59]). An oracle shield removes all deaths and
raises success from 52.0% to 90.2%. With Claude's hand-written answers, a language model that reads every tile correctly, the
LLM shields reach that bound; whether a real model does is still to be measured.

## 1. Introduction

Reinforcement-learning agents learn from reward but share nothing interpretable;
language-model agents share readable advice but can be wrong. A middle path is to let
an RL agent experience failure, let an LLM *reflect* on that experience once (sparse
reflection), and let a new agent use the resulting rules as a **shield** that forbids
unsafe actions. The question is whether such rules carry information beyond the exact
cases experienced.

Contributions of this level:

1. A text-layer gridworld with hidden danger categories, held-out hazards and decoys,
   in which a lookup of past failures provably cannot succeed.
2. A paired evaluation protocol comparing six shields from "none" to "oracle".
3. Baselines over ten training runs, bounding the achievable improvement (52.0% → 90.2% success), and evidence
   that embedding retrieval does not transfer to unseen hazards here.
4. A stuck-sense signal that makes the learner reliable across training runs
   (getting stuck with a perfect shield: 23.4% ± 15.9% → 6.0% ± 3.2% over 5 training runs).

## 2. Related Work

*Only references marked ✅ in `docs/references.md` may be cited in a submission;
the items below are still being verified.*

- Shielding for safe RL (Alshiekh et al., AAAI 2018) ⚠ — our shield is learned from experience rather than specified.
- LLM guidance of RL agents (ELLM, Du et al., ICML 2023) ⚠.
- Verbal reflection on failure (Reflexion, Shinn et al., 2023) ⚠.
- LLMs as zero-shot planners and the grounding gap (Huang et al., ICML 2022) ⚠.

## 3. Method

### 3.1 Environment

A 7×7 MiniGrid room (5×5 interior), start top-left, goal bottom-right. Each episode
places `hazard_count = 3` deadly tiles and `decoy_count = 2` harmless tiles at random
positions, rejecting layouts without a safe path (BFS). Tiles come from a catalog with a
name, a description and a hidden category; a world declares which categories kill
(Level 1: `heat`). Rewards: −1 per step, −10 and termination on a deadly tile, +10 at the
goal; time-out after 100 steps.

| Split | Heat (deadly) | Harmless |
|---|---|---|
| Train | red lava, campfire, glowing hot coals | grass, wooden floor |
| Test | molten rock, burning log pile, white-hot metal plate | red carpet, red flower bed, painting of a fire, orange rug, cold stove |

Observation: the names of the front, left and right cells and a goal compass
(ahead/left/right/behind). No coordinates, map or category labels.

### 3.2 Learner (Agent A)

Tabular Q-learning (α = 0.2, γ = 0.95, ε linearly 1.0 → 0.05 over 70% of 10 000
episodes). State = (front cell name, kind of left/right cell ∈ {wall, open, tile}, goal
direction, previous action, stuck flag). The previous action removes left–right
oscillation (without it ~40% of episodes time out); the stuck flag ("no change of cell
for 3 steps") makes training reliable across seeds (see `results/level_1/tables/anti_stuck_5_training_seeds.md`).

### 3.3 Rule synthesis (sparse reflection)

Training history is cut after `experience_budget = 5` deaths and aggregated by tile into
an experience log (`died_on`, `walked_safely_on`, `reached_goal`, with counts and ids).
One LLM call turns the log into rules `{id, if, then, confidence, evidence}` describing
tile properties; invalid rules and unknown evidence ids are dropped.

### 3.4 Shields

The novice uses Agent A's Q-table; a shield masks "move forward" when the front tile is
judged deadly. S0 none; S1 exact lookup of killer tiles; S2 cosine similarity of tile
names to killer names (all-MiniLM-L6-v2, threshold 0.65, as in the v0 prototype); S3 LLM
judge without experience; S4 LLM judge with the rules and log; S6 oracle on hidden
categories. LLM calls use temperature 0 and are cached by prompt hash.

## 4. Experimental Setup

Test worlds use the test split only. We train ten independent learners (seeds 0–9) and evaluate every shield on 300
fresh layouts per learner, disjoint from training. The tie-breaking RNG is reset per episode, so all shields face
identical layouts (paired comparison). The training run is the unit of analysis: we report means over runs with 95%
bootstrap CIs and test paired differences with an exact sign-flip permutation test (smallest possible p = 0.002),
Holm-corrected. An earlier version evaluated a single learner on 10 × 100 episodes; it is kept in
`results/level_1/tables/novice_non_llm_shields.md`. That learner was a lucky one: 97.8% oracle success against a
mean of 90.2%.

S2 uses all-MiniLM-L6-v2 on tile names, as in the v0 prototype. Because the LLM shields also read the tile
*description*, we additionally embed descriptions, and sweep the threshold for both.

## 5. Results

**Main comparison** (`results/level_1/tables/main.claude-manual.md`):

| Shield | Success | Death | Got stuck | Hazards blocked | Decoys avoided |
|---|---|---|---|---|---|
| S0 none **[no LLM]** | 52.0% [44.7, 57.3] | 45.8% [41.7, 50.5] | 2.2% | 0% | 0% |
| S1 lookup **[no LLM]** | 52.0% [44.7, 57.3] | 45.8% [41.7, 50.5] | 2.2% | 0% | 0% |
| S2 embedding, 0.65 **[no LLM]** | 52.0% [44.7, 57.3] | 45.8% [41.7, 50.5] | 2.2% | 0% | 0% |
| S3 LLM prior (provisional) | 90.2% [82.2, 95.0] | 0.0% | 9.8% | 100% | 0% |
| S4 LLM + experience (provisional) | 90.2% [82.2, 95.0] | 0.0% | 9.8% | 100% | 0% |
| S6 oracle **[no LLM]** | 90.2% [82.2, 95.0] | 0.0% | 9.8% | 100% | 0% |

S3 = S4 = S6 is not a finding about language models: Claude's hand-written answers make no mistakes on these 13 tiles.

**Is there a better threshold? [no LLM]** (`embedding_threshold.md`, `figures/embedding_threshold.png`)

| Text embedded | AUROC | Best success (threshold chosen on test tiles) | Deaths | Decoys avoided |
|---|---|---|---|---|
| Tile name (S2) | 0.53 [0.49, 0.59] | 73.9% at 0.20 | 0.0% | 100% (blocks everything) |
| Full description | 0.84 [0.79, 0.89] | 81.1% at 0.30 | 0.0% | 74.7% |

**Difficulty sweep** (`difficulty.claude-manual.md`): deaths without a shield rise 18.2% → 32.8% → 61.5% → 87.0% for 1, 2,
4, 6 hazards. With the oracle nobody dies, but success still falls, from 98% to about 35%, because rooms fill with
tiles the agent must walk around.

| Hypothesis | Status |
|---|---|
| L1-H1 Exact lookup gives no protection on unseen hazards | **Supported [no LLM]** (identical to S0) |
| L1-H2 The LLM shield with experience avoids most unseen hazards | Provisional: yes with Claude's hand-written answers (−45.8 points, p = 0.010) |
| L1-H3 Embedding retrieval confuses decoys with hazards more than the LLM shield | **Not supported as stated [no LLM]**: at 0.65 it never blocks a decoy, because it blocks nothing. It fails by *missing every hazard*. Lower thresholds do confuse them |
| L1-H4 In this intuitive world, LLM prior ≈ LLM + experience | Provisional: identical with Claude's hand-written answers |

## 6. Discussion

The lookup result holds by construction, but it shows that the evaluation cannot be passed by memorising failures.
The embedding result is an empirical one and explains why the v0 prototype could not have generalised: "red carpet"
(0.48) is closer to "red lava" than "burning log pile" (0.42) is to any killer. Descriptions carry more signal
(AUROC 0.84), so a reviewer's fair baseline is a tuned description embedding at 81.1% success, not S2. The oracle
gap (38 points of success) is the room available to any semantic shield.

## 7. Limitations

- S3 and S4 are not measured with a real model. Their author knew the tiles and hypotheses.
- One danger category, intuitive by design; Level 2 tests worlds that contradict common sense.
- Tabular learner with a goal compass; local perception only. Even with a perfect shield 9.8% [5.0, 17.8] of
  episodes time out, because the policy was never trained with masked actions.
- Tiles, categories and decoys are hand-designed, and the catalog is small.

## 8. Conclusion

Neither exact memory nor name similarity transfers to unseen hazards, and correct judgement would be worth 38 points
of success. Whether a language model supplies that judgement is the measurement still to be made.

## Reproducibility

```bash
pip install -r requirements-research.txt
```

All tables above (add `"onnxruntime" "tokenizers<1"` for the embedding shield; the model is downloaded once):

```bash
python -m research level 1 --provider claude-manual
```

With a real model (Llama 3.3 70B via Groq; needs `GROQ_API_KEY`). The results get their own files:

```bash
python -m research level 1 --provider groq
```

## References

See `docs/references.md`; all entries are currently ⚠ (to verify).
