# Memory and forgetting: the papers closest to "small attention memory, forget the least attended, count deaths"

State of the art as of 24 December 2026. A search cannot prove absence: every "not found" below means "not found by us". All numbers are as printed by the authors; no code was run.

## 1. Does any paper compare eviction rules for an agent that acts, and by deaths or safety failures?

### Takeaway
No paper we found counts **deaths** while comparing eviction rules for a small memory that the agent **recalls from when it acts**. But four papers already compare forgetting rules for **acting** agents, and one of them counts **collisions as failures**. The sentence "first comparison of forgetting rules by how often an acting agent dies" is safe only if it is narrowed and those four papers are cited beside it.

### Cited Findings

**Reading label and verdict, every paper**

| Paper | Label | Acting agent? | Compares eviction rules? | Outcome |
|---|---|---|---|---|
| [TraceRetain 2026](https://arxiv.org/html/2606.29178) | FULL TEXT READ | Yes (ALFWorld) | **Yes**: FIFO, LRU, LFU, random, Ebbinghaus, scored | Task success, steps |
| [TokenWorth 2026](https://arxiv.org/html/2610.26453) | FULL TEXT READ | Yes | No (one rule only) | Task success |
| [Huang 2026](https://arxiv.org/html/2610.00366) | FULL TEXT READ | No (recall test) | **Yes**: recency, random, frequency, type-oracle | Recall |
| [Chen & Cheng 2026](https://arxiv.org/html/2606.12945) | FULL TEXT READ | No (dialogue) | **Yes**: learned value, uniform, recency, random, others | Evidence kept, QA |
| [FadeMem 2026](https://arxiv.org/html/2601.18642) | FULL TEXT READ | No (dialogue) | Only against whole systems and FIFO windows | Facts kept, F1 |
| [Learn to Memorize 2025](https://arxiv.org/html/2508.16629) | FULL TEXT READ (last line of Appendix D.3 cut off) | Search/Finish question answering | No: it never evicts | Exact match |
| [Generative Agents 2023](https://arxiv.org/pdf/2304.03442) | FULL TEXT READ | Yes (social simulation) | No: it never evicts | Human-rated believability |
| [MemoryBank 2023](https://arxiv.org/pdf/2305.10250) | FULL TEXT READ | No (chat) | No: forgetting not ablated | Retrieval and answer quality |
| [Yalnizyan-Carson & Richards 2022](https://doi.org/10.3389/fncom.2022.757244) | FULL TEXT READ (supplementary figures not seen) | Yes (RL gridworld) | **Yes**: least recently accessed vs random | Reward, failed episodes |
| [Kim et al. 2023](https://arxiv.org/pdf/2212.02098) | FULL TEXT READ | Answers questions; does not move | No isolated comparison | Question reward |
| [Agostinelli et al. 2019](https://arxiv.org/pdf/1911.09560) | FULL TEXT READ (learning-curve figures not read) | Yes (RL games) | **Yes**: LRU, lowest reward, least surprise, two k-means | Game reward |
| [Isele & Cosgun 2018](https://arxiv.org/pdf/1802.10269) | FULL TEXT READ (arXiv version; it mentions an appendix that is not in the PDF) | Yes (simulated driving) | **Yes**, for a training buffer: FIFO, surprise, reward, distribution matching, coverage | Success; **collisions and timeouts are failures** |
| [Lipton et al. 2018, Intrinsic Fear](https://arxiv.org/pdf/1611.01211) | FULL TEXT READ (figures not read) | Yes (RL games) | No | **Catastrophes, including lost lives**; reward |
| [LRE 2026](https://arxiv.org/pdf/2606.20954) | PARTLY READ (abstract, 3.4-5.1, 5.4-7) | Yes (AppWorld tool use) | **Yes**, for the context window: FIFO, LLM compression, learned | Task success |
| [MaRS/FiFA 2025](https://arxiv.org/pdf/2512.12856) | PARTLY READ (abstract, 6.5, parts of 6.6-6.9 and 7.3) | Simulated social agents | **Yes**: FIFO, LRU, priority decay, random, hybrid | Coherence, goals, privacy, cost |
| [Kim & François-Lavet](https://arxiv.org/pdf/2408.05861) | PARTLY READ (3.6-5.1) | Yes (moves on a grid, answers questions) | FIFO, LRU, LFU as variants; effect not isolated in the part read | Question accuracy |
| [SF-AMS 2026](https://arxiv.org/pdf/2607.22562) | PARTLY READ (abstract, introduction, Appendix B.2) | No (dialogue QA) | **Yes**: its rule vs LRU, FIFO, random | F1 |
| [Worth Remembering 2026](https://arxiv.org/pdf/2606.03787) | PARTLY READ (abstract, introduction, Table 1) | Robot question answering | No: it gates writing | QA accuracy |

**The four papers that limit the claim most**

- **TraceRetain**: "Selective Memory Retention for Long-Horizon LLM Agents", Pranath Reddy, arXiv, June 2026.
  - Stores trajectory summaries, retrieves the top 5 by embedding similarity, keeps 50, and "evicts the lowest-scoring entries" (section 3). [Source](https://arxiv.org/html/2606.29178)
  - Clean stream, 100 tasks, seed 42, successes: fixed scorer 99, unbounded 99, FIFO 97, learned (CEM) 97, LRU 96, random 96, Ebbinghaus 96, LFU 94, no memory 88 (Appendix A, Table 4). [Source](https://arxiv.org/html/2606.29178)
  - "differences among bounded retention policies fall within Wilson 95% CIs". [Source](https://arxiv.org/html/2606.29178)
  - Stated limits: several single-seed settings, one benchmark, and a noise test that "directly stresses features the CEM scorer was selected against" (section 6). [Source](https://arxiv.org/html/2606.29178)
- **"Forgetting Enhances Episodic Control With Structured Memories"**, Yalnizyan-Carson and Richards, Frontiers in Computational Neuroscience, 2022. According to PubMed (full text in PubMed Central):
  - An RL agent in four 20x20 grid worlds stores state vectors with action returns, recalls the nearest one, and drops either the least recently accessed item or a random one. [Source](https://doi.org/10.3389/fncom.2022.757244)
  - An episode without the reward inside 250 steps "was counted as a failed episode". These are time-outs, not deaths; the mazes have no hazards. [Source](https://doi.org/10.3389/fncom.2022.757244)
- **"Memory-Efficient Episodic Control Reinforcement Learning with Dynamic Online k-means"**, Agostinelli, Arulkumaran, Sarrico, Richemond, Bharath, NeurIPS 2019 workshop.
  - For a full recalled memory it compares LRU, dropping the lowest return, dropping the least surprising, and two clustering rules, on Cartpole, Acrobot, gridworlds and Atari (Atari without the reward and surprise rules), by total reward. [Source](https://arxiv.org/pdf/1911.09560)
- **"Selective Experience Replay for Lifelong Learning"**, David Isele and Akansel Cosgun, AAAI 2018.
  - A simulated car crosses intersections. Success means crossing safely, "considering both collisions and timeouts to be failures" (section 4). [Source](https://arxiv.org/pdf/1802.10269)
  - The limited buffer (1000 experiences) is replayed to **train** a network. The car does not recall single memories while driving. [Source](https://arxiv.org/pdf/1802.10269)

**Deaths as the outcome, and protecting bad events**

- "Combating Reinforcement Learning's Sisyphean Curse with Intrinsic Fear", Lipton, Azizzadenesheli, Kumar, Li, Gao, Deng, arXiv v8, 2018.
  - "we label every lost life as a catastrophe" (section 1); the first row of Figure 2 plots catastrophes per method. [Source](https://arxiv.org/pdf/1611.01211)
  - States before each catastrophe go to a separate danger buffer: "This model never forgets danger states, which is possible due to the infrequency of catastrophes" (section 1). [Source](https://arxiv.org/pdf/1611.01211)
  - It explains why this matters: once bad trajectories are "flushed from the replay buffer", the network stops avoiding those states (section 1). [Source](https://arxiv.org/pdf/1611.01211)
  - Preferentially sampling catastrophic states for training did not improve over plain DQN (section 5). [Source](https://arxiv.org/pdf/1611.01211)
  - It compares learning algorithms, not eviction rules. [Source](https://arxiv.org/pdf/1611.01211)
- Two 2026 methods lean the opposite way from protecting bad events. TraceRetain's fixed scorer penalises failed memories. [Source](https://arxiv.org/html/2606.29178) TokenWorth admits only successful, verified interactions (section 4.4). [Source](https://arxiv.org/html/2610.26453)

**Other eviction comparisons**

- **LRE**, "Learning What Not to Forget", Nusrat Jahan Lia and Aritra Mazumder, arXiv 2026: on 168 AppWorld tasks, FIFO 34.5% success, learned eviction 41.1%, keeping everything 44.0% (Table 2). On Hard tasks FIFO was ahead (17.5 vs 14.3). [Source](https://arxiv.org/pdf/2606.20954)
- **MaRS/FiFA**, Saad Alqithami, arXiv, December 2025: **the paper disagrees with itself.** The abstract says Hybrid is best (about 0.911); Table 2 puts Random Drop first (0.635) and Hybrid last (0.589). Goal completion is only 0.058-0.078 for every rule. Cite with care. [Source](https://arxiv.org/pdf/2512.12856)
- **SF-AMS**, Ning Yang et al., arXiv 2026: its rule beats LRU, FIFO and random on F1 at 20, 60, 120 and 240 units (Figure 6). [Source](https://arxiv.org/pdf/2607.22562)

### Inferences
- **Wrong if written:** "first comparison of forgetting rules for an acting agent", "first by failures", "first by safety failures".
- **Defensible:** "To our knowledge, this is the first comparison of eviction rules for a small episodic memory that the agent recalls from while acting, with the number of deaths as the main outcome. Earlier work compared such rules by task success (TraceRetain), by reward (Yalnizyan-Carson & Richards; Agostinelli et al.), or, for a buffer used in training, by success with collisions as failures (Isele & Cosgun)."
- Cartpole reward counts steps until the pole falls, so Agostinelli et al. is indirectly close to survival time. A reviewer may say so.
- Cite Lipton et al. for both "count deaths" and "never forget danger".

### Gaps
- No comparison was found in which "protect negative events" is one eviction rule among several for a recalled memory. It looks open, but the search was not exhaustive.
- Lipton et al. give catastrophe counts only in a figure; no values were extracted.
- AgenticSTS (arXiv 2607.02255) and AutoMem (arXiv 2607.01224) use games where agents can die. PARTLY READ (keyword lines only); no eviction-rule comparison was seen.
- NOT READ, search snippets only: Attendre (arXiv 2401.04881, evicting the least recently or least frequently *attended* entries in transformers), Reinforced Neural Processes (arXiv 2612.23780), a bioRxiv forager-memory model (10.64898/2026.07.12.738111). Open these before the paper is final.

## 2. Which papers report that LRU or age-based forgetting works well, and under which conditions?

### Takeaway
Age or LRU does well when important places are revisited often, when memory is only moderately restricted, or when the stream is clean and every rule ties. It fails when a needed fact is old and rarely used, which is what a rare danger looks like.

### Cited Findings

**Works well**
- Yalnizyan-Carson & Richards (according to PubMed): with structured state codes, keeping 60-70% of states was best and beat unlimited memory; keeping 25% hurt almost everywhere. [Source](https://doi.org/10.3389/fncom.2022.757244)
- Same paper: "the structured representation performance advantage was eliminated when random items were deleted from memory, and instead, more forgetting always led to performance reductions" (section 3.5). Dropping the oldest kept bottleneck states and states near the reward. [Source](https://doi.org/10.3389/fncom.2022.757244)
- Agostinelli et al.: LRU was strongest with large memories; dynamic k-means was generally better at small sizes. [Source](https://arxiv.org/pdf/1911.09560)
- TraceRetain: on clean streams simple rules tie, so one can "adopt the simplest cache heuristic that fits its workload" (section 6). [Source](https://arxiv.org/html/2606.29178)
- "What Should an Agent Remember? Disentangling Retention from Retrieval in Bounded-Memory Evaluation", Juli Huang, arXiv, September 2026: with 5 slots, recency recalled 100% of facts at a delay of 0-2 facts. [Source](https://arxiv.org/html/2610.00366)

**Works badly**
- Huang: the same rule recalled 58.5% at delay 3-5 and **0.0% at delay 6-9**, where random still kept 36.4%. Over all delays the two were equal (46.8%). [Source](https://arxiv.org/html/2610.00366)
- Huang: "all 319 observed retrieval failures are evictions rather than ranking errors". [Source](https://arxiv.org/html/2610.00366)
- Chen & Cheng, streaming with 8,192 tokens: pure recency kept 9.1% of the evidence, the learned value 64.8%. Recency "drops old, high-value facts". [Source](https://arxiv.org/html/2606.12945)
- TraceRetain with 75% failed distractors: FIFO retrieval precision fell from 15.8% to 3.8%; the learned rule barely moved (16.9% to 16.6%). Success intervals still overlapped, and LRU was not reported in this test. [Source](https://arxiv.org/html/2606.29178)
- Isele & Cosgun: a limited FIFO buffer forgot earlier tasks after a task switch. Distribution matching was best overall, and coverage kept a briefly trained task better (section 5.3). [Source](https://arxiv.org/pdf/1802.10269)

**Age mixed with use (not pure age)**
- MemoryBank, "MemoryBank: Enhancing Large Language Models with Long-Term Memory", Zhong, Guo, Gao, Ye, Wang, arXiv 2023: retention R = e^(-t/S); each recall adds 1 to S and resets t. The authors call it "an exploratory and highly simplified memory updating model" (section 2.3) and never test it against other rules. [Source](https://arxiv.org/pdf/2305.10250)
- FadeMem, "FadeMem: Biologically-Inspired Forgetting for Efficient Agent Memory", Wei, Peng, Dong, Xie, Wang, arXiv 2026: decay slows with importance (relevance, frequency, recency). It kept 82.1% of critical facts at 55.0% storage; Mem0 kept 78.4%, a 16K FIFO window 50.2%. [Source](https://arxiv.org/html/2601.18642)
- "A Machine with Short-Term, Episodic, and Semantic Memory Systems", Kim, Cochez, François-Lavet, Neerincx, Vossen, AAAI 2023: when full, episodic memory always drops the oldest item and semantic memory the weakest. The rule is fixed. [Source](https://arxiv.org/pdf/2212.02098)

### Inferences
- If LRU does well in our own tests, that is **consistent with the literature**. Explain it by how often dangers are met again.
- A fair test should vary the delay between seeing a danger and meeting it again. The literature suggests LRU wins at short delays and loses at long ones.
- Keep random as a baseline. It tied LRU in TraceRetain (96 each) and tied recency overall in Huang.

### Gaps
- No paper read here measures LRU against rare **deadly** events.
- TraceRetain's LRU result comes from one seed in one clean setting.

## 3. Which papers use surprise or prediction error to decide what to keep?

### Takeaway
Keeping surprising memories is **not new**. Two papers tested it for acting agents and it mostly did poorly. Yalnizyan-Carson & Richards name it as unexplored in their setting. None of the ten papers on the original list evicts by prediction error.

### Cited Findings
- Agostinelli et al.: "we drop the state s with the minimum surprise", where surprise is |R - Q(s,a)| (section 3.1). [Source](https://arxiv.org/pdf/1911.09560)
- They report that keeping highly rewarding or highly surprising states "achieved poor performance in both Classic Control and Gridworld domains" (section 4). [Source](https://arxiv.org/pdf/1911.09560)
- Exceptions with 50 items, surprise vs LRU: NEC Cartpole 195 vs 161; MFEC Acrobot -304 vs -500 (higher is better). [Source](https://arxiv.org/pdf/1911.09560)
- Isele & Cosgun, driving: "both the surprise and reward strategies behaved poorly", because "surprise represents the information the system has not learned" (section 5.2). Surprise worked relatively well on lifelong MNIST (section 5.5). [Source](https://arxiv.org/pdf/1802.10269)
- Yalnizyan-Carson & Richards (according to PubMed): the brain "tends to prioritize remembering information that is surprising or unique", and their rules "did not account for violations of expectation" (Discussion). [Source](https://doi.org/10.3389/fncom.2022.757244)
- "Worth Remembering: Surprise-Gated Robot Episodic Memory", Gorlo, Wise, Speranzon, Carlone, arXiv 2026: Bayesian surprise decides which episodes are **written**. Question accuracy 0.796, against 0.761 for uniform and for random storing at the same budget (Table 1). [Source](https://arxiv.org/pdf/2606.03787)
- Near misses in the original list:
  - TokenWorth uses a prediction residual to train its scorer, not to keep surprising memories. [Source](https://arxiv.org/html/2610.26453)
  - Learn to Memorize has "surprise" only as one of eight emotion labels. [Source](https://arxiv.org/html/2508.16629)
  - Generative Agents asks a language model for a 1-10 importance score. [Source](https://arxiv.org/pdf/2304.03442)

### Inferences
- Do not present surprise as a new retention signal. The open question is narrower: does surprise help as **one learned term among several**, for a memory recalled while acting under danger?
- These negative results are a reason to report a surprise-only rule honestly, even if it loses.

### Gaps
- The surprise measures differ (return error, TD error, Bayesian surprise), so results do not transfer directly.
- NOT READ, likely relevant: "Experience Selection in Deep Reinforcement Learning for Control" (de Bruin et al., JMLR 2018) and Titans (arXiv 2501.00663).

## 4. Which papers learn the retrieval weights, and how?

### Takeaway
Learned weights are **not new**. TokenWorth is the closest: one learned score both retrieves memories and evicts the lowest-valued one, very near to "forget the least attended". What we did not find is the full combination: similarity, age, surprise and trust learned together, driving both attention and eviction, tested by deaths.

### Cited Findings

| Paper | What is learned | How | Also drives eviction? |
|---|---|---|---|
| [TokenWorth](https://arxiv.org/html/2610.26453) | Weights on similarity, past utility, reliability, recency, plus a kernel correction | Online regularised logistic loss on task reward, refitted every 50 feedbacks | **Yes** |
| [Learn to Memorize](https://arxiv.org/html/2508.16629) | Softmax gate over relevance, emotion, importance, recency | Contrastive learning on successful trajectories | No eviction |
| [Chen & Cheng](https://arxiv.org/html/2606.12945) | Weights on seven factors (three inactive in the tests) | Gradient-free hill climbing on evidence kept | **Yes** |
| [TraceRetain-CEM](https://arxiv.org/html/2606.29178) | Weights of the retention score only | Cross-entropy search on 20 tuning tasks | **Yes**; retrieval is plain similarity |
| [LRE](https://arxiv.org/pdf/2606.20954) | Small relevance scorer for context units | Labels from later reuse; logistic model | **Yes** |
| [Kim et al. 2023](https://arxiv.org/pdf/2212.02098) | Where to store: forget, episodic or semantic | Deep Q-learning | Partly; retrieval "is not learned" |
| [Generative Agents](https://arxiv.org/pdf/2304.03442) | Nothing: "In our implementation, all αs are set to 1" (section 4.1) | Fixed | No eviction |
| [FadeMem](https://arxiv.org/html/2601.18642) | Nothing | Grid search | Fixed decay |
| [MemoryBank](https://arxiv.org/pdf/2305.10250) | Nothing | Set by hand | Fixed decay |

**TokenWorth**: "Learning What to Remember: Resource-Efficient Self-Improvement for Lifelong Agents", Guannan Lai, Zi-Yang Bai, Jun-Peng Jiang, Han-Jia Ye, arXiv, October 2026
- Eviction: "evicting the memory with the lowest probe-averaged worth from the enlarged bank" (section 4.4), averaged over recent queries. [Source](https://arxiv.org/html/2610.26453)
- Reliability is a smoothed success rate of past use, so it is trust-like. [Source](https://arxiv.org/html/2610.26453)
- Database tasks, local 14B model: 65.0% success, plain retrieval 33.0%, no memory 25.2%. The linear score alone reached 64.2%. [Source](https://arxiv.org/html/2610.26453)
- It has no FIFO, LRU or random eviction baseline. Stated limit: "Since feedback is observed only for selected memories, their causal contributions remain unidentified". [Source](https://arxiv.org/html/2610.26453)

**Learn to Memorize**: "Learn to Memorize: Optimizing LLM-based Agents with Adaptive Memory Framework", Zhang, Dai, Li, Bo, Chen, Dong, arXiv, August 2025
- Says fixed weights are "manually determined by human experts, instead of learning from interactions with the environment" (section 3.2). [Source](https://arxiv.org/html/2508.16629)
- HotpotQA hard questions, Qwen-2.5: 0.3186 vs 0.2124 for the Generative Agents memory. Not always best: with GPT-4o-mini another baseline led, 0.3628 vs 0.3274. [Source](https://arxiv.org/html/2508.16629)

**Chen & Cheng**: "Learning What to Remember: A Cognitively Grounded Multi-Factor Value Model for Agentic Memory", Zhibao Chen and Qian Cheng, arXiv v3, December 2026
- Evidence kept at a 30% budget: learned 0.770, uniform weights 0.658, random 0.300. [Source](https://arxiv.org/html/2606.12945)
- Its reliability factor is a fixed prior by source (user 0.7, assistant 0.4), so it is also trust-like. [Source](https://arxiv.org/html/2606.12945)
- Weights did not transfer to another dataset (34.9 vs 36.1 for recency): "learned weights capture workload structure rather than universal constants". [Source](https://arxiv.org/html/2606.12945)

**Generative Agents**: "Generative Agents: Interactive Simulacra of Human Behavior", Park, O'Brien, Cai, Morris, Liang, Bernstein, UIST '23
- Score = recency + importance + relevance, from an unlimited memory stream. Tuning these functions is future work (section 8.2). [Source](https://arxiv.org/pdf/2304.03442)

### Inferences
- Avoid: "first learned memory weights", "first to use one score for recall and forgetting", "first to evict the least useful memory".
- Possible contributions, each with "to our knowledge": (a) the four-term combination with prediction-error surprise and source trust; (b) deaths as the main outcome for eviction rules. A small model without an LLM is not enough alone, because LRE already claims that.
- Following Chen & Cheng, test whether the learned weights survive a change of world before calling them general.
- TokenWorth's score is the most important baseline to add. A simplified version (similarity, past utility, reliability, recency) would answer the most likely reviewer question.

### Gaps
- Most 2026 items are arXiv preprints; peer-review status was not checked for each.
- "Not found" for the four-term combination rests on roughly 20 searches plus the papers above.
