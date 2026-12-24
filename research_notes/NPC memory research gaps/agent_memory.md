# How AI agents store, weigh, retrieve and forget memories (2023 - Dec 2026)

**How to read the marks.** arxiv.org and aclanthology.org do not resolve from this session, so no arXiv paper could be opened.
- **[read page]** = full text read (only two papers, both through PubMed Central).
- **[search summary only]** = title, authors and numbers come from web-search summaries of the linked page. Good for finding the paper; **open the PDF before quoting any number in the paper.**
- **[unverified]** = not confirmed by any source seen here.
- "NOT:" lines compare with our system. For search-only papers they mean "not seen in the summaries", not "proven absent".

**What ours does (from `research/memory.py` and `conclusion/level_11/paper.md` in this repo).** Weights are fitted by gradient descent on a supervised log loss (is this tile deadly?) over other lives. "Least attended" = the memory whose attention, summed over all remembered tiles as queries, is lowest. Trust = (confirmed+1)/(claims+2). 16 slots: deaths per life 37.4 (oldest) -> 16.9 (least attended). Single honest memory: attention loses to nearest experience by 2.6 points. Two liars of five: attention+trust beats nearest by 9.0 points.

## Which works LEARN the weights of recency / importance / relevance, and how do they differ from ours?

### Takeaway
"We are the first to learn the weights" or "first to learn what to forget" would be **false**. At least TraceRetain-CEM, TokenWorth and the multi-factor value model (all 2026) learn weights of a small interpretable score and use it for bounded eviction; the last one already uses ONE score for storing, forgetting and retrieving. What was not found anywhere: a learned **surprise + trust** term in the same score, the same score also choosing what to **share**, and evaluation in **deaths**.

### Cited Findings

**Closest rivals (cite and compare all three)**

1. **TraceRetain** - "Selective Memory Retention for Long-Horizon LLM Agents", Pranath Reddy, 2026, arXiv 2606.29178 (also on OpenReview) [search summary only]
   - Does: frozen LLM; external memory with a hard cap; a small linear score over success, age, access frequency, redundancy, specificity, similarity and downstream utility; evicts the lowest scorer. Two versions: fixed weights (Linear) and weights found by cross-entropy search (CEM) - [arXiv](https://arxiv.org/pdf/2606.29178), [HTML](https://arxiv.org/html/2606.29178)
   - Numbers: ALFWorld clean, T=200: CEM ties unbounded memory (192/200) at one quarter of the memory size; FIFO with 50 slots ties the Linear version at 190/200, so on clean data the policy hardly matters. With noisy writes: against no memory, CEM gained 10 tasks and lost 1 (p=0.012), Linear p=0.021, unbounded p=0.065, FIFO p=0.109 - [arXiv](https://arxiv.org/html/2606.29178)
   - Conflict: one summary gives CEM Precision@5 as 16.6%, another fragment 3.8%. Do not quote either without the PDF - [Lacuna](https://lacuna.tiptreesystems.com/work/selective-memory-retention-for-long-horizon-llm-agents/wrk_e24ad3ceda6e6ecbf9d6c3c017edd147)
   - NOT: surprise term, trust term, sharing between agents, deaths, softmax attention. Success per task, not harm along the way.

2. **TokenWorth** - "Learning What to Remember: Resource-Efficient Self-Improvement for Lifelong Agents", Guannan Lai and three co-authors, Oct 2026, arXiv 2610.26453; described as a NeurIPS 2026 workshop paper. Hugging Face lists it as "Remembering Has a Price: Learning Memory Worth under Resource Constraints" (title may have changed) [search summary only]
   - Does: learns query-dependent memory worth from sparse execution feedback (interpretable base scorer + residual Recursive Feature Machine); uses it for retrieval AND admission, replacement and eviction in a bounded bank - [arXiv](https://arxiv.org/abs/2610.26453), [code](https://github.com/AIGNLAI/TokenWorth)
   - Numbers: LifelongAgentBench success DB 65.0, OS 59.4, KG 36.7 with Qwen2.5-14B; compared with Standard, RAG, MemRL - [arXiv](https://arxiv.org/html/2610.26453)
   - Also says several lifelong-memory methods give little benefit over simple retrieval or no memory under tight budgets - [arXiv](https://arxiv.org/abs/2610.26453)
   - NOT: surprise, source trust, sharing, danger/deaths. Needs an LLM agent.

3. **Multi-factor value model** - "Learning What to Remember: A Cognitively Grounded Multi-Factor Value Model for Agentic Memory", Zhibao Chen, Qian Cheng, June 2026, arXiv 2606.12945 [search summary only]
   - Does: linear value over seven factors (emotional intensity, goal relevance, value alignment, self/user relevance, task utility, **reliability**, usage history); non-negative weights learned by a gradient-free optimiser; one scalar drives encoding depth, forgetting and retrieval - [arXiv](https://arxiv.org/abs/2606.12945), [v1](https://arxiv.org/abs/2606.12945v1)
   - Numbers: 479 LongMemEval-S cases, blind, 30% keep budget: gold evidence kept 0.770 +/- 0.011 vs 0.657 uniform, 0.518 best single factor, 0.368 recency. v3 gives slightly different baselines (0.658 uniform, 0.350 turn recency) after fixing a leak in its bootstrap - [arXiv v1](https://arxiv.org/abs/2606.12945v1), [arXiv](https://arxiv.org/pdf/2606.12945)
   - Streaming, 8,192-token budget, 229 test questions: evidence kept 64.8% vs 48.1% uniform; QA accuracy 34.9% vs 26.2% uniform (+8.7 pp, CI [2.6, 14.8]); vs tuned role+recency (32.3%) only +2.6 pp with CI crossing zero - [arXiv](https://arxiv.org/pdf/2606.12945)
   - An MLP on the same factors only matches the linear model - [arXiv](https://arxiv.org/pdf/2606.12945)
   - NOT: an acting agent (offline dialogue QA), surprise as prediction error, sharing, deaths. **Its "reliability" factor is near our trust, and its "one score for everything" is near ours: do not claim the unified score as new.**

**Other works with learned memory control**

4. **Learn to Memorize** - "Learn to Memorize: Optimizing LLM-based Agents with Adaptive Memory Framework", Zeyu Zhang, Quanyu Dai, Rui Li, Xiaohe Bo, Xu Chen, Zhenhua Dong, Aug 2025, arXiv 2508.16629 [search summary only]
   - Does: mixture-of-experts gate learns how to weigh several retrieval metrics (contrastive training), learnable aggregation for use, task-specific reflection for storage; off-policy and on-policy optimisation; tested on HotpotQA difficulty levels - [arXiv](https://arxiv.org/abs/2508.16629), [alphaXiv](https://www.alphaxiv.org/overview/2508.16629v1)
   - Numbers: not found. NOT seen: hard slot budget, forgetting, trust, sharing, deaths.

5. **ACAN** - "Enhancing memory retrieval in generative agents through LLM-trained cross attention networks", Chuanyang Hong, Qingyun He, Frontiers in Psychology 16:1591618, 2025, DOI [10.3389/fpsyg.2025.1591618](https://doi.org/10.3389/fpsyg.2025.1591618) **[read page, via PubMed Central]**
   - Does: a cross-attention network ranks memories by attention between the agent's state and each memory; an LLM judge scores its picks against the fixed recency+importance+relevance score, and that comparison is the loss - [PubMed Central PMC12092450](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092450/)
   - Numbers: judged memory score 5.94 (SD 1.66) vs 5.05 (SD 1.88) for the fixed score, 435 entries, t=7.44; agents kept invitations 32.6% vs 24.6% over five trials - [PubMed Central](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092450/)
   - NOT: forgetting or a slot limit, trust, sharing, and **no nearest-neighbour baseline**. The closest "memory retrieval as learned attention for game-like characters".

6. **MemCon** - "Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents", Eric Hanchen Jiang and 13 co-authors (incl. Zhi Zhang, Kai-Wei Chang), July 2026, arXiv 2607.13591 [search summary only]
   - Does: wraps an existing memory; memory operations are a Markov decision process solved by a small table with UCB exploration; learns online from task success; chooses e.g. top-k and graph hops - [arXiv](https://arxiv.org/abs/2607.13591), [Moonlight review](https://www.themoonlight.io/en/review/memory-as-a-controlled-process-learned-adaptive-memory-management-for-llm-agents)
   - Numbers: up to +15.2 success points on 6 benchmarks, 5-20% fewer tokens; ALFWorld 67.9 vs 59.7 for G-Memory - [Hugging Face](https://huggingface.co/papers/2607.13591), [The Batch](https://www.deeplearning.ai/the-batch/adaptive-memory-management)
   - NOT: per-memory feature weights (it learns WHICH operation, not how much age or similarity counts), trust, deaths.

7. **OSL-MR** - "Learning What to Remember: Observability-Safe Memory Retention via Constrained Optimization for Long-Horizon Language Agents", Qingcan Kang, Liu Mingyang, Shixiong Kai, Kaichao Liang, Tao Zhong, Mingxuan Yuan, June 2026, arXiv 2606.10616 [search summary only]
   - Does: retention under a hard budget as constrained optimisation (NP-hard); an evidence learner plus a hand-made mixed score; online features kept apart from offline labels. Beats heuristics on LoCoMo and LongMemEval (no numbers found) - [arXiv](https://arxiv.org/pdf/2606.10616), [ArXivSignals](https://arxivsignals.io/papers/2606.10616)
   - NOT: acting agent, trust, sharing, deaths.

8. **MGPO** - "Learning What to Remember: Long-horizon Counterfactual Memory Optimization", Jiaming Tang, Mingyan Liu, Armin Sarabi, Sept 2026, arXiv 2609.37930 [search summary only]
   - Does: credits each memory rewrite for later usefulness; document-level information extraction; memory length cut by nearly 80% with better extraction - [arXiv](https://arxiv.org/abs/2609.37930)
   - NOT: weights on recency/importance/similarity, item slots, acting agent.

9. **LRE** - "Learning What Not to Forget: Long-Horizon Agent Memory from a Few Kilobytes of Learning", listed authors Lia and Mazumder [full names unverified], EMNLP 2026 Industry Track, arXiv 2606.20954 [search summary only]
   - Does: kilobyte-size, CPU-only, LLM-free scorer picks which history to keep word for word; 93% of the full-history success rate; 295-1569x smaller than the encoders it outranks; compared with FIFO - [arXiv](https://arxiv.org/abs/2606.20954), [ACL Anthology](https://aclanthology.org/2026.emnlp-industry.177/)
   - NOT: trust, sharing, deaths. **Shows that "tiny, cheap, no LLM" alone is not new.**

**Fixed-weight or hand-made ancestors**

10. **Generative Agents** - "Generative Agents: Interactive Simulacra of Human Behavior", Joon Sung Park et al., UIST 2023, arXiv 2304.03442 [search summary only]. Score = weighted sum of recency, importance (LLM-rated), relevance (cosine), each scaled to 0..1 - [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3586183.3606763). A later survey says all three weights are 1 in the released code. Decay: ACAN's re-implementation uses 0.995 per hour ([PMC, read](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092450/)); another summary says 0.99. Check the PDF. NOT: learned weights, slot limit.
11. **MemoryBank** - "MemoryBank: Enhancing Large Language Models with Long-Term Memory", Wanjun Zhong et al., 2023, arXiv 2305.10250; AAAI 2024 venue [unverified]. Ebbinghaus forgetting R = exp(-t/S), recalled items get stronger; tested with 194 questions in a chatbot (SiliconFriend) - [arXiv](https://arxiv.org/abs/2305.10250) [search summary only]. NOT: learned weights, acting agent.
12. **FadeMem** - "FadeMem: Biologically-Inspired Forgetting for Efficient Agent Memory", Lei Wei and four co-authors, Jan 2026, arXiv 2601.18642 [search summary only]. Two layers with different decay; importance = a*relevance + b*saturating frequency + c*recency; related memories merged. 45% less storage; keeps 82.1% of critical facts with 55% of storage; LoCoMo F1 29.43 vs 28.37 for Mem0 - [arXiv](https://arxiv.org/abs/2601.18642v1), [review](https://www.themoonlight.io/en/review/fademem-biologically-inspired-forgetting-for-efficient-agent-memory). The detailed numbers come from third-party pages. No evidence the weights are learned; values online disagree. NOT: acting agent, trust, deaths.
13. **ACT-R memory for LLM agents** - "Human-Like Remembering and Forgetting in LLM Agents: An ACT-R-Inspired Memory Architecture", ACM, 2025, DOI 10.1145/3765766.3765803 [search summary only]. Activation = time decay + similarity + noise, with a recall threshold - [ACM](https://dl.acm.org/doi/10.1145/3765766.3765803). A close cognitive ancestor of our "sim - age" score. NOT seen: learned weights, survival test.
14. **SuperLocalMemory** - "SuperLocalMemory: Privacy-Preserving Multi-Agent Memory with Bayesian Trust Defense Against Memory Poisoning", Varun Pratap Bhardwaj, 2026, arXiv 2603.02240 [search summary only]. Beta-Binomial trust per source; sources that keep failing checks lose influence on retrieval. Self-reported: trust gap 0.90, 72% trust drop for sleeper attacks, NDCG@5 +104% with re-ranking - [arXiv](https://arxiv.org/abs/2603.02240). **Our trust = (good+1)/(total+2) is the mean of a Beta(1,1)-Binomial, so the trust formula is standard, not new.** NOT: acting game agent, deaths, learned weight on trust.

### Inferences
- Honest difference in one line: others learn weights for dialogue QA or LLM task success; ours fits them on labelled danger from other lives, adds prediction-error surprise and source trust, and measures deaths of an acting character.
- Our weights are trained to **predict danger (recall)**, not to choose what to keep. The gain in forgetting is a transfer effect. TokenWorth and MemCon learn from task outcome directly; a reviewer may ask why we do not.
- Useful missing baselines for our paper: a TraceRetain-style linear score with searched weights, and LRU/LFU.

### Gaps
- Main results table of Learn to Memorize; OSL-MR numbers; learned weight values in 2606.12945 and TraceRetain; full author lists of 9, 10, 11, 13.

## Which works test retention / forgetting under a small slot budget in an acting agent or RL setting?

### Takeaway
Bounded memory in RL is an old topic: oldest-out, random, reservoir, surprise and learned policies have all been tried. Evicting what receives least attention is also known, from LLM caches (H2O, 2023). The mix of about 16 event slots, a danger world and deaths was not found.

### Cited Findings

15. **Forgetting Enhances Episodic Control With Structured Memories**, Annik Yalnizyan-Carson, Blake A. Richards, Frontiers in Computational Neuroscience 16:757244, 2022, DOI [10.3389/fncom.2022.757244](https://doi.org/10.3389/fncom.2022.757244) **[read page, via PubMed Central]**
    - Does: episodic-control agent in mazes; memory capped at a share of all states (75% = 300 entries of 400); replaces the least recently updated entry, or a random one - [PubMed Central PMC8991683](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8991683/)
    - Result: with structured state codes, keeping 60-70% of memory was best in most mazes and beat unlimited memory; 25% hurt almost everywhere; **random forgetting always hurt**; oldest-out was good because it kept bottleneck and near-reward states - [PubMed Central](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8991683/)
    - NOT: learned or attention-based eviction, surprise, danger. **Contrast for us:** oldest-out worked there since an entry is refreshed on each visit; in our world rare dangers are the old ones, so oldest-out loses them.

16. **"Integrating Episodic Memory into a Reinforcement Learning Agent using Reservoir Sampling"**, Kenny J. Young, Shuo Yang (search listing), Richard S. Sutton, 2018, arXiv 1806.00540 [search summary only]. Fixed number of past states; learns online which states are worth keeping (weighted reservoir) - [arXiv](https://arxiv.org/abs/1806.00540). Check the second author's name in the PDF. **Earliest "learn what to keep in n slots in RL" found.** NOT: trust, sharing, deaths.

17. **"A Machine with Short-Term, Episodic, and Semantic Memory Systems"**, Taewoon Kim et al., AAAI 2023, DOI 10.1609/aaai.v37i1.25075 [search summary only]. Deep Q-learning decides whether each short-term memory is forgotten or moved to episodic or semantic memory; capacities 1, 2, 4, 8, **16**, 32; RL beats all three baselines - [AAAI](https://ojs.aaai.org/index.php/AAAI/article/download/25075/24847), [code](https://github.com/humemai/agent-room-env-v1). Reward = answering questions. NOT: danger, trust, surprise. **Same slot sizes as ours: must be cited.**

18. **"Experience Selection in Deep Reinforcement Learning for Control"**, Tim de Bruin, Jens Kober, Karl Tuyls, Robert Babuska, JMLR 19(9):1-56, 2018 [search summary only]. Studies which experiences to retain and to sample, using age, TD error (surprise) and exploration strength; the choice matters most for small buffers - [JMLR](https://jmlr.org/papers/volume19/17-131/17-131.pdf). Replay for training, not recall while acting.

19. **"Selective Experience Replay for Lifelong Learning"**, David Isele, Akansel Cosgun, AAAI 2018, arXiv 1802.10269 [search summary only; first names unverified]. FIFO buffer plus a selective long-term memory; a later paper says distribution matching was the best variant - [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/11595), [later paper](https://arxiv.org/pdf/1809.07803). The tested criteria (surprise, reward, coverage) and that surprise did poorly are [unverified].

20. **"Prioritized Experience Replay"**, Tom Schaul et al., ICLR 2016, arXiv 1511.05952 [search summary only]. Replays high-TD-error (surprising) events more; better on 41 of 49 Atari games, median 48% -> 106% - [arXiv](https://arxiv.org/pdf/1511.05952). About replay order, not about what to delete (oldest-out storage: [unverified]).

21. **Neural Episodic Control**, Pritzel et al., ICML 2017, PMLR 70:2827-2836, and **Model-Free Episodic Control**, Charles Blundell et al., 2016 [search summary only]. Nearest-neighbour lookup in a memory; NEC uses a learned embedding and a kernel - [PMLR](https://proceedings.mlr.press/v70/pritzel17a.html), [MFEC](https://www.gatsby.ucl.ac.uk/~ucgtcbl/papers/BluUriPriLiRudLeiRaeWieHas2016a.pdf). Least-recently-used overwriting: [unverified].

22. **H2O** - "H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models", Zhenyu Zhang, Ying Sheng, Tianyi Zhou, Tianlong Chen, Lianmin Zheng, Ruisi Cai, Zhao Song, Yuandong Tian, Christopher Re, Clark W. Barrett, Zhangyang Wang, Beidi Chen, NeurIPS 2023, arXiv 2306.14048 [search summary only]. Keeps recent tokens plus those with high accumulated attention, evicts low scorers; 5-10x smaller cache with similar accuracy on most tasks - [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6ceefa7b15572587b78ecfcebb2827f8-Abstract-Conference.html). **Our "sum of attention received, drop the lowest" is the same idea at the level of life events. Say so.**

23. **"Not All Memories are Created Equal: Learning to Forget by Expiring"** (Expire-Span), Sukhbaatar et al., ICML 2021, arXiv 2105.06548 [search summary only]. Each memory gets a learned expiry date - [PMLR](https://proceedings.mlr.press/v139/sukhbaatar21a/sukhbaatar21a.pdf). **Attendre** (arXiv 2401.04881) tests Least Recently / Least Frequently *Attended* eviction in memory transformers - [arXiv](https://arxiv.org/pdf/2401.04881) [search summary only].

24. **"Worth Remembering: Surprise-Gated Robot Episodic Memory"**, Gorlo, Wise, Speranzon, Carlone, June 2026, arXiv 2606.03787 [search summary only]. Bayesian surprise decides what a robot stores; at least +12% on long-horizon question answering; beats uniform and random storage at the same budget - [arXiv](https://arxiv.org/html/2606.03787v1). NOT: learned weight on surprise, oldest-out baseline (not seen), acting safely. **Prior evidence for surprise as a retention signal.**

25. **"Learning to Forget -- Hierarchical Episodic Memory for Lifelong Robot Deployment"**, Leonard Baermann, Joana Plewnia, Alex Waibel, Tamim Asfour, 2026, arXiv 2604.11306 [search summary only]. LLM relevance rules changed by user feedback; memory -45%, query compute -35%, same QA accuracy; 20.5 h of robot recordings - [arXiv](https://arxiv.org/abs/2604.11306).

26. **"Titans: Learning to Memorize at Test Time"**, Ali Behrouz, Peilin Zhong, Vahab Mirrokni, Dec 2024, arXiv 2501.00663 [search summary only]. Surprise (gradient) decides what is written, decay forgets, attention is the short-term part - [arXiv](https://arxiv.org/pdf/2501.00663). Memory lives in network weights, not in readable events.

27. **"What Should an Agent Remember? Disentangling Retention from Retrieval in Bounded-Memory Evaluation"**, Juli Huang, 2026, arXiv 2610.00366 [search summary only]. Under a bounded recency memory all 319 failures came from eviction, none from ranking; a better retriever cannot bring back what was deleted; advises reporting retention and recall apart - [arXiv](https://arxiv.org/abs/2610.00366), [PREreview](https://prereview.org/reviews/23180253). **Supports our split result (attention helps forgetting, not recall).** It tests no better retention rule; we do.

28. **"How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior"**, ACL 2026 (2026.acl-long.27), arXiv 2505.16067 [search summary only; authors not seen]. Agents copy what they retrieve (correlation 0.52-0.91), so bad records spread; selective adding + deletion gives +10% absolute on average - [ACL Anthology](https://aclanthology.org/2026.acl-long.27/), [arXiv](https://arxiv.org/pdf/2505.16067), [alphaXiv](https://www.alphaxiv.org/overview/2505.16067v1). Explains why a trust filter matters when recall = copying.

**Game characters**
29. **"MineNPC-Task: Task Suite for Memory-Aware Minecraft Agents"**, 2026, arXiv 2601.05215 [search summary only]. GPT-4o on 44 tasks / 216 subtasks, about 33% subtask failure; players ask for longer-lasting memory - [arXiv](https://arxiv.org/html/2601.05215v1). NOT: forgetting rule, learned weights, deaths.
30. One search for NPC + learned forgetting returned mostly blogs and vendor pages, and no research paper with learned forgetting for NPCs.

### Inferences
- The softmax changes nothing for a single query's ranking; it matters for eviction only because attention is normalised per tile and then summed (memories about the same tile compete). An ablation "same linear score, no softmax" would show whether *attention* or just *a good score* gives 37.4 -> 16.9.
- Our own `conclusion/level_11/paper.md` says forgetting the *least surprising* memory "works as well: surprise is the simplest good rule". So the honest headline is "do not forget by age", with attention as one good way. Since surprise-based retention has prior work (16-20, 24), the paper must say this openly.

### Gaps
- No direct published test of least-attended vs surprise vs oldest eviction in an acting agent was found. Not proof of absence.
- How Isele & Cosgun's surprise criterion scored; how Young et al. compare numerically.

## Is there prior evidence that nearest-neighbour or recency retrieval beats sophisticated learned memory?

### Takeaway
Yes for nearest-neighbour / plain similarity: several independent areas report it, so our negative result is expected, not odd. For pure recency the evidence is mixed: it usually loses when old facts matter.

### Cited Findings
- **"Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought"**, Zhengye Bao, Shengtao Zhang, Haokai Zhang, Shiqi Lou, Muning Wen, Minnan Luo, Oct 2026, arXiv 2610.30755: dense retrieval + reranking over raw history ranks first in 6 of 7 benchmark-model settings (LoCoMo, LongMemEval, MEME, MemoryAgentBench); on LongMemEval the lead is only 0.13 points; the authors limit it to offline conversation tests - [arXiv](https://arxiv.org/abs/2610.30755) [search summary only]
- **"Rethinking Predictive Modeling for LLM Routing: When Simple kNN Beats Complex Learned Routers"**, Yang Li, May 2025, arXiv 2505.12601: tuned kNN matches or beats learned routers, explained by locality (near inputs behave alike) - [arXiv](https://arxiv.org/pdf/2505.12601) [search summary only]. **The best explanation to cite for our result.**
- **VINN** - "The Surprising Effectiveness of Representation Learning for Visual Imitation", Pari et al., RSS 2022, arXiv 2112.01511: nearest-neighbour lookup over demonstrations works as a robot policy with no learned behaviour model - [RSS](https://www.roboticsproceedings.org/rss18/p010.html) [search summary only]
- **TokenWorth** (above): under tight budgets several lifelong-memory methods add little over simple retrieval or no memory - [arXiv](https://arxiv.org/abs/2610.26453) [search summary only]
- **Memanto**, 2026, arXiv 2604.22085: extra graph overhead gives diminishing gains over good semantic retrieval; cites ENGRAM's finding that simple dense retrieval can match complex designs - [arXiv](https://arxiv.org/pdf/2604.22085) [search summary only]
- **"Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents"**, 2026, arXiv 2608.15008: 11 memory types, 4 benchmarks, 26 metrics; no single winner, the best one flips between settings - [arXiv](https://arxiv.org/html/2608.15008v1) [search summary only]
- Counter-evidence: SimpleMem (arXiv 2601.02553) reports 76.87% on LongMemEval-S vs Mem0 59.81% and full context 39.57% - [arXiv](https://arxiv.org/pdf/2601.02553); CMI-Mem (arXiv 2607.20553) says RAG generally loses to RL-trained memory - [arXiv](https://arxiv.org/pdf/2607.20553); ACAN beats the fixed score - [PubMed Central, read](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092450/)
- Recency: with a fixed keep budget it holds 0.368 of gold evidence vs 0.770 learned - [arXiv 2606.12945](https://arxiv.org/abs/2606.12945v1); 31.3 vs 46.8 for query-based selection - [arXiv 2610.00366](https://arxiv.org/html/2610.00366); but FIFO ties the fixed-weight score on clean ALFWorld (190/200) - [TraceRetain](https://arxiv.org/html/2606.29178) [all search summary only]

### Inferences
- Copying the nearest wins when memories are honest and similar tiles share outcomes; weighing helps when records conflict or lie. This fits our numbers (-2.6 points honest, +9.0 with two liars) and the experience-following result (28).
- Averaging over many memories blurs a rare fear with many safe events; a single copy does not. This is our own explanation, not a cited finding.

### Gaps
- No paper found that pits 1-nearest copying against softmax attention over the *same* memories in a danger task. That comparison is ours, but small.

## Does any work measure memory quality in deaths or safety outcomes?

### Takeaway
Yes for driving (collision rate) and robots (falls): "nobody measures safety" would be **false**. Not found: deaths per life as the score for comparing *what to forget*.

### Cited Findings
- **Agent-Driver** - "A Language Agent for Autonomous Driving", Jiageng Mao et al., COLM 2024, arXiv 2311.10813: removing experience memory clearly raises the collision rate; the whole system claims over 30% fewer collisions - [arXiv](https://arxiv.org/pdf/2311.10813v4) [search summary only]
- **DiLu** - "DiLu: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models", ICLR 2024, arXiv 2309.16292: LLM driver with an experience memory, works with as few as 40 items; score details not found - [ICLR](https://proceedings.iclr.cc/paper_files/paper/2024/file/93c936b9e492def9c00782cab79dbc6d-Paper-Conference.pdf) [search summary only]
- **"When Does Experience Memory Help Closed-Loop LLM Driving Agents? A Controlled Evaluation with Resampled Warmup Pools, Token-Matched Fillers, and Audited Baselines"**, Yingxin Jia, Xuanyi Li, Oct 2026, arXiv 2610.27714: measures collision-free rate; both retrieval memories beat no-memory in only **1 of 10** memory pools (sign test p=0.011); a single lucky pool would have shown a false gain; HighwayEnv with a weak planner only - [arXiv](https://arxiv.org/abs/2610.27714v1) [search summary only]. **Method lesson: resample lives and seeds, and never report one lucky memory pool.**
- **FEMA** - "Learning From Failures: Efficient Reinforcement Learning Control with Episodic Memory", Chenyang Miao (other authors not seen), March 2026, arXiv 2603.07110: stores short failure episodes, recalls similar ones to steer robots from falls and collisions; MuJoCo with SAC, PPO, CrossQ; numbers not found - [arXiv](https://arxiv.org/abs/2603.07110) [search summary only]. NOT seen: learned weights on age/surprise/trust, sharing, comparison of forgetting rules.
- **Intrinsic Fear** - "Combating Reinforcement Learning's Sisyphean Curse with Intrinsic Fear", Zachary C. Lipton et al., 2016, arXiv 1611.01211: DQN *forgets* catastrophes once they become rare and then repeats them; a danger model fixes this; in the toy Adventure Seeker, all its agents stop dying within 14 runs - [arXiv](https://arxiv.org/abs/1611.01211) [search summary only]. **The classic statement of our problem: rare dangers are forgotten first.** NOT: a readable event memory or slots.
- LimSim++ (arXiv 2402.01246): driving score 37.8% higher with memory than without - [arXiv](https://arxiv.org/pdf/2402.01246) [search summary only]

### Inferences - honest gap statements the paper can make
Safe to write (with "to our knowledge", after opening the PDFs of 1, 2, 3, 16, 17):
1. "Prior learned-retention work scores QA accuracy or task success; we did not find one that compares forgetting rules by how often an acting agent dies."
2. "We did not find one score with learned weights for similarity, age, prediction-error surprise and source trust that decides recall, forgetting and sharing together." (2606.12945 covers storing, forgetting and recall with one score; the addition is surprise, trust and sharing.)
3. "We report where learned attention fails: with honest memories, copying the nearest one is better, in line with kNN results elsewhere."
4. "The same weights help forgetting but not recall", in line with 2610.00366.

Do NOT write: first to learn memory weights; first learned forgetting; first to evict by attention; first to use surprise for retention; first Bayesian trust in shared memory; first to measure memory by safety.

### Gaps
- Two searches for game agents scored by deaths (NetHack, Minecraft, Crafter) found none. Absence in search is weak evidence.
- To close the open numbers, someone with arXiv access should open: 2606.29178, 2610.26453, 2606.12945, 1806.00540, Kim AAAI 2023, 2603.07110, 2508.16629.
