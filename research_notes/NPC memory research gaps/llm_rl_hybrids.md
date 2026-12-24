# Hybrids of reinforcement learning, episodic memory and LLM-written rules or advice (2022 - Dec 2026)

**How to read the source marks** (compiled 2026-12-24)
- **[search summary only]**: arXiv, ACL Anthology, OpenReview, NeurIPS, IJCAI, SSRN were all blocked from this session. The entry comes from search listings and extracted snippets. Bibliographic data and abstract-level claims are usually safe; every number needs one look at the PDF before it goes into the paper.
- **[read repo]**: the authors' public GitHub repository (README, result tables, code) was opened directly. **[read thesis]**: same, for a thesis PDF. These numbers were read by me from the authors' own files. They may differ slightly from the final paper.
- **[secondary]**: number seen only on a third-party summary page. Do not cite without checking.
- **[unverified]**: could not be confirmed.
- No arXiv page was read. No entry is marked [read page].

**"Ours", for the comparisons** (from `paper/body_method.tex`, `conclusion/level_12/paper.md`): attention score over single memories (similarity, time, surprise, sender trust) + `w_mean * 1[rule covers tile] * rule trust`; all weights learned from outcomes; the LLM reads one memory and writes one condition. Changing village, 2 liars of 5 NPCs: hybrid 82.8%, memory only 71.9%, rules only 77.0%, perfect knowledge 87.8%. With 50% wrong rule-tile matches: hybrid 71.5% vs memory 71.9%, rules only 52.7%, learned LLM weight 5.1 -> 0.1. **Caveat that limits every comparison below: "the LLM" is Claude with answers pre-written, not blind, correct by construction; the errors are simulated and independent.** Most prior work below ran real LLMs.

## Q1. How do the named closest works function, and how close are they to ours?

### Takeaway
PRECEPT and RPMS are the closest (rules + episodic memory + conflict handling), but in both the actor is an LLM, and rules enter by exact match or fixed priority, not as a learned term in an attention score. MemRL, MIRA and WALL-E were not on the list and should be cited: they are as close as several that were.

### Quick comparison
"No*" = not seen in the available summaries; not proven absent.

| Work | Who acts | LLM writes rules/lessons | Episodic memory kept beside rules | Weight of rule vs memory learned from outcomes | Lying senders | World changes | Bad-LLM test with no-LLM baseline |
|---|---|---|---|---|---|---|---|
| **Ours** | tabular RL + memory shield | yes, from ONE memory | yes | **yes** | yes | yes | yes (simulated errors) |
| PRECEPT | LLM agent | yes | yes | no: exact match + Beta reliability per *source* + delete after 2 failures | no* (conflicting static KB) | yes | no* |
| RPMS | LLM planner | rules retrieved; origin not seen | yes | no: rules-first, fixed | no* | no* | no* |
| Agentic Episodic Control | episodic RL + LLM | no, writes state abstractions | yes | no* | no* | distribution shift | no* |
| Rule-Bottleneck RL | LLM, rule chosen by RL attention | yes, candidate rules each step | no* | learns *which rule*, not rule vs memory | no* | no* | no* |
| TrustFlow | RL policy | no, rankings | no* | trust calibrated by learning progress | no* | no* | no* |
| Memento 2 | LLM | reflections | yes | theory | no* | no* | no* |
| MIRA | PPO | no, subgoals/trajectories in memory graph | yes (graph) | utility term decays as policy improves | no* | no* | swaps LLM late in training |
| MemRL | frozen LLM | experience summaries | yes, Q-values per memory | learns utility of memories, not of an LLM reader | no* | no* | no* |
| ExpeL | LLM | yes | yes, both | no, both put in the prompt | no | no | no |
| AutoManual / Reflexion / WALL-E | LLM | yes | partly | no | no | WALL-E: counter-commonsense world | no* |

### Cited Findings

**PRECEPT** — *PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories. A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution*. Arash Shahmansoori, arXiv 2603.09641, 10 Mar 2026, 50 pp. No peer-reviewed venue seen. [paper: search summary only] [repo, commit 838ce78: read repo]
- Method: (1) deterministic exact-match rule retrieval over structured condition keys, (2) conflict-aware memory with Bayesian source reliability and threshold-based rule invalidation, (3) COMPASS, an outer loop that evolves prompts — [arXiv](https://arxiv.org/abs/2603.09641)
- It "learns rule/precept associations from execution outcomes over this provided symbolic vocabulary; it does not discover arbitrary new symbolic tokens from raw unstructured text" (paper's own limitation, via snippet) — [arXiv HTML](https://arxiv.org/html/2603.09641)
- Code: a rule is deleted after 2 consecutive failures (`UNLEARN_FAILURE_THRESHOLD = 2`), its confidence is halved at each failure and reset on success — [repo, precept_mcp_server.py](https://github.com/arash-shahmansoori/precept-framework)
- Code: source reliability uses Beta priors static(5,5), dynamic(5,3), episodic(3,3), updated by success/failure, with Thompson sampling to re-test static knowledge — [repo, conflict_resolution.py](https://github.com/arash-shahmansoori/precept-framework); same priors in [arXiv HTML](https://arxiv.org/html/2603.09641)
- Environments: logistics, booking, integration tasks (LLM tool-use; default GPT-4o badge in README) — [repo](https://github.com/arash-shahmansoori/precept-framework)
- First-try success, mean +/- 95% CI, PRECEPT / Full Reflexion / ExpeL: booking 94.1+/-4.9 / 51.8+/-14.0 / 90.0+/-6.9; integration 80.0+/-12.3 / 36.7+/-7.5 / 43.3+/-8.3; logistics 95.0+/-5.0 / 57.5+/-14.7 / 90.0+/-9.2 — [repo, table1](https://github.com/arash-shahmansoori/precept-framework). The mean gap to Full Reflexion is 41.1 points, matching the abstract's "+41.1pp" — [arXiv](https://arxiv.org/abs/2603.09641)
- Unseen rule combinations (n-way), PRECEPT / FR / ExpeL: logistics 2-way 100.0 / 57.3 / 47.7; 3-way 78.0 / 43.0 / 40.0; integration 2-way 41.7+/-33.4 / 18.1 / 11.2; 3-way 49.0+/-25.7 / 17.0 / 25.0 — [repo, exp6](https://github.com/arash-shahmansoori/precept-framework)
- **Drift** (rule mapping changes between train and test, 10 seeds), first-try success at encounter 1 -> 4: logistics PRECEPT 28.3 -> 83.3 (this is the abstract's "+55.0pp drift recovery"), ExpeL 35.7 -> 77.1, FR 40.0 -> 43.8. **At encounter 4 PRECEPT vs ExpeL is not significant (p = 0.76).** Integration: PRECEPT 37.5 -> 60.7, ExpeL 7.0 -> 29.7 (p = 0.0058 at encounter 4), FR 11.5 -> 19.8 — [repo, exp7 20260215 runs, named as the paper's drift source in the manifest](https://github.com/arash-shahmansoori/precept-framework)
- **Conflicting static knowledge**: first-try success falls slightly when the static knowledge base is on: logistics 92.5+/-7.5 with vs 97.5+/-2.5 without; integration 80.0+/-9.4 with vs 85.0+/-8.8 without — [repo, exp2](https://github.com/arash-shahmansoori/precept-framework)
- *What it does not do compared to ours*: no attention over raw episodes in which a rule is one weighted term; reliability belongs to whole source types (static, dynamic, episodic), not to individual senders or to the LLM reader; no lying peers; no corrupted-LLM test seen; rules match exact keys instead of a property of an unseen object; the actor is an LLM, so it cannot run without one.

**RPMS** — *RPMS: Enhancing LLM-Based Embodied Planning through Rule-Augmented Memory Synergy*. Zhenhang Yuan, Shenghai Yuan, Lihua Xie (NTU), arXiv 2603.17831, 18 Mar 2026. No venue seen. [search summary only]
- Method: structured rule retrieval for feasible actions; a lightweight belief state gates which episodic memories apply; rules-first arbitration on conflict — [arXiv](https://arxiv.org/abs/2603.17831)
- ALFWorld, 134 unseen tasks, single trial: 59.7% with Llama 3.1 8B (+23.9 points over baseline; rules alone +14.9), 98.5% with Claude Sonnet 4.5 — [arXiv](https://arxiv.org/abs/2603.17831)
- ScienceWorld with GPT-4: mean score 54.0 vs ReAct 44.9 — [arXiv](https://arxiv.org/abs/2603.17831)
- 2x2 ablation (baseline, rules only, memory only, both). Episodic memory without grounding *hurts* some task types and becomes a stable gain once filtered by state and constrained by rules. Both minus memory-only is stable at about 13-14 points. Removing the state filter costs 3.7 points (memory only) and 6.0 (full) — [arXiv HTML](https://arxiv.org/html/2603.17831)
- *Not compared to ours*: priority of rules is fixed, never learned; no unreliable senders, no changing world, no bad-LLM test seen; the planner is an LLM. **Overlap to concede: the "rules + memory beats each alone" 2x2 design and finding already exist here.**

**Agentic Episodic Control (AEC)** — Xidong Yang, Wenhao Li, Junjie Sheng, Yun Hua, Haosheng Chen, Chuyun Shen, Xiangfeng Wang. Findings of ACL 2026, pp. 13355-13370; arXiv 2506.01442. [paper: search summary only] [repo b9a06d6: read repo]
- Method: LLM semantic augmenter turns observations into language abstractions that index an episodic value memory; a World-Graph working memory; a critical-state recognizer decides *when* to recall — [ACL](https://aclanthology.org/2026.findings-acl.654/), [repo](https://github.com/Xidong-Yang/Agentic_Episodic_Control)
- In code the critical-state decision is itself an LLM call; epsilon-greedy exploration; embeddings all-MiniLM-L6-v2 (the same encoder as ours); example LLM Qwen2.5-32B-Instruct — [repo](https://github.com/Xidong-Yang/Agentic_Episodic_Control)
- Five BabyAI-Text environments: 2-6x higher data efficiency than baselines; only method above 90% on UnlockLocal — [ACL](https://aclanthology.org/2026.findings-acl.654/). 0.95 on UnlockLocal vs below 0.15 for baselines (DRRN, EM-DRRN, NECSA-DRRN, GLAM) [secondary] — [review](https://www.themoonlight.io/en/review/agentic-episodic-control)
- *Not compared to ours*: the LLM describes states, it does not write a rule from a remembered failure; no learned weight on the LLM channel seen; no senders, no trust, no corrupted LLM. It has a real RL loop with a real LLM, which we do not.

**ExpeL** — *ExpeL: LLM Agents Are Experiential Learners*. Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, Gao Huang. AAAI 2024; arXiv 2308.10144. [search summary only]
- Method: collect successes and failures, let an LLM extract and edit natural-language insights, then at test time put insights AND similar past successes into the prompt — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/download/29936/31635)
- HotpotQA 39.0+/-1.7 vs ReAct 28.0+/-1.4; ALFWorld 59.0+/-0.3 vs ReAct 40.0+/-0.3; WebShop mean reward 0.701 vs 0.665 — [arXiv](https://arxiv.org/pdf/2308.10144v3)
- Insights only / retrieval only / both: HotpotQA 36 / 31 / 39, ALFWorld 50 / 55 / 59, WebShop 37 / 38 / 41 [secondary] — [alphaXiv listing](https://www.alphaxiv.org/abs/2308.10144)
- LLM-written insights beat hand-written ones on HotpotQA (39.0 vs 32.0+/-1.1) — [arXiv](https://arxiv.org/pdf/2308.10144v3)
- *Not compared to ours*: mix of insights and memories is left to the prompt; no trust, no liars, no drift, no small RL agent. **It already showed in 2023 that rules + memory beat each alone.**

**AutoManual** — *AutoManual: Constructing Instruction Manuals by LLM Agents via Interactive Environmental Learning*. Minghao Chen, Yihang Li, Yanting Yang et al. (full list in `paper/refs.bib`). NeurIPS 2024; arXiv 2405.16247. [paper: search summary only] [repo: read repo]
- Method: Planner writes code plans, Builder adds and edits typed rules online, Formulator compiles a manual; case-conditioned prompting against hallucinated rules — [repo](https://github.com/minghchen/automanual)
- ALFWorld 97.4% (GPT-4-turbo) and 86.2% (GPT-3.5-turbo); MiniWoB++ 98.3% / 92.7%; WebArena Reddit 65.1% (GPT-4-turbo), from one demonstration — [repo](https://github.com/minghchen/automanual)
- With GPT-4-turbo, Reflexion 85.9% and ExpeL 79.2% on ALFWorld [secondary] — [alphaXiv listing](https://www.alphaxiv.org/abs/2405.16247)
- *Not compared to ours*: rules are used as text by an LLM; no episodic recall beside the rules with a learned weight; no unreliable sources.

**Reflexion** — *Reflexion: Language Agents with Verbal Reinforcement Learning*. Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao (as in `paper/refs.bib`). NeurIPS 2023. [search summary only, mostly secondary pages]
- After a failure the LLM writes a reflection, kept in a buffer of 1-3 items for the next try. ALFWorld 130 of 134 tasks after 12 trials (+22 points over ReAct); HumanEval 91.0% — [paper notes](https://github.com/jjakimoto/research-issues/issues/1871) [secondary]
- Reported weakness: no improvement on WebShop, no guarantee that a reflection is right — [paper notes](https://docs.aiwg.io/pages/references--REF-021-reflexion-verbal-reinforcement.html) [secondary]
- *Not compared to ours*: reflections are reused without being tested; same-task retries; no trust, no learned weight.

**Rule-Bottleneck RL (RBRL)** — *Rule-Bottleneck Reinforcement Learning: Joint Explanation and Decision Optimization for Resource Allocation with Language Agents*. Mauricio Tec, Guojun Xiong, Haichuan Wang, Francesca Dominici, Milind Tambe. arXiv 2502.10732, Feb 2025. Later version: *Rule-Bottleneck RL: Learning to Decide and Explain for Sequential Resource Allocation via LLM Agents in Public Health*, [IJCAI 2026](https://ijcai.org/proceedings/2026/835). [search summary only]
- Method: the LLM proposes candidate rules at each step; an **attention-based RL policy** (state as key, rule embeddings as queries) picks one; the LLM acts on it. Reward = environment + an LLM-judge "rule reward" — [arXiv](https://arxiv.org/pdf/2502.10732)
- Heat-alert environment: DDT gets a higher mean reward than RBRL but with much higher variance — [IJCAI version](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/3/796/files/2026/05/Rule_bottleneck_RL_Language_Agents__IJCAI2026___CR_-3.pdf). "Competitive with deep RL" is the abstract's wording — [arXiv](https://arxiv.org/pdf/2502.10732). No table values recovered.
- *Not compared to ours*: attention selects among rules; it does not weigh a rule against individual memories. Rules come from the current state and prior knowledge, not from a remembered failure. No sender trust, no no-LLM fallback. **We cannot claim to be first to put LLM-written rules into a learned attention.**

**TrustFlow** — *TrustFlow: Adaptive Trust Calibration for Language Model Guided Reinforcement Learning*. Hao Chen, Zhiwei Xu, Hu Fu, Yuelin Ma, Hangyu Mao, Yiqun Chen, Bin Zhang, Guoliang Fan. NeurIPS 2026 poster. [search summary only, abstract only]
- Method: sparse LLM rankings become a preference representation; trust between LLM guidance and exploration is calibrated by the agent's learning progress and modulates optimisation; ends in an LLM-free policy — [NeurIPS poster page](https://neurips.cc/virtual/2026/poster/149919); authors and abstract — [listing](https://paperswithcode.co/paper/128060)
- No environments, numbers or bad-LLM experiment were visible.
- *Not compared to ours*: no episodic memory and no written rules visible; trust follows the agent's competence rather than (as far as the abstract says) measured correctness of the LLM. **Highest-priority full read: it is the newest and the closest in wording to "learns how much to trust the LLM".**

**Memento 2** — *Memento 2: Learning by Stateful Reflective Memory* (v1 title: *Memento-II*). Jun Wang, arXiv 2512.22716, Dec 2025. [search summary only]
- Theory: a Stateful Reflective Decision Process; writing to episodic memory = policy evaluation, reading = policy improvement; retrieval joined to (soft / entropy-regularised) policy iteration; policy approaches the optimum as memory covers the state space; no LLM fine-tuning — [v3](https://arxiv.org/html/2512.22716v3), [v1](https://arxiv.org/html/2512.22716v1)
- No experiments appeared in any search result.
- *Not compared to ours*: no separate rule term, no wrong memories from liars, no learned LLM weight. Useful to cite as theory for "recall as learning".

**Close works missing from our list**
- **MIRA** — *MIRA: Memory-Integrated Reinforcement Learning Agent with Limited LLM Guidance*. Narjes Nourzad, Carlee Joe-Wong. [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007403); [arXiv 2602.17930](https://arxiv.org/abs/2602.17930v1). A memory graph of the agent's own high-return segments and LLM subgoals gives a utility term that shapes PPO's advantage and decays once the policy passes the LLM prior. Comparable to LLM4Teach with about 95% fewer queries — [project page](https://narjesno.github.io/MIRA/). Robustness check: late in training GPT-o4-mini is swapped for Gemini Pro with screening off in Distracted DoorKey; performance stays stable — [arXiv HTML](https://arxiv.org/html/2602.17930v1). Not compared to ours: no written rules, no senders; its "bad LLM" test starts after the policy has matured, so it does not test a bad LLM from the start. [search summary only]
- **MemRL** — *MemRL: Self-Evolving Agents via Runtime Reinforcement Learning on Episodic Memory*. Shengtao Zhang et al. [arXiv 2601.03192](https://arxiv.org/pdf/2601.03192). Frozen LLM; each memory is an intent-experience-utility triplet; utilities updated from outcomes and used in two-phase retrieval. Benchmarks HLE, BigCodeBench, ALFWorld, Lifelong Agent Bench. Learns what a *memory* is worth, not how much a *reader* is worth. [search summary only]
- **REMEMBERER** — *Large Language Models Are Semi-Parametric Reinforcement Learning Agents*. Danyang Zhang et al. [first author surname unverified], [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/file/f6b22ac37beb5da61efd4882082c9ecd-Paper-Conference.pdf). Earlier ancestor: RL updates an external experience memory of a fixed LLM; WebShop, WikiHow. [search summary only]
- **WALL-E** — *WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents*, first author Zhou, [arXiv 2410.07484](https://arxiv.org/abs/2410.07484); extended as *World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents*, [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/119191), arXiv 2504.15785. The LLM writes rules from transitions where its own prediction was wrong, translates them to code and prunes them. 98% on ALFWorld after 4 iterations; on Mars (counter-commonsense Crafter) beats baselines by 16.1-51.6% success and at least 61.7% in score — [arXiv 2504.15785](https://arxiv.org/pdf/2504.15785). RL-free; no episodic term beside the rules, no unreliable senders. **Strongest prior result for "rules learned from failure in a world that contradicts common sense".** [search summary only]

### Inferences
- "Rules plus memory beats either alone" is not new (ExpeL 2023, RPMS 2026). What we did not find elsewhere is the combination: rule written from a single failure memory + rule as one learned term inside attention over memories + individual lying senders + drift + equivalence to memory-only when the reader is noise.
- PRECEPT's own data suggest that under drift the structured rules mainly beat Reflexion; the final edge over ExpeL holds in one of two domains. A fair related-work sentence can say so, citing the repository.

### Gaps
- Table values for RBRL, TrustFlow, MIRA, AEC and Memento 2 could not be opened.
- Origin of RPMS's rules (manual or learned) is unknown; matters for how we describe it.
- "No*" cells must be checked in the PDFs before writing "none of them does X".

## Q2. Which works learn how much to rely on an LLM, and does any show a fall back to the no-LLM level?

### Takeaway
Several learn or schedule reliance on an LLM. I found **no** RL paper that reports, with numbers, a deliberately corrupted LLM landing at the no-LLM level. The nearest evidence points both ways: a poisoned LLM made a PPO agent *worse* than no LLM, and corrupted LLM priors made bandits worse than cold start; an adaptive (non-LLM) warm-start bandit did match cold start.

### Cited Findings

| Work | How reliance is set | Numbers seen | Bad-advice result |
|---|---|---|---|
| Jain & Grossmann 2025 | PPO reads hints as input | PickupLoc 29.5 vs 17.2 | "learns to discount" claimed; no corrupted-LLM number |
| Shoaeinaeini & Harrison 2024 | LLM entropy (MC dropout) | AUC 4240 vs 2978 | flags 80% of wrong advice; no fallback number |
| Asmar & Kochenderfer 2025 | Bayesian belief over adviser quality | none recovered | adviser quality varies, includes random (lambda = 0) |
| When2Ask 2024 | RL decides when to ask | 100% SimpleDoorKey | none seen |
| LLM4Teach 2024 | fixed schedule | see below | none seen |
| Untrusted Guidance | rule-based safety module | 20.4 -> -16.3 -> 17.3 | **worse than no LLM** when poisoned |
| LLM-initialised bandits 2026 | none (prior) | ok to ~30% corruption | **worse than cold start** at >= 50% |
| Oetomo et al. 2021/23 | adaptive prior (not LLM) | qualitative | **matches cold start** with wrong prior |

- **2510.08779** — *Guiding Exploration in Reinforcement Learning Through LLM-Augmented Observations*. Vaibhav Jain, Gerrit Grossmann, Oct 2025. LLM action hints are added to the observation with an availability flag; PPO learns when to follow them — [arXiv](https://arxiv.org/abs/2510.08779) [search summary only]. From the matching master's thesis (Llama3-70B, hint every 5 steps), final win rate Baseline / LLM hints / perfect hints every 5 steps: GoToObj 100 / 100 / 100; OpenDoor 74.2 / 75.0 / 96.4; PickupLoc 17.2 / 29.5 / 42.1. Frames to 50% on GoToObj 1.08M vs 120K (9x) — [thesis PDF in repo](https://github.com/Vab-jain/master-thesis-codebase) [read thesis]
  - The thesis claims agents "learn to discount suboptimal hints". The only control with bad hints I found is *random* hints in Deal-or-No-Deal, shown as curves without numbers; there even LLM and expert hints gave limited gains — [thesis, Fig. 5.8-5.9](https://github.com/Vab-jain/master-thesis-codebase) [read thesis]
  - Gap to ours: no memory, no rules, no sender trust; robustness is claimed but not measured against a no-LLM level with a corrupted LLM.
- **2411.14457** — *Guiding Reinforcement Learning Using Uncertainty-Aware Large Language Models*. Maryam Shoaeinaeini, Brent Harrison, Nov 2024; IEEE TPS-ISA 2025, pp. 363-371 — [arXiv](https://arxiv.org/abs/2411.14457), [venue](https://scholars.uky.edu/en/publications/guiding-reinforcement-learning-using-uncertainty-aware-large-lang/). MC dropout over a fine-tuned BERT adviser; entropy sets the policy-shaping weight per state; Minigrid. Entropy-based weight AUC 4240.22 vs linear decay 2977.79 (a second search could not reconfirm these values); average entropy exceeds 50% in 80% of wrong-advice cases — [arXiv PDF](https://arxiv.org/pdf/2411.14457) [search summary only]. Gap: weight comes from the LLM's *own* uncertainty, not from outcomes; a confidently wrong LLM is not covered.
  - Follow-up with the same idea by another group: *Uncertainty-Aware LLM-Guided Policy Shaping for Sparse-Reward Reinforcement Learning* (ULPS), Ujjwal Bhatta, Utsabi Dangol, Sumaly Bajracharya, Rodrigue Rizk, KC Santosh, IEEE CAI 2026 — [arXiv 2606.06673](https://arxiv.org/abs/2606.06673) [search summary only]
- **2511.12378** — *Learning to Trust: Bayesian Adaptation to Varying Suggester Reliability in Sequential Decision Making*. Dylan M. Asmar, Mykel J. Kochenderfer, Nov 2025 (ICLR 2026 per a listing [unverified]) — [arXiv](https://arxiv.org/abs/2511.12378). **Not an LLM paper**: suggestions come from noisy policies. The agent holds a belief over the suggester's rationality lambda in {0,1,2,5,10}, which may switch with 5% probability per step; "ask" is an action; Tag and RockSample. A time-varying test includes a stretch with lambda = 0 (random advice) — [repo df534ca](https://github.com/dylan-asmar/learning_to_trust) [read repo]. A third-party review says recovery after reliability drops is mostly hedging under a diffuse belief — [Pith](https://pith.science/paper/2511.12378) [secondary]. Gap: needs a POMDP model; no language, no memory. **Closest in spirit to "learn trust online, also when it changes".**
  - Predecessor: *Collaborative Decision Making Using Action Suggestions*, same authors, NeurIPS 2022: "robust to suboptimal suggestions" (abstract) — [arXiv 2209.13160](https://arxiv.org/abs/2209.13160) [search summary only]
- **2306.03604 (When2Ask)** — *Enabling Intelligent Interactions between an Agent and an LLM: A Reinforcement Learning Approach*. RLC 2024 — [arXiv](https://arxiv.org/abs/2306.03604v7), [RLJ](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_161.pdf). A mediator policy learns when to ask the LLM planner (MiniGrid, Habitat); 100% on SimpleDoorKey with few queries [search summary only]. Gap: learns *when to pay for a query*, not how far to believe the answer.
- **LLM4Teach** — *Large Language Model as a Policy Teacher for Training Reinforcement Learning Agents*, [IJCAI 2024](https://ijcai.org/proceedings/2024/627). Imitation loss + RL loss. In code the imitation weight falls linearly from 10 to 0.1 by 0.005 per update for the first 3000 iterations: a schedule, not learned — [repo de73249, algos/ppo.py](https://github.com/ZJLAB-AMMI/LLM4Teach) [read repo]. LavaDoorKey: LLM alone 54.6%, student 90.9% [secondary] — [review](https://liner.com/review/large-language-model-as-policy-teacher-for-training-reinforcement-learning)
- **Counter-evidence 1** — *Untrusted Guidance: Adversarial Attacks and Defenses for LLM-guided RL*. Anandkumar Nurani Subramanian, Kishoreadhith Vijayakumaar, Dhakkshin S R, Raj Ragavender M, Rithvik K, Arulanand N. SSRN preprint 6869558 [year not confirmed]. PPO + LLM guidance on NetHack; poisoning the text the LLM sees drops mean reward from 20.4 to -16.3 in a single run, described as worse than no LLM guidance; a rule-based safety module restores 17.3 (84%); five-seed follow-up p = 0.040 for state-inversion attacks — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6869558) [search summary only, abstract]. **Best citation for why a fallback matters.**
- **Counter-evidence 2** — *Jump Start or False Start? A Theoretical and Empirical Evaluation of LLM-initialized Bandits*, 2026 [authors not confirmed; Adam Bayley, Raquel Aoki and Yanshuai Cao have profile pages listing it]. Warm starts help up to about 30% corruption, lose the advantage near 40%, hurt beyond 50%; systematic misalignment can be worse than cold start with no added noise — [arXiv 2604.02527](https://arxiv.org/html/2604.02527), [listing](https://www.alphaxiv.org/@raquel-aoki) [search summary only]
- **Positive precedent outside LLMs** — *Cutting to the Chase with Warm-Start Contextual Bandits*. Bastian Oetomo, R. Malinga Perera, Renata Borovica-Gajic, Benjamin I. P. Rubinstein. [ICDM 2021](https://ieeexplore.ieee.org/document/9679034/), extended in KAIS 2023. An empirical-Bayes variant lowers trust in a deliberately wrong prior and matches cold start, non-adaptive versions suffer clear regret [secondary] — [summary](https://lacuna.tiptreesystems.com/work/cutting-to-the-chase-with-warm-start-contextual-bandits/wrk_449b4b362667e87f27758bb812b1cec9)
- *Enhancing Q-Learning with Large Language Model Heuristics*, Xiefeng Wu, 2024: theory says Q-learning adapts to hallucinated heuristics without biasing the final policy — [arXiv 2405.03341](https://arxiv.org/abs/2405.03341) [search summary only]
- *Reinforcement Learning from LLM-Generated (Suboptimal) Demonstrations*, 2026, Anurag Kadkol, Lawson L. S. Wong [authors secondary]: with one or two sub-skills of the LLM policy replaced by random behaviour, value warm-start still speeds up learning where the unaided baseline fails — [arXiv 2611.29732](https://arxiv.org/html/2611.29732) [search summary only]
- *Beyond Black-Box Advice: Learning-Augmented Algorithms for MDPs with Q-Value Predictions*, NeurIPS 2023: formal consistency/robustness guarantees for untrusted advice — [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/file/8e806d3c56ed5f1dab85d601e13cbe38-Paper-Conference.pdf) [search summary only]. This is the right theory vocabulary for our fallback claim ("robustness").
- *Calibration-Gated LLM Pseudo-Observations for Online Contextual Bandits*, 2026: LLM predictions weighted by measured calibration — [arXiv 2604.14961](https://arxiv.org/pdf/2604.14961) [search summary only; no numbers]

### Inferences
- Safe wording: "Reliance on an LLM has been learned before (Jain & Grossmann 2025; TrustFlow 2026) and trust in advisers has been inferred online (Asmar & Kochenderfer 2025). We found no RL study that reports whether an agent with a corrupted LLM ends at its no-LLM level; poisoned guidance has been reported to end below it."
- Our simulated errors are independent flips. The bandit study shows *systematic* misalignment is the harder case. A reviewer will ask for it: test a reader that is consistently wrong (e.g. inverts one property), and one that turns bad only after the weights were learned. Our weight is fixed after the practice lives, so the second case would rest only on per-rule trust.

### Gaps
- Random-hint curves in 2510.08779's journal/arXiv version, lambda = 0 rows in 2511.12378, and any appendix ablation in TrustFlow could contain a fallback result. Check these three before claiming novelty.

## Q3. How accurately do real LLMs judge object properties, handle worlds that contradict common sense, and induce rules from few examples?

### Takeaway
Real models are far from the 0% error we assume. Direct property checks with strong models are fairly good (about 83% for GPT-4o in one test), affordance reasoning is much weaker (best of 15 LLMs 45.9% vs humans 64.2%), counterfactual premises cost about 14 points, and proposing a rule is easier for LLMs than applying it.

### Cited Findings

**Object properties and affordances**
- *Affordance20Q: Evaluating Affordance Reasoning from Physical Properties*, Jiang et al. [other authors not recovered], Findings of EMNLP 2026; 15 LLMs, 1,009 games, 454 objects, 59 affordances. Best model 45.9% (Gemini-2.5-Pro), about 20 points below humans (64.2%); per affordance 3.1% to 56.0%; **"sink_in_water" only 3.8%**; models could name the object in fewer than 10% of solved games — [ACL](https://aclanthology.org/2026.findings-emnlp.1683/), [arXiv 2606.14240](https://arxiv.org/html/2606.14240) [search summary only]. Note: a 20-questions game, harder than our yes/no question.
- *Is a Peeled Apple Still Red? Evaluating LLMs' Ability for Conceptual Combination with Property Type*, 2025: GPT-4o decides whether a noun phrase has a property with 82.6% accuracy; classifying the property type 56.4% vs humans 81% — [arXiv 2502.06086](https://arxiv.org/html/2502.06086) [search summary only]. **Closest measured analogue of "does this tile have the property?"**
- *AI-Enhanced Semantic Feature Norms for 786 Concepts*, Siddharth Suresh et al., 2025: GPT-4o verifying human property norms separates true from false with d' > 3.0 — [arXiv 2505.10718](https://arxiv.org/pdf/2505.10718) [search summary only]
- *NEWTON: Are Large Language Models Capable of Physical Reasoning?* Yi Ru Wang, Jiafei Duan, Dieter Fox, Siddhartha Srinivasa, Findings of EMNLP 2023; 700+ objects, 8 physical attributes, 160K questions — [ACL](https://aclanthology.org/2023.findings-emnlp.652/), [repo](https://github.com/NewtonReasoning/Newton) [paper: search summary only; repo README read]. "GPT-Turbo + V2" 53.1% combined; per-model table not recovered.
- *Text2Afford: Probing Object Affordance Prediction abilities of Language Models solely from Text*, CoNLL 2024; 15 affordance classes, 2,368 sentence-object pairs — [ACL](https://aclanthology.org/2024.conll-1.27/). On PROST (4-way physical reasoning in the original dataset [unverified]) Llama-3-8B scores 0.36, and 0.42 after fine-tuning; PIQA 0.74 zero-shot — [arXiv 2402.12881](https://arxiv.org/html/2402.12881v2) [search summary only]
- *Reasoning about Affordances: Causal and Compositional Reasoning in LLMs*, Magnus F. Gjerde, Vanessa Cheung, David Lagnado, 2025; GPT-4o and Claude 3.5 improve on earlier models; images lower Claude 3.5's accuracy — [arXiv 2502.16606](https://arxiv.org/abs/2502.16606) [search summary only; no accuracy table recovered]

**Worlds that contradict common sense**
- *Mars: Situated Inductive Reasoning in an Open-World Environment*, Xiaojuan Tang et al., NeurIPS 2024 Datasets & Benchmarks. Crafter with changed terrain, survival and task rules; RL and LLM agents all struggle; performance drops significantly in counter-commonsense worlds — [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/file/1fb6d0b52f5e41b11392841a66dbfe7d-Paper-Datasets_and_Benchmarks_Track.pdf). All three changes together: "Induction from Reflection" reward 0.1, next best LLM method (Skill Library) -0.5; it recalls only about 28% of the true rules [secondary] — [review](https://www.themoonlight.io/en/review/mars-situated-inductive-reasoning-in-an-open-world-environment). **The benchmark to test our method on next.**
- *Flying Pigs, FaR and Beyond: Evaluating LLM Reasoning in Counterfactual Worlds* (v1: *If Pigs Could Fly...*), Ishwar B. Balappanawar, Vamshi Krishna Bonagiri, Anish R. Joishy, Manas Gaur, Krishnaprasad Thirunarayan, Ponnurangam Kumaraguru; 11 LLMs, 6 datasets: about 14% lower accuracy on counterfactual premises, halved to 7% by asking the model to flag the conflict first. **v1 reported 27% -> 11%; cite one version explicitly** — [arXiv 2505.22318](https://arxiv.org/abs/2505.22318), [v1 listing](https://paperswithcode.co/paper/2505.22318) [search summary only]
- *Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models* (RuleBench), Sun et al., factual -> counterfactual rules, GPT-4o, golden rule given: SALAD 99.74 -> 8.22; CLUTRR 81.18 -> 37.50; ULogic 88.71 -> 86.87; CAIL2018 98.19 -> 97.14 (table garbled in extraction, check Table 2) — [arXiv 2407.08440](https://arxiv.org/pdf/2407.08440), [CCL 2025](https://aclanthology.org/2025.ccl-1.79.pdf) [search summary only]
- *Reasoning or Reciting?* Zhaofeng Wu et al., NAACL 2024: 11 counterfactual tasks, consistent and substantial drop for GPT-4, Claude, PaLM-2 — [ACL](https://aclanthology.org/2024.naacl-long.102/) [search summary only; numbers not recovered]

**Rules induced from few examples**
- *Phenomenal Yet Puzzling: Testing Inductive Reasoning Capabilities of Language Models with Hypothesis Refinement*, Linlu Qiu et al., ICLR 2024 (oral): LLMs are very good at *proposing* rules but often fail to *apply* their own rules; adding a symbolic interpreter that filters rules gives strong results — [ICLR](https://proceedings.iclr.cc/paper_files/paper/2024/hash/05d2175de7ee637588d1b5ced8b15b32-Abstract-Conference.html) [search summary only]. **Supports our design: outcomes, not the LLM, check the rule.**
- *Hypothesis Search: Inductive Reasoning with Language Models*, Wang et al., ICLR 2024: on 40 ARC tasks 27.5% vs 12.5% for direct prompting, 37.5% with a human picking among LLM candidates — [arXiv 2309.05660](https://arxiv.org/pdf/2309.05660) [search summary only; a secondary page gives 30% vs 17% on 100 tasks, likely another version]
- *Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations*, Chunyang Li, Weiqi Wang, Tianshi Zheng, Yangqiu Song, Findings of ACL 2025: with noisy examples, models show "hypothesis drift" and lean on prior knowledge — [ACL](https://aclanthology.org/2025.findings-acl.1006/) [search summary only; per-model numbers not recovered]. Relevant because our memories contain lies.

### Inferences
- A plausible error range for a real reader in our setting is not zero. If GPT-4o's 82.6% carried over directly, error would be about 17%. In our own simulation the hybrid's gain over memory alone is +4.4 points at 10% error and only about +0.9 at 20% (72.8 vs 71.9; the Level 12 text says +0.8). **So the headline +10.9 needs a real-LLM run; with a mid-quality reader the honest expectation is a small gain.** (Different task and error pattern, so this is only a warning, not a forecast.)
- We ask for a rule from ONE example. The induction papers use several (e.g. 10 clean pairs in Robust Rule Induction), so one-shot attribution ("which property killed me?") is under-measured. A small benchmark of it with 4-5 real LLMs would be a contribution of its own.

### Gaps
- No text-only benchmark was found that reports Llama 3, Qwen, GPT and Claude side by side on yes/no object properties. This is a real hole in the literature I could search, not proof that none exists.
- No paper found that tests an LLM on inverted hazards in MiniGrid ("lava is safe").

## Q4. Which safe-RL works learn natural-language constraints from failures?

### Takeaway
Very few. SAIL-CaRL (Chua et al. 2025) is still the closest: it learns text constraints from safe *and* unsafe demonstrations, not from the agent's own deaths. In 2026 a separate line for LLM agents (SED, SHE, AutoSpec) does write or evolve safety rules from bad trajectories, but without RL.

### Cited Findings
- *Learning Natural Language Constraints for Safe Reinforcement Learning of Language Agents*, Jaymari Chua, Chen Wang, Lina Yao, Apr 2025: constrained MDP; constraints inferred by an inverse-RL procedure from positive and negative demonstrations; text navigation with changing danger zones; fewer violations after domain shift, zero violations when the constraints fine-tune a distilled BERT — [arXiv 2504.03185](https://arxiv.org/abs/2504.03185) [search summary only]. Gap: demonstrations given; no episodic memory; no test of whether a constraint is true; no liars; no sharing.
- *From Text to Trajectory: Exploring Complex Constraint Representation and Decomposition in Safe Reinforcement Learning* (TTCT), 2024: constraints are given; learns to turn text into dense costs by text-trajectory similarity — [arXiv 2412.08920](https://arxiv.org/pdf/2412.08920) [search summary only]
- *Safe Reinforcement Learning with Free-form Natural Language Constraints and Pre-Trained Language Models*, Xingzhou Lou, Junge Zhang, Ziyan Wang, Kaiqi Huang, Yali Du, AAMAS 2024: constraints are given; an LM predicts costs without a ground-truth cost — [arXiv 2401.07553](https://arxiv.org/abs/2401.07553) [search summary only]. Multi-agent follow-up at AAAI 2026: *Safe multi-agent reinforcement learning with natural language constraints* — [DOI](https://dl.acm.org/doi/10.1609/aaai.v40i44.41138) [title only; year inferred from volume 40]
- *Safe Reinforcement Learning with Natural Language Constraints*, Tsung-Yen Yang et al., NeurIPS 2021 (before our window, the origin): HazardWorld; up to 11x reward, 1.8x fewer violations — [NeurIPS](https://proceedings.neurips.cc/paper/2021/hash/72f67e70f6b7cdc4cc893edaddf0c4c6-Abstract.html) [search summary only]
- **Rules from failures, but for LLM agents (no RL policy):**
  - *Self-Evolving Defense: Continual Security Policy Learning for LLM Agents* (SED), Minh Nhat Le, Nisarga Gondi, Yibo Peng, Ronghao Ni, Limin Jia, Beidi Chen, Haizhong Zheng, 2026: judged-harmful trajectories become text policies; best in 6 of 8 attack columns — [arXiv 2609.36603](https://arxiv.org/abs/2609.36603) [search summary only]
  - *Poisoning Self-Evolving Security Policies in LLM Agents*, 2026: one injected episode makes such a system learn an over-broad rule and refuse legitimate requests — [arXiv 2611.33385](https://arxiv.org/abs/2611.33385v1) [search summary only]. **Strong citation for why rules learned from experience need trust.**
  - *AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming*, Pingchuan Ma, Zhaoyu Wang, Zimo Ji, Yuguang Zhou, Zhantong Xue, Zongjie Li, Shuai Wang, Xiaoqin Zhang, 2026: refines expert rules from safe/unsafe labels; 291 traces (code + embodied); F1 0.973 initial, 0.957 on incoming code tasks — [arXiv 2606.24245](https://arxiv.org/abs/2606.24245) [search summary only]
  - *SHE: Trajectory-driven Safety Harness Evolution for LLM Agents*, 2026 — [arXiv 2608.09885](https://arxiv.org/html/2608.09885) [search summary only]
- Shielding in MiniGrid still builds shields from models, not from an LLM or from deaths: *Easy-to-Use Shielding for Reinforcement Learning* (tempestpy, MiniGridSafe), 2026 — [arXiv 2606.03804](https://arxiv.org/abs/2606.03804) [search summary only]. Possible external benchmark for our shield.

### Inferences
- The claim "no paper turns an RL agent's own deaths into LLM-written rules, tests them against outcomes and shields unseen hazards" survived this search, but must now be limited to **RL agents**: SED and AutoSpec do the analogous thing for LLM agents. `docs/references.md` should be updated accordingly.

### Gaps
- Chua et al.: exact violation counts and grid size not recovered.
- Absence claims rest on roughly 60 searches of titles and abstracts, not on a systematic review.

## Q5. What this means for the paper (for the report writer)

### Takeaway
The individual ingredients are published. The defensible novelty is the specific combination and the fallback measurement, and the weakest point is the absence of any real-LLM result.

### Cited Findings
- Not new, concede: rules + memory beat each alone ([RPMS](https://arxiv.org/abs/2603.17831), [ExpeL](https://ojs.aaai.org/index.php/AAAI/article/download/29936/31635)); learned attention over LLM rules ([RBRL](https://arxiv.org/pdf/2502.10732)); dropping rules that fail and reliability per source ([PRECEPT](https://github.com/arash-shahmansoori/precept-framework)); learning when to use LLM advice ([Jain & Grossmann](https://arxiv.org/abs/2510.08779), [TrustFlow](https://neurips.cc/virtual/2026/poster/149919)); online trust in a changing adviser ([Asmar & Kochenderfer](https://arxiv.org/abs/2511.12378)).
- Not found elsewhere: LLM rule from a single failure as one learned term next to similarity, time, surprise and sender trust; tested with lying peers and drift; with a corrupted reader measured against memory-only.

### Inferences
- Order of full reads before submission: TrustFlow, PRECEPT, RPMS, MIRA, 2510.08779, WALL-E (NeurIPS 2025), RBRL (IJCAI 2026), Chua et al.
- Experiments that would close the largest gaps: (1) real LLM readers with measured error rates; (2) systematic, not random, reader errors; (3) baselines copied from prior work: rules-first (RPMS) and exact match with two-strike deletion (PRECEPT), both easy to build in our village; (4) a counter-commonsense world.

### Gaps
- Access: arxiv.org, aclanthology.org, openreview.net, neurips.cc, ijcai.org and ssrn.com must be allowed in the environment's network settings to verify the [search summary only] numbers.
