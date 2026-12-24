# LLM-written rules and learned reliance on the LLM: the closest papers (as of 24 December 2026)

**This is version 2.** Version 1 was built from search passages because arxiv.org was blocked. The papers were now downloaded from arxiv.org and read. Every number below comes from the paper itself, with its section or table, unless marked [R] or [S].

- **[R]** = from the authors' own public GitHub files, not from the paper.
- **[S]** = from a search passage only. Do not quote or print it before checking.
- Text in quotation marks was compared with the downloaded text. Line-break hyphens were removed.

### Reading level per paper

"Full text read" means main text and appendices, without the reference list.

| Paper | Label | Not read |
|---|---|---|
| Calibration-Gated bandits 2604.14961v1 | **FULL TEXT READ** | - |
| AEB, *How should experience act?* 2612.33228v1 | **FULL TEXT READ** | AI-use statement, first lines of App. A.1 |
| PRECEPT 2603.09641v1 | **FULL TEXT READ** | - |
| RPMS 2603.17831v1 | **FULL TEXT READ** | - |
| *When Is Language-Model Advice Worth Buying?* 2609.29548v2 | **FULL TEXT READ** | version 1 only searched, to compare tables |
| *Jump Start or False Start?* 2604.02527v1 | **FULL TEXT READ** | - |
| *When to ASK* 2604.02226v1 | PARTLY READ | read: abstract, Sec. III (method) to VI. Not: introduction, background, most of the appendix |
| *Lessons from Luck* 2610.33029v1 | PARTLY READ | read: Sec. 1-8. Not: Appendices A-H |
| ExpeL 2308.10144v3 | PARTLY READ | read: abstract, Sec. 4-5, conclusion and limitations. Not: introduction, related work, appendix |
| AutoManual 2405.16247v4 | PARTLY READ | read: abstract, Sec. 3-5, App. A, B, F and the start of C. Not: introduction, related work, D, E, G, H |
| MIRA 2602.17930v1 | PARTLY READ | read: abstract, Sec. 2-5, App. G.4-G.6 and H. Not: proofs, related work, other appendices |
| 2411.14457v1 | PARTLY READ | read: abstract, Sec. 4-6. Not: introduction, related work, discussion |
| 2510.08779v1 | PARTLY READ | read: all of the main text. Not: appendix |
| 2504.03185v1 | PARTLY READ | read: abstract, Sec. 3-7. Not: introduction, part of related work, appendices |
| AEC 2506.01442v2 | PARTLY READ | read: abstract, Sec. 3-5, limitations. Not: introduction, related work, appendices |
| TrustFlow (NeurIPS 2026) | **ABSTRACT ONLY** | one arXiv search found no version |
| Other extra papers (end of Section 1) | ABSTRACT ONLY [S] | everything else |

**"Ours"** (from the project's own notes): attention score over single memories + one added term `w * 1[rule covers the object] * rule trust`; `w` learned from outcomes; the LLM reads one memory and writes one condition. LLM errors in our tests are simulated and independent.

## 1. Does any of them make an LLM-written rule one term of a memory's attention/retrieval score, with a weight learned from outcomes, and compare it with each part alone when sources lie and the world changes?

### Takeaway
No. None of the fifteen papers read does this, and in particular not the three closest ones (calibration-gated bandits, AEB, PRECEPT). But every ingredient exists separately. Only the exact combination can be claimed, as "to our knowledge", and TrustFlow stays unchecked.

### Cited Findings

**The three papers that come closest**

| | What is weighted | How the weight is set | Is there a memory score with a rule term? |
|---|---|---|---|
| Calibration-gated 2604.14961 | the LLM's reward guesses, as pseudo-data in a bandit | fixed formula on the LLM's measured error | no memory, no rules |
| AEB 2612.33228 | stored LLM-reviewed experiences | reliability is **one of nine equal factors** in a retrieval score; influence set by thresholds | yes, but fixed equal weights, and only over the experiences themselves |
| PRECEPT 2603.09641 | two kinds of source: static and dynamic knowledge | Beta counts of wins and losses | no; the winner takes all |

**1a. Calibration-gated LLM pseudo-observations** — *Calibration-Gated LLM Pseudo-Observations for Online Contextual Bandits*, Maksim Pershin, Ivan Golovanov, Pavel Baltabaev, Natalia Trankova; arXiv, 16 April 2026.
- GPT-4o-mini predicts rewards of arms that were not played. These enter LinUCB with weight `lambda * exp(-eta * E_t)` (Eq. 9), where `E_t` is a running average of the LLM's squared error on the arm that **was** played (Eq. 10) — [arXiv](https://arxiv.org/abs/2604.14961)
- So the LLM's influence follows its measured mistakes, but by a hand-set formula (eta = 10, beta = 0.95). No parameter is learned — [arXiv](https://arxiv.org/abs/2604.14961)
- News task MIND, regret at round 100 (lower is better, Table 4): no LLM 32, constant weight **26**, calibration gate **33**. The gate was "too aggressive: it silences the LLM even though its predictions are directionally useful" (Sec. 7.4) — [arXiv](https://arxiv.org/abs/2604.14961)
- Mushroom task (Table 3): no LLM 265, LLM variants 295 and 365. The gate itself was **not** run there — [arXiv](https://arxiv.org/abs/2604.14961)
- Limits (Sec. 8.3): one seed, 100 rounds, one LLM, two tasks. No lying sources, no change, no error-rate curve — [arXiv](https://arxiv.org/abs/2604.14961)

**1b. Adaptive Experience Binding (AEB)** — *How should experience act? Adaptive experience binding for agent self-evolution*, Boan Yang, Leming Shen, Yuanqing Zheng; printed as "Published as a conference paper at ICLR 2027"; arXiv, 20 December 2026.
- Retrieval score = average of nine factors plus one fixed neutral term. One factor is experience reliability. "All factors are normalized to [0, 1] and equally weighted" (App. A.3). The score only chooses which experiences to examine; it does not decide their influence — [arXiv](https://arxiv.org/abs/2612.33228)
- Influence is a discrete mode per step: do nothing, advise, enforce, downgrade or release. Fixed thresholds: support from at least 2 tasks to become active; support of 6 and confidence 0.8 to enforce (App. A.4) — [arXiv](https://arxiv.org/abs/2612.33228)
- The learning signal is an LLM judge's success label, not the benchmark's truth (App. A.8) — [arXiv](https://arxiv.org/abs/2612.33228)
- SWE-Bench-Verified, DeepSeek-V4-Flash, 500 tasks (Table 5): no memory 63.4, advise only 72.6, enforce only **19.2**, full AEB **83.8**% — [arXiv](https://arxiv.org/abs/2612.33228)
- A second experiment with a frozen store, 250 tasks and another model (Table 6): advise only 78.0, simple dynamic 76.4, full 81.6% — [arXiv](https://arxiv.org/abs/2612.33228)
- No liars, no changing world, no memory-only against rules-only test — [arXiv](https://arxiv.org/abs/2612.33228)

**1c. PRECEPT** — *PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories*, Arash Shahmansoori; arXiv, 10 March 2026.
- Its rules are an exact table "condition key -> solution", stored after a success. The paper says it "does not discover arbitrary new symbolic tokens from raw unstructured text" (Sec. 3.1). So a rule is **not** an LLM's reading of a memory — [arXiv](https://arxiv.org/abs/2603.09641)
- Reliability per source type: static knowledge starts at Beta(5,5), dynamic at Beta(5,3). After a conflict the winner's count goes up and the loser's goes down (Def. 4.1) — [arXiv](https://arxiv.org/abs/2603.09641)
- **Wrong source** (Exp. 6, Table 20), first-try success with / without it, integration task: PRECEPT 80.0 / 85.0, ExpeL 46.7 / 50.0, Reflexion 38.3 / 38.3. Logistics: 92.5 / 97.5, 85.0 / 85.0, 60.0 / 57.5 — [arXiv](https://arxiv.org/abs/2603.09641)
- The wrong source's reliability falls to 0.01-0.06 and it never wins a conflict (Sec. 7.7.3) — [arXiv](https://arxiv.org/abs/2603.09641)
- **Changing world** (Exp. 7, Table 22), logistics: right after the change PRECEPT 28.3%, below Reflexion 40.0% and ExpeL 35.7%; by the fourth encounter 83.3 / 43.8 / 77.1% — [arXiv](https://arxiv.org/abs/2603.09641)
- The wrong source and the change are tested in **separate** experiments. The source is always wrong, and there are only two source types, not several senders. No rules-only or memory-only version — [arXiv](https://arxiv.org/abs/2603.09641)

**Rules together with episodic memory, against each alone**
- **RPMS** — *RPMS: Enhancing LLM-Based Embodied Planning through Rule-Augmented Memory Synergy*, Zhenhang Yuan, Shenghai Yuan, Lihua Xie; arXiv, 18 March 2026.
  - ALFWorld, Llama 3.1 8B, 134 tasks (Table 3): neither 35.8, memory only 41.0, rules only 50.7, both **59.7**%. ScienceWorld, GPT-4 (Table 5): 44.9 / 46.0 / 51.3 / 54.0 — [arXiv](https://arxiv.org/abs/2603.17831)
  - Without conflict handling, both together (47.8%) score **below** rules only (Table 4). Rules always win a conflict (Sec. 3.4), so the priority is fixed — [arXiv](https://arxiv.org/abs/2603.17831)
  - **Caution:** the paper's own paired test finds no significant gain of rules + memory over rules only: 53.0 vs 50.7%, p = 0.783 (App. G). That test uses the weaker "soft-only" version; the 59.7% version was not tested — [arXiv](https://arxiv.org/abs/2603.17831)
  - The rule manual is written by people ("the rule manual is human-authored", Ethical Considerations) — [arXiv](https://arxiv.org/abs/2603.17831)
- **ExpeL** — *ExpeL: LLM Agents Are Experiential Learners*, Zhao et al.; AAAI 2024. Insights only / retrieval only / both: HotpotQA 36 / 31 / 39%, ALFWorld 50 / 55 / 59% (Sec. 5.2, Fig. 5). All insights go into the prompt; there is no weight (Sec. 4.3) — [arXiv](https://arxiv.org/abs/2308.10144)
- **AutoManual** — Chen et al.; NeurIPS 2024. ALFWorld 97.4% with GPT-4-turbo; without the skill and reflection library 89.5%; library without rules 88.1% (Tables 1 and 4). All rules go into the prompt — [arXiv](https://arxiv.org/abs/2405.16247)

**Reliance on an LLM that changes during learning**
- **2510.08779** — *Guiding Exploration in Reinforcement Learning Through LLM-Augmented Observations*, Vaibhav Jain, Gerrit Grossmann; arXiv, 9 October 2025. The LLM's hint is an extra input to PPO, so reward decides **implicitly** whether it is used. PickupLoc 17.2 -> 29.5% with hints, 42.1% with perfect hints; OpenDoor 74.2 / 75.0 / 96.4% (Table 2). No memory, no rules — [arXiv](https://arxiv.org/abs/2510.08779)
- It states that wrong hints are ignored ("when suggestions are incorrect, agents learn to ignore them"), but the main text shows no experiment with deliberately wrong hints — [arXiv](https://arxiv.org/abs/2510.08779)
- **2609.29548** (details in Section 2): the agent asks and obeys the LLM only when its own learned value estimates favour it (Eq. 2 and 5). So "an RL agent judges LLM advice from its own experience" is also published — [arXiv](https://arxiv.org/abs/2609.29548)
- **MIRA** — Narjes Nourzad, Carlee Joe-Wong; ICLR 2026. LLM subgoals and the agent's own good runs share one memory graph. Each match counts as confidence x estimated reward x goal match x similarity (Eq. 2). That is added to PPO's advantage with a weight that **decays by schedule** (Eq. 3) — [arXiv](https://arxiv.org/abs/2602.17930)
- MIRA against LLM4Teach on DoorKey: mean return 0.898 vs 0.912, p = 0.8495, no significant difference (App. G, Table 4) — [arXiv](https://arxiv.org/abs/2602.17930)
- **2411.14457** — *Guiding Reinforcement Learning Using Uncertainty-Aware Large Language Models*, Maryam Shoaeinaeini, Brent Harrison; arXiv, 15 November 2024. The LLM's share is one minus its **own entropy** (Eq. 3), not its success. Area under the reward curve (Table 1): this method 4318.65, uncalibrated LLM 4240.22, linear decay 2977.79, no LLM 938.24. So +45% over linear decay but only about +2% over the uncalibrated LLM. One seed is described — [arXiv](https://arxiv.org/abs/2411.14457)
- **AEC** — *Agentic Episodic Control*, Yang et al.; arXiv v2, 26 June 2026 (Findings of ACL 2026 according to the listing). The LLM describes the state, the description indexes the memory, and an LLM yes/no decides whether to recall (Eq. 12-13). No weight is learned — [arXiv](https://arxiv.org/abs/2506.01442)
- **TrustFlow** (abstract only): trust in the LLM scaled by the agent's **learning progress**, ending without the LLM — [listing](https://paperswithcode.co/paper/128060)

**Changing danger zone** — 2504.03185, *Learning Natural Language Constraints for Safe Reinforcement Learning of Language Agents*, Jaymari Chua, Chen Wang, Lina Yao; arXiv, 4 April 2025.
- 5x5 grid; a second danger zone appears. Violations per run after the change (Table 2): this method 1.523, hand-coded rule 1.860, no rule 2.588. So "fewer violations" is true against the baselines, although its own rate rose from 0.833. Success stays near 0.2 for all three — [arXiv](https://arxiv.org/abs/2504.03185)
- Despite the title, the constraint in this experiment is a learned table of numbers, not text written by an LLM (Sec. 4.2) — [arXiv](https://arxiv.org/abs/2504.03185)

**Extra papers known only from search passages [S]; check before citing**
- *MemRL*: retrieval = similarity + learned value, trade-off set by hand [S] — [arXiv](https://arxiv.org/html/2601.03192v2). *CoEvo-Mem*: answer correctness trains retrieval [S] — [arXiv](https://arxiv.org/html/2608.01739). **Both matter for the phrase "retrieval weight learned from outcomes"; read them next.**
- *Learning to Trust* (Asmar, Kochenderfer; not an LLM paper): belief over an adviser's quality [S] — [arXiv](https://arxiv.org/html/2511.12378). *PriorZero*: weight on an LLM prior follows entropy [S] — [arXiv](https://arxiv.org/html/2605.12289v1)
- **Chen, Zhang, Zhu, *Efficient sequential decision making with large language models*, EMNLP 2024** (not read; known only from its description in 2604.14961): "using online model selection to dynamically balance between LLM-powered policies and classical contextual bandit algorithms". This is another earlier form of learned reliance on an LLM. **Read and cite it** — [described in arXiv 2604.14961](https://arxiv.org/abs/2604.14961)

### Inferences

| Claim | Verdict | Safe wording |
|---|---|---|
| Rules + episodic memory beat each alone | **Not new** (ExpeL, RPMS) | "As in ExpeL and RPMS, combining both did best; we test it with lying senders and a changing world." |
| An LLM turns experience into rules | **Not new** | "Following ExpeL and AutoManual, an LLM writes the rules." |
| An agent learns how far to trust its LLM | **Not new as an idea** | "Earlier work adjusts reliance on an LLM by its measured error, by its uncertainty, or implicitly through reward. We learn one explicit weight on its rules." |
| Reliability of a source learned from outcomes, wrong source, drift | **Not new** (PRECEPT) | "PRECEPT learns reliability per source type and tests a wrong source and drift separately. We test individual lying senders and change together." |
| Reliability of a stored experience inside a retrieval score | **Not new** (AEB, equal fixed weights) | "AEB uses reliability as one of nine equally weighted factors; our weight is learned." |
| LLM rule = ONE added term in the attention score over single memories, weight learned from outcomes | **Not found** | "To our knowledge, no earlier work adds an LLM-written rule as one term of the attention score over single episodic memories with a weight learned from the agent's outcomes." |
| That term against memory only and rules only, with liars AND change together | **Not found** | "We did not find this comparison in the papers we read." |

- Never write "the first agent that learns how much to trust an LLM".

### Gaps
- TrustFlow's method is unknown. It is the largest open risk to the sixth claim.
- "Not found" rests on this list of papers plus a few searches, not on a systematic review.

## 2. Does any of them give a curve of benefit against the LLM's error rate (simulated or measured)? What does it show?

### Takeaway
Yes, two do: 2604.02527 (bandits, clean curve) and 2609.29548 (small pilot). "First curve of benefit against LLM error" is therefore false. Both show harm when advice is often wrong; the first also shows that random errors are far milder than reversed ones.

### Cited Findings

**2604.02527** — *Jump Start or False Start? A Theoretical and Empirical Evaluation of LLM-initialized Bandits*, Adam Bayley, Xiaodan Zhu, Raquel Aoki, Yanshuai Cao, Kevin H. Wilson; arXiv, 2 April 2026.
- Real LLM answers pre-train a bandit; a share of them is then corrupted. Reduction in regret against no LLM, vaccine data, GPT-4o, 10,000 examples, 10 seeds (Table 1; positive = the LLM helps) — [arXiv](https://arxiv.org/abs/2604.02527):

| Answers flipped | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% |
|---|---|---|---|---|---|---|---|---|
| Change in regret, % | +11.52 | +10.41 | +9.46 | +7.49 | +2.98 | -7.78 | -21.52 | -32.37 |

- **Random** replacement: "at worst comparable to cold-start and often remains slightly better" on the vaccine data (Sec. 5.2) — [arXiv](https://arxiv.org/abs/2604.02527)
- The 30-50% limits hold for the vaccine data only. On the immigration data GPT-4o goes from +0.45 to -2.06 already at 30% flips (Table 2, 10,000 examples; the intervals are wide) — [arXiv](https://arxiv.org/abs/2604.02527)
- Travel data with Qwen 3: worse than no LLM with **no** added errors, -2.52 ± 2.56 (Table 2) — [arXiv](https://arxiv.org/abs/2604.02527)
- Stated limit: added errors are independent, whereas "empirical LLM errors exhibit heteroskedastic and context-correlated structure" (Sec. 7) — [arXiv](https://arxiv.org/abs/2604.02527)
- Here nothing learns how far to trust the LLM — [arXiv](https://arxiv.org/abs/2604.02527)

**2609.29548** — *When Is Language-Model Advice Worth Buying? A Matched-Budget Study of Predictive Gating in Reinforcement Learning*, Ibne Farabi Shihab, Md Najmus Swaqeeb, Abu Sa-Adat Mohamed Moon-Im Al Ahsan, Joyanta Jyoti Mondal; arXiv v2, 16 October 2026.
- Simulated adviser in a 9x9 grid, 5 seeds; never asking gives 0.182 (App. G.2, Tables 24, 26 and 27) — [arXiv v2](https://arxiv.org/abs/2609.29548v2):

| Adviser reliability | 1.0 | 0.75 | 0.5 | 0.25 | 0.0 |
|---|---|---|---|---|---|
| Return, advice not checked | 0.85 | 0.52 | 0.19 | **-0.15** | 0.18 |
| Return, advice checked against own values | 0.850 | 0.850 | 0.186 | 0.514 | 0.182 |

- The authors warn that these five-seed means are "not used for significance claims" (App. G). So the shape is a hint, not proof — [arXiv v2](https://arxiv.org/abs/2609.29548v2)
- With a **real** Qwen2.5-1.5B adviser and 0-100% corrupted answers, the check cut use of corrupted advice from 100% to about 47% (at 50% corruption, tolerance 0.25). No setting gave a significant gain in return (Table 10, Sec. 6.4) — [arXiv v2](https://arxiv.org/abs/2609.29548v2)

**Partial evidence**
- 2510.08779 has two quality points only: LLM hints (73% right in 30 hand-checked cases) and perfect hints (Table 2) — [arXiv](https://arxiv.org/abs/2510.08779)
- PRECEPT and AEB have no such curve. MIRA only swaps the LLM late in training: performance "remains stable under degraded guidance, though convergence slows and final return drops slightly" (Sec. 4.2) — [arXiv](https://arxiv.org/abs/2602.17930)
- The first author of 2510.08779 also published raw logs of a negotiation game. Recomputed here over 5 seeds, late training return: no hints 10.33 ± 0.62, random hints 9.67 ± 0.87, expert hints 9.58 ± 0.98 [R, own calculation] — [repo](https://github.com/Vab-jain/master-thesis-codebase). Expert hints did not help there, so it cannot show that bad hints are ignored.

### Inferences
- **Safe wording:** "Earlier work measured how corrupted LLM answers affect a warm-started bandit and, in a small pilot, an RL agent that buys advice. We measure it for rules that an LLM writes from single memories, against memory only and rules only."
- Our errors are independent and random, which is the mild case in 2604.02527. A test with systematic errors (for example, one property always reversed) is needed before claiming robustness.
- "Falls back to the level without the LLM" should be stated with its limit: "when errors are independent and simulated".

### Gaps
- No paper read plots benefit against the **measured** error rate of real LLM-written rules.

## 3. Do any of them report that small LLMs hurt when their advice is followed directly?

### Takeaway
Yes. 2609.29548 shows it cleanly, but for 7B as well as 1.5B, so size is not the cause that was shown. "Following a small LLM's advice at every step was worse than no advice" is safe; "small LLMs hurt, large ones do not" is not.

### Cited Findings
- **2609.29548, BabyAI, real advice, 20 seeds** (Tables 5 and 8): always asking against never asking on GoToObj **-0.037** (1.5B) and **-0.036** (7B); on GoToLocal **-0.069** and **-0.062**. All four are marked significant — [arXiv v2](https://arxiv.org/abs/2609.29548v2)
- A separate 10-seed run with 1.5B (Table 12): 0.071 when asking almost always against 0.188 never asking. "frequent non-optimal 1.5B advice overrides the improving fallback" (App. F.9) — [arXiv v2](https://arxiv.org/abs/2609.29548v2)
- Its gate gains 0.029 ± 0.016 (1.5B) and 0.030 ± 0.015 (7B) over no advice with over 97% fewer calls. It does **not** beat simply asking early (abstract, Sec. 6.2) — [arXiv v2](https://arxiv.org/abs/2609.29548v2)
- **2604.02226** — *When to ASK: Uncertainty-Gated Language Assistance for Reinforcement Learning*, Juarez Monteiro, Nathan Gavenski, Gianlucca Zuin, Adriano Veloso; arXiv, 2 April 2026. FrozenLake with Qwen models from 0.5B to 72B: with the LLM **alone** in control, test scores are "near zero across all model sizes" (Sec. IV-A) — [arXiv](https://arxiv.org/abs/2604.02226)
- Same paper, PPO helped by the LLM only when unsure (Table I): 8x8 map PPO 0.79 ± 0.41, with 3B 0.71 ± 0.46, with 72B 0.79. The gap is much smaller than the spread — [arXiv](https://arxiv.org/abs/2604.02226)
- On smaller maps than trained on (4x4), PPO scores 0; with 32B or 72B 0.95 ± 0.22, with 1.5B 0.37, with 3B and 7B 0.00, with 14B 0.07 (Table I). So the order is not simply by size — [arXiv](https://arxiv.org/abs/2604.02226)
- **ExpeL**, insights written by GPT-3.5 instead of GPT-4: 32.0 vs 39.0% on HotpotQA; ReAct without insights 28.0% (Table 3). Weaker, but no harm — [arXiv](https://arxiv.org/abs/2308.10144)
- **AutoManual** "heavily relies on the capabilities of GPT-4-turbo to generate reliable rules" (App. A) — [arXiv](https://arxiv.org/abs/2405.16247)
- **AEC**, 7B instead of 32B: 0.79 vs 0.84, 0.43 vs 0.45, 0.13 vs 0.23 (Table 3). Weaker, but no collapse — [arXiv](https://arxiv.org/abs/2506.01442)
- **RPMS**: the 8B model gains most from rules, +23.9 points against +11.9 for Claude Sonnet 4.5 (Table 1). Those rules were written by people — [arXiv](https://arxiv.org/abs/2603.17831)

### Inferences
- **Safe wording:** "In BabyAI, following a 1.5B or 7B model at every step gave lower return than no advice (Shihab et al., 2026)."
- This supports our reason for not letting the LLM act. It concerns **actions**, not rules, so it does not prove that small LLMs write bad rules.

### Gaps
- No paper read measures how often a small LLM's **rules** are wrong and then follows them directly in an RL agent. This is an open niche, if real small models are used.

## 4. How do they handle rules that turn out wrong?

### Takeaway
Three ways: an LLM edits or deletes the rule (ExpeL, AutoManual), a counter lowers and removes it (PRECEPT), or its allowed influence is lowered (AEB). None reduces a learned weight inside a memory score.

### Cited Findings
- **PRECEPT**: a rule's confidence halves at each failure and rises by 0.25 at each success; after 2 failures in a row it is deleted (Table 6, Algorithm 2). Until then it hurts: "previously correct rules are now confidently wrong" (Sec. 7.8.2) — [arXiv](https://arxiv.org/abs/2603.09641)
- **AEB**: contradicting evidence narrows a rule's scope, lowers its reliability, or caps it at "advise" (App. A.4, Tables 10-11) — [arXiv](https://arxiv.org/abs/2612.33228)
- **ExpeL**: a new insight starts at 2; the LLM's up-vote or edit adds 1, its down-vote takes 1; at 0 it is removed (Sec. 4.2). The vote is the LLM's opinion, not the rule's success rate — [arXiv](https://arxiv.org/abs/2308.10144)
- **AutoManual**: after an error the LLM decides whether the rules or the agent were at fault; with this step 97.4%, without 93.8% (Sec. 4.2). Learning rules offline, where the environment cannot test them, gives 90.7% (Table 4) — [arXiv](https://arxiv.org/abs/2405.16247)
- **RPMS**: no repair. "incomplete or incorrect rules will cause the agent to systematically generate invalid actions", because rules always win (Ethical Considerations) — [arXiv](https://arxiv.org/abs/2603.17831)
- **MIRA**: low-confidence LLM output is dropped, unused nodes are removed, the influence decays. Misleading LLM output at the start "can slow convergence or increase the need for online queries" (App. H) — [arXiv](https://arxiv.org/abs/2602.17930)
- **2411.14457**: lower share when the LLM is unsure. On wrong advice its uncertainty passed 50% in 80% of cases (Table 2), so confident mistakes still get through — [arXiv](https://arxiv.org/abs/2411.14457)
- **2609.29548**: checking advice before use also "rejects" good advice: about a third of it at 50% corruption (Sec. 6.4) — [arXiv v2](https://arxiv.org/abs/2609.29548v2)
- **2504.03185, 2510.08779, AEC, 2604.02527**: no explicit repair in the parts read.

**A direct warning for "one rule from one memory"**
- **AEB**: "Extracting experiences directly from a single execution trajectory to serve as persistent guidance across diverse tasks risks overfitting to task-specific patterns" (Sec. 4.3) — [arXiv](https://arxiv.org/abs/2612.33228)
- **2610.33029** — *Lessons from Luck: Do LLM-Written Lessons Carry Chance into an Agent's Next Decision?*, Kazuki Nakayashiki; arXiv, 12 October 2026. 256 synthetic worlds, 11 models. After a **chance** failure of the better tool, agents holding the LLM's lesson chose the worse tool in 11.6% of next runs, against 0.4% with an irrelevant note (Table 2) — [arXiv](https://arxiv.org/abs/2610.33029)
- Same paper: 6 of 11 models show it clearly. After a **lucky success** of the worse tool no such effect was found (+0.002). Better writing instructions cut 11.6% to 7.5% or 3.1% (Sec. 5) — [arXiv](https://arxiv.org/abs/2610.33029)
- Limit: one lesson, read once; no learning over time (Sec. 7) — [arXiv](https://arxiv.org/abs/2610.33029)

### Inferences
- **Safe wording:** "In our agent a wrong rule changes one term of the score; the memory behind it is kept. In PRECEPT and ExpeL a rule that keeps failing is deleted; in AEB its influence is capped."
- Do not write "all earlier systems only keep or delete rules": AEB weakens them.
- Known cost to report: a learned trust can silence a **useful** LLM (2604.14961, 33 against 26). Show learned weight against a fixed weight when the LLM is good.

### Gaps
- In the parts read, no paper reports how often its LLM-written rules are wrong.

## Corrections to version 1 of these notes

| Version 1 | Now |
|---|---|
| AEB: "83.8 or 81.6, check" | two different experiments (Tables 5 and 6) |
| AEB: only a record that limits influence | its reliability is also a factor in the retrieval score, with equal fixed weights |
| AEB: whether evidence lowers influence "not visible" | yes, it does (App. A.4) |
| PRECEPT: "wrong sources with drift" | tested separately, never together |
| PRECEPT: "one source type" | two source types compete |
| Calibration gate: harm on Mushroom | the gate was not run on Mushroom |
| RPMS: rules + memory beat rules alone | higher score, but not significant in the paper's own test (p = 0.783, weaker version) |
| 2609.29548: versions 1 and 2 give different numbers for never asking | no: two separate runs (20 seeds: 0.093; 10 seeds: 0.188) |
| 2609.29548: table without the check not seen | now included; worst value -0.15 |
| 2609.29548: shown only for 1.5B | 7B also hurts |
| 2604.02527: 30 / 40 / 50% limits | vaccine data only |
| 2411.14457: 2977.79 and 4240.22 unconfirmed | both confirmed (Table 1); gain over the uncalibrated LLM is only about 2% |
| 2504.03185: compare with baselines "not visible" | fewer violations than both baselines |
| 2510.08779: agent learns to ignore bad hints | claimed, not tested, in the main text |

## What to do before submission
1. Find TrustFlow's full text (NeurIPS 2026). Then read MemRL, CoEvo-Mem and Chen et al. (EMNLP 2024).
2. Cite 2604.14961, 2612.33228, 2603.09641, 2609.29548, 2604.02527, 2610.33029 and 2604.02226.
3. Experiments a reviewer will ask for: systematic rule errors; fixed against learned weight; an LLM that turns bad after the weight is learned; real small LLMs writing the rules, with their error rate measured.

## Added later: Chen, Zhang & Zhu 2024 (2406.12125v2) - PARTLY READ (abstract, Sections 1-3.2)
- *Efficient Sequential Decision Making with Large Language Models*. Online model selection balances contextual-bandit algorithms and policies built from an LLM. Two ways to set the share of the LLM: fixed decay, or learned from the losses (log-barrier OMD / CORRAL update, Sec. 3.2.2) - [arXiv](https://arxiv.org/abs/2406.12125)
- AmazonCat-13K: 0.336 against 0.054 average reward for the baselines; the LLM is called in 1.5% of the steps (Sec. 1) - [arXiv](https://arxiv.org/abs/2406.12125)
- For us: "learning from outcomes how much to rely on an LLM" exists since 2024, as a choice between policies. No memories, no rules, no liars.
