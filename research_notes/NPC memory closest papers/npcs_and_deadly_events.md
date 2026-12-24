# NPC and game-agent memory, and how agents remember deadly events (as of 24 December 2026)

How to read these notes:
- Labels: **FULL TEXT READ**, **PARTLY READ** (sections named), **ABSTRACT ONLY**. "Search summary only" means that a search tool described the paper and nobody opened it here.
- Text in quotation marks is copied from the paper, with its section. Everything else is a paraphrase. **[C]** = calculated here from the paper's numbers.
- The request spoke of "the claims below", but no list of claims arrived. The verdicts at the end of section 1 use the claims in the project's own README.
- "Not found" means not found in these papers and searches. It is not proof that nothing exists.
- "The project" = a grid-world NPC with a 16-slot memory, one attention score for recall and forgetting, trust in sources, and one LLM call per memory to write a rule.

## 1. How is NPC or agent memory usually evaluated? Is there work that measures what each part of the memory is worth, or deaths?

### Takeaway
NPC memory is mostly judged by believability, questions and user studies; agent memory by task success. **Switching memory parts off one by one, and comparing forgetting rules under a fixed limit, have both been done before. In the papers read, nobody measured forgetting rules by how often the agent dies.** That narrower claim is the safe one.

### Cited Findings

#### Reading level of every paper

| Paper (as printed on the source) | Year, venue on the source | Label |
|---|---|---|
| Dilan Mian, Jeremy Bradbury, Yann-Gaël Guéhéneuc, Fabio Petrillo, Cristiano Politowski, [LLM-based NPCs in Video Games: A Systematic Mapping Study](https://arxiv.org/abs/2611.05427) | 2026, accepted manuscript, IEEE Transactions on Games (Early Access), DOI 10.1109/TG.2026.3733302 | FULL TEXT READ |
| Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, Michael S. Bernstein, [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | 2023, UIST '23, DOI 10.1145/3586183.3606763 | PARTLY READ: all of sections 1-9; appendices not read |
| Zachary C. Lipton, Kamyar Azizzadenesheli, Abhishek Kumar, Lihong Li, Jianfeng Gao, Li Deng, [Combating Reinforcement Learning's Sisyphean Curse with Intrinsic Fear](https://arxiv.org/abs/1611.01211) | arXiv 2016, version 8 of 2018; no venue printed | FULL TEXT READ |
| Mohammed Alshiekh, Roderick Bloem, Rüdiger Ehlers, Bettina Könighofer, Scott Niekum, Ufuk Topcu, [Safe Reinforcement Learning via Shielding](https://arxiv.org/abs/1708.08611) | arXiv 2017; no venue printed | FULL TEXT READ |
| William Saunders, Girish Sastry, Andreas Stuhlmüller, Owain Evans, [Trial without Error: Towards Safe Reinforcement Learning via Human Intervention](https://arxiv.org/abs/1707.05173) | arXiv 2017; no venue printed | FULL TEXT READ |
| Tsung-Yen Yang, Michael Hu, Yinlam Chow, Peter J. Ramadge, Karthik Narasimhan, [Safe Reinforcement Learning with Natural Language Constraints](https://arxiv.org/abs/2010.05150) (check author order before citing) | arXiv, version 2 of 2021, "Preprint" | FULL TEXT READ (with supplement) |
| Alexander Pritzel, Benigno Uria, Sriram Srinivasan, Adrià Puigdomènech, Oriol Vinyals, Demis Hassabis, Daan Wierstra, Charles Blundell, [Neural Episodic Control](https://arxiv.org/abs/1703.01988) | arXiv 2017; no venue printed | FULL TEXT READ |
| Tom Schaul, John Quan, Ioannis Antonoglou, David Silver, [Prioritized Experience Replay](https://arxiv.org/abs/1511.05952) | "Published as a conference paper at ICLR 2016" | FULL TEXT READ (long score tables skimmed) |
| Blake A. Richards, Paul W. Frankland, [The Persistence and Transience of Memory](https://doi.org/10.1016/j.neuron.2017.04.037) | 2017, Neuron 94(6), 1071-1084 | ABSTRACT ONLY (from PubMed; no legal free full text found) |
| Pranath Reddy, [Selective Memory Retention for Long-Horizon LLM Agents](https://arxiv.org/abs/2606.29178) ("TraceRetain") | 2026, ICML 2026 **workshop** "Continual Adaptation at Scale" | FULL TEXT READ |
| Nusrat Jahan Lia, Aritra Mazumder, [Learning What Not to Forget](https://arxiv.org/abs/2606.20954) ("LRE") | 2026, arXiv v2 | PARTLY READ: all of sections 1-7; appendices not read |
| Chen Shen, [What Eviction Destroys](https://arxiv.org/abs/2609.08279) | 2026, COLM 2026 Workshop on Context Beyond the Window | PARTLY READ: sections 1-6; appendices not read |
| Xiangchen Cheng and nine others, [AgenticSTS: A Bounded-Memory Testbed for Long-Horizon LLM Agents](https://arxiv.org/abs/2607.02255) | 2026, arXiv v1 | PARTLY READ: all of sections 1-9, limitations, appendix A; appendices B and C only in part |
| Alexis Fox, Junlin Wang, Paul Rosu, Bhuwan Dhingra, [PRO-LONG: Programmatic Memory Enables Long-Horizon Reasoning](https://arxiv.org/abs/2607.20064) | 2026, arXiv v3 | FULL TEXT READ (prompts skimmed) |
| Zimu Xu, [Long-Lived Characters, Local Inference](https://arxiv.org/abs/2609.18935) | 2026, arXiv v1 | PARTLY READ: all of sections 1-10; appendices not read |
| Piero Molino, Patrick John Chia, Federico Bianchi, Jonathan P. Chen, Paul Szerlip, [GARP: Real-Time Generative Agents on Local Hardware in a Game Engine](https://arxiv.org/abs/2611.11064) | 2026, arXiv v1 | FULL TEXT READ |
| Yun Shen, Ming Shen, Tianjun Yao, [CoMem: Learning to Anticipate Failures from Retrieved Experience](https://arxiv.org/abs/2610.25790) | 2026, arXiv v1 | PARTLY READ: sections 1-6; appendix not read |
| Bin Hu, Chenyang Zhao, Pu Zhang, Zihao Zhou, Yuanhang Yang, Zenglin Xu, Bin Liu, [Enabling Intelligent Interactions between an Agent and an LLM](https://arxiv.org/abs/2306.03604) ("When2Ask"; check author order before citing) | "Published as a conference paper at RLC 2024" | PARTLY READ: sections 1-6; appendix not read |
| Christophe D. Hounwanou, John Emeka Eze, Yaé U. Gaba, [Policy-Invariant Reward Shaping from LLM Feedback](https://arxiv.org/abs/2608.18008) | 2026, arXiv v1 | FULL TEXT READ |
| Martin Braas Andreasen, Lukas Esterle, [Fixed-Persona SLMs with Modular Memory](https://arxiv.org/abs/2511.10277) | 2025, arXiv v1 (AAAI copyright line) | FULL TEXT READ |
| Pengfei Du, [Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers](https://arxiv.org/abs/2603.07670) | 2026, arXiv v1 | PARTLY READ: sections 1-9; anything after 9.9 not read |

#### How NPC memory is judged
- The mapping study covers 42 papers from January 2022 to February 2026. Short-term memory is in 25 (60%), long-term memory in 13 (31%), reflection in 16 (38%) (Table IV) — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- 19 of 42 papers run ablations; "16 papers include no baseline of any kind" (RQ5) — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- "Researchers lack a shared LLM-based NPC believability benchmark, and papers use incompatible scales" (RQ10). User studies have "medians of n ≈ 25–30, often university students" — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- Deaths are not named as a measure in that study — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- Generative Agents **did switch parts off**. 100 people ranked answers to 25 interview questions. TrueSkill: full 29.89; no reflection 26.88; no reflection or planning 25.64; human crowdworker 22.95; nothing 21.21 (section 6) — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- That ablation only changed how the *same* recorded life was used to answer questions; the ablated agents did not live again. So it measures answers, not consequences (section 6) — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- Its recall score adds recency, importance and relevance: "In our implementation, all αs are set to 1" (section 4.1). Nothing is ever deleted — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- GARP has four hand-set weights: 6.0 importance, 3.0 similarity, 0.5 recency, 1.5 emotion. It admits: "We did not test believability with human raters, isolate the effect of each subsystem, or compare model sizes under matched conditions" (section VII) — [Molino et al. 2026](https://arxiv.org/abs/2611.11064)
- The persona paper tests an NPC's memory with 30 dialogues and 30 look-up questions per model (keyword recalled or not). There are no players and no consequences — [Andreasen and Esterle 2025](https://arxiv.org/abs/2511.10277)

#### How agent memory is judged, part by part
- **AgenticSTS** is the closest game study of "what is each layer worth?". In the roguelike card game Slay the Spire 2 each memory layer can be switched off. Ten games per cell: no stores 3/10 wins, full prompts 4/10, with skill layer 6/10, with skills **and** episodic memory 6/10 — [Cheng et al. 2026](https://arxiv.org/abs/2607.02255)
  - The authors call it "directional rather than statistically decisive (Fisher exact p ≈ 0.37)" (abstract). Adding episodic memory changed nothing at this difficulty — [Cheng et al. 2026](https://arxiv.org/abs/2607.02255)
  - It measures wins and a progress score. It does not compare forgetting rules, and all three non-zero results use one model; the other two models won 0/5 with and without memory — [Cheng et al. 2026](https://arxiv.org/abs/2607.02255)
- Du's survey proposes four layers of measures (task success, memory quality, efficiency, governance) and asks that "Ablation studies should isolate the write policy, the retrieval strategy, and the compression module" (section 5.5) — [Du 2026](https://arxiv.org/abs/2603.07670)
- The same survey says "Nobody evaluates forgetting well. Only MemoryAgentBench tests selective forgetting explicitly" (section 5.4) — [Du 2026](https://arxiv.org/abs/2603.07670). Papers published after it do compare forgetting rules; see next.

#### Forgetting rules compared under a fixed limit (closest prior art for the project's main result)
- **TraceRetain** compares nearly the same set of rules as the project: oldest first, least recently used, least often used, random, time decay, unlimited, and a linear score whose weights are fixed or searched. The lowest score is evicted at 50 slots — [Reddy 2026](https://arxiv.org/abs/2606.29178)
  - Clean household tasks (ALFWorld), 100 tasks, seed 42: learned score 97-99, unlimited 99, oldest-first 97, LRU 96, random 96, no memory 88. The rules cannot be told apart — [Reddy 2026](https://arxiv.org/abs/2606.29178)
  - With 75% injected bad memories: searched weights 97, unlimited 95, oldest-first 94, no memory 88. The share of useful memories recalled falls from 15.8% to 3.8% for oldest-first and stays at 16.9% → 16.6% for the searched weights — [Reddy 2026](https://arxiv.org/abs/2606.29178)
  - Own conclusion: the method "only differentiates from cache heuristics when streams contain noise" (abstract). One model, some conditions with one seed, and noise built to favour the method (section 6) — [Reddy 2026](https://arxiv.org/abs/2606.29178)
- **LRE** learns with a tiny logistic regression which steps to keep. On AppWorld at 2,048 tokens: 41.1% success, oldest-first 34.5%, LLM summaries 26.2%, everything kept 44.0%. Oldest-first needs 30.6 steps per task, LRE 21.8 — [Lia and Mazumder 2026](https://arxiv.org/abs/2606.20954)
  - Not tested on "collaborative multi-agent systems, or environments with rapidly changing external state" (section 7) — [Lia and Mazumder 2026](https://arxiv.org/abs/2606.20954)
- **What Eviction Destroys** puts the lost evidence back and asks again. With an 80k-token limit, 60-73% of the repairable errors came from deletion rather than bad recall; at 8k it is 100% for all four rules. Dialogue questions only; no difference between rules was found at equal accuracy — [Shen 2026](https://arxiv.org/abs/2609.08279)
- **Prioritized Experience Replay** already suggested the project's core idea in 2016, as future work: "Considerations that help determine which transitions to replay are likely to also be relevant for determining which memories to store and when to erase them" (section 6). It did not test it — [Schaul et al. 2016](https://arxiv.org/abs/1511.05952)
  - It also warns that "Erasing is a more final decision than reducing the replay probability, thus an even stronger emphasis of diversity may be necessary" (section 6) — [Schaul et al. 2016](https://arxiv.org/abs/1511.05952)
  - Surprise is the size of the prediction error. Surprise-based replay beat uniform replay on 41 of 49 Atari games — [Schaul et al. 2016](https://arxiv.org/abs/1511.05952)
- **Neural Episodic Control** reads memory with normalised similarity weights, i.e. attention over episodes, and deletes the item that least recently appeared as a neighbour. Only similarity counts: no age, surprise or trust. Up to 500,000 memories per action. The deletion rule is not compared with others; the measure is game score — [Pritzel et al. 2017](https://arxiv.org/abs/1703.01988)

#### How agents remember and avoid deadly events
- **Intrinsic Fear** is the best source for "an agent that forgets a danger dies there again". Large penalties are not enough: "as soon as the catastrophic trajectories are flushed from the replay buffer, the updated Q-function ceases to discourage revisiting these states" (section 1) — [Lipton et al. 2018](https://arxiv.org/abs/1611.01211)
  - Remedy: a separate store that "never forgets danger states, which is possible due to the infrequency of catastrophes", plus a learned fear model — [Lipton et al. 2018](https://arxiv.org/abs/1611.01211)
  - It counts catastrophes and deaths. In the toy game Adventure Seeker all fear agents stop dying within 14 runs. In Asteroids there are fewer catastrophes and more reward; in Seaquest a similar catastrophe rate with more reward — [Lipton et al. 2018](https://arxiv.org/abs/1611.01211)
  - **Counter-evidence:** replaying catastrophes more often, without a fear model, "did not improve over the DQN" (section 5) — [Lipton et al. 2018](https://arxiv.org/abs/1611.01211)
  - Dangers never expire there; a changing world is not tested — [Lipton et al. 2018](https://arxiv.org/abs/1611.01211)
- **Human Intervention** measures deaths per frame. In Road Runner a blocker trained on human vetoes cuts them from 0.005 to 0.0001 — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
  - It also sees re-learning by dying: "the agent had to periodically cause catastrophes to re-learn how bad they are" (section 1.2) — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **Shielding** filters unsafe actions using a formal rule and an abstract model. The knowledge is given, not learned from deaths — [Alshiekh et al. 2017](https://arxiv.org/abs/1708.08611)
- **Natural Language Constraints** (HazardWorld) tells the agent the danger in true human text. In grids of 13×13 cells with lava and water, and in a robot world, it counts constraint violations: up to 11 times more reward and 1.8 times fewer violations. No false text, no memory of deaths — [Yang et al. 2021](https://arxiv.org/abs/2010.05150)
- **PRO-LONG** lets an LLM play five NetHack lives on the same dungeon and keep its complete log after each death. Best of five lives: 24.5% progress with the log, 13.5% without (GPT-5.6, n = 10). With only one life the gain is modest. It measures progress, not repeated deaths — [Fox et al. 2026](https://arxiv.org/abs/2607.20064)
- **CoMem** keeps separate stores of successes and failures and predicts likely failures before the first try, on mathematics, code and questions. LiveCodeBench: base 41.00, Reflexion 50.44, CoMem 59.67. No game, no deaths, no memory limit — [Shen et al. 2026](https://arxiv.org/abs/2610.25790)
- Richards and Frankland argue, according to PubMed, that forgetting "enhances flexibility, by reducing the influence of outdated information on memory-guided decision-making", and that "the goal of memory is to optimize decision-making" (abstract) — [DOI 10.1016/j.neuron.2017.04.037](https://doi.org/10.1016/j.neuron.2017.04.037)

### Inferences

**Verdicts on the README claims**

| README claim | Verdict | Wording that the evidence supports |
|---|---|---|
| No comparison was found of what forgetting costs an agent that can die | **Holds only with "in deaths"**. Comparisons of forgetting rules exist (TraceRetain, LRE, What Eviction Destroys) in task success and answers | "Forgetting rules have been compared by task success and by answers. We found no comparison in deaths." |
| One score for recall and for forgetting | **Not new as an idea** (Schaul et al. 2016 suggest it). TraceRetain uses a learned linear eviction score but recalls by similarity alone | "Suggested in 2016; we test it where a lost memory can kill." |
| NPCs are judged by believability; we ask what each part is worth | **Half right.** Believability dominates, but ablation is common (19 of 42), and AgenticSTS and Generative Agents switch parts off | "Parts have been switched off before, for believability or wins. We do it for deaths and choices, in many runs." |
| Memories are stored without checks; we test liars | **Supported as a named gap**, see section 2. The mapping study lists one system with "trust vectors and event-driven memory decay", so trust with decay in NPCs is not new | "Named as a risk, rarely measured." |
| Learn how far to trust one's own LLM; curve of how good an LLM must be | **No contrary paper in this set**, see section 2. The sister note `llm_rules_and_learned_reliance.md` covers this question and must be used too | "The mapping study asks for such a curve for dialogue; ours is for danger rules." |

- **Why the project sees large gaps between forgetting rules and TraceRetain does not.** Plausible reasons: ALFWorld is near its ceiling (88% without memory); its agent is a strong LLM; a missing memory costs a retry, not a life; and there were 50 slots, not 16. The paper should discuss this openly, because a reviewer will ask. It is an explanation, not a tested result.
- **"Never forget danger" is the obvious rival.** It is Intrinsic Fear's design, and the project's own "safe events first" rule is similar. That rule has the fewest deaths (16.0 against 17.8) but does worse after the world changes (62.1% against 71.2% success). This trade-off fits Richards and Frankland's argument about flexibility, and is probably a more original message than "fewest deaths".
- Intrinsic Fear shows that remembering a death is not enough: the agent must also recognise the approach to it. The project should say how its similarity term does this.

### Gaps
- No paper was found that counts deaths under different forgetting rules. Searches: agent memory with Crafter, MiniGrid, NetHack, roguelike, survival, eviction, LRU and FIFO.
- Richards and Frankland 2017 was not read beyond the abstract. Do not cite details of its models.
- Found by search but **not read**: SF-AMS (2607.22562, strategic forgetting), OSL-MR (2606.10616, learned retention), a memory-repair paper for poisoned agents (2610.13267), MemoryAgentBench, MaRS/FiFA (Alqithami 2025, which compares eviction in simulated generative agents according to [Shen 2026](https://arxiv.org/abs/2609.08279)). MaRS/FiFA is the most important one to read next, because it is about generative agents.
- The trust system named by the mapping study (Shaikh et al., "Orchestrating Adaptive AI") was not read.

## 2. What do surveys name as open problems for NPC memory that a bounded memory with learned weights would address?

### Takeaway
Two surveys name long-term memory, forgetting and evaluation as open. The best fits are "learning to forget", bad memories that reinforce themselves, and missing cost numbers. **Most NPC problems they name concern dialogue and staying in character, which the project does not test.**

### Cited Findings

**NPC survey** — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- Open problems by number of papers (Table VIII): evaluation validity 33, hallucination 26, latency 24, controllability 23, personalisation across sessions 22, long-term memory consistency 19, dataset gaps 16, multi-agent dynamics 10, safety 8, memory for large populations 8.
- "Every paper that attempts cross-turn memory acknowledges that context windows fill, summarisation loses detail, and LLM-based NPCs eventually contradict themselves." (section IV-A)
- "the main bottleneck for believable LLM-based NPCs may no longer be dialogue generation itself, but memory persistence and identity maintenance over time" (section IV-A)
- "long-term cross-session memory remains the most critical unsolved problem" (conclusion)
- "hybrid designs offer the clearest path to commercial viability, yet only two papers in this corpus test them" (conclusion). Its Table III counts two papers that combine RL and an LLM.
- On NPCs that talk to each other, for example "gossip, alliances, and player-driven plot", it says this "remains unexplored" in narrative games (section IV-A).
- Swapping in a smaller model "introduces a quality tradeoff that no reviewed paper measures directly" (section IV-B).
- Memory must fit in the save file, and "RAG only helps if the retrieval step already knows what the player is trying to do" (section IV-D).

**Agent-memory survey** — [Du 2026](https://arxiv.org/abs/2603.07670)
- "Forgetting is not a bug; it is a feature—essential for robustness, privacy, and efficiency. Yet current systems handle it crudely: hard time-based expiration, storage-limit eviction, or nothing at all." (part "Learning to forget")
- "The research problem is to learn selective forgetting policies that maximize long-term utility under safety and compliance constraints." (same part)
- Open questions include "how to estimate memory importance without future-sight" and "how to guarantee that safety-critical records survive the process" (section 9.1).
- "The central risk of reflective memory is self-reinforcing error" (section 4.3). An agent that wrongly believes something is bad avoids it forever and never finds out.
- It asks for source attribution and contradiction detection (section 7.3), and for "uncertainty quantification (decay confidence over time without confirming evidence)" (part "Trustworthy reflection").
- It warns about the very approach used here: "Learned forgetting could delete safety-critical information. Policies trained on one task distribution may fail to transfer." (section 4.5)

**Single papers that name the same gaps**
- Recall "could be enhanced" by "fine-tuning the relevance, recency, and importance functions that compose the retrieval function" (section 8.2) — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- They name "memory hacking", where a conversation convinces an agent "of the existence of a past event that never occurred" (section 8.2). They do not test it — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- "Need decay rates and memory consolidation parameters are hand-tuned", and "We have not measured memory drift over weeks of simulated time" (section VII) — [Molino et al. 2026](https://arxiv.org/abs/2611.11064)
- In GARP, "Four near-duplicate notes about coffee outweighed a single note about a party" — [Molino et al. 2026](https://arxiv.org/abs/2611.11064)
- Contradictory reports are listed as future work for long-lived game characters — [Xu 2026](https://arxiv.org/abs/2609.18935)
- Search summary only: a Brazilian mapping study of memory for game agents (113 works) is said to find explicit forgetting and crowd-agent memory almost empty — [SBGames 2026](https://sol.sbc.org.br/index.php/sbgames/article/view/45411)

### Inferences

| Named problem | Does the project address it? |
|---|---|
| Learn what to forget (Du) | **Yes, directly**, in a small world |
| Hand-set weights (Park; Molino) | **Yes**: weights are learned in practice lives. Learned weights as such are not new (TraceRetain, LRE) |
| False memories, sources, contradictions (Park; Du; Xu) | **Partly**: lying neighbours with learned trust. "Memory hacking" of an LLM by conversation is a different attack |
| Self-reinforcing wrong beliefs (Du) | **Relevant and worth a test**: does an NPC that wrongly fears a safe thing ever correct itself? |
| How good must the model be? (Mian) | **Partly**: a curve for writing rules, not for dialogue |
| Memory for many NPCs, save files (Mian) | **Argument only**: 16 slots are small and easy to save. No many-NPC test exists |
| Staying in character over sessions (Mian) | **No.** Do not claim it |

- Practical uses that the evidence supports as *plausible*: background characters with a fixed memory cost; NPCs that spread rumours and can be lied to; bots that must stop repeating a costly mistake after conditions change. None is demonstrated in a real game.

### Gaps
- No survey was found that asks for "bounded memory with learned weights" in those words for NPCs. The link is ours.
- The SBGames study could not be opened (host blocked), so it must not be quoted.
- **Do not cite this through the survey:** Du says that removing reflection made Generative Agents degrade "within 48 simulated hours". The sections read in Park et al. do not report this; their ablation only re-answered interview questions.

## 3. What evidence exists on the cost of calling an LLM at every step versus once per memory?

### Takeaway
There is good evidence that calling an LLM at every step is slow and often unnecessary: a learned "when to ask" rule cut calls by 82-95% in MiniGrid with about the same success. **No paper read compares "every step" with "once per memory" for an NPC**, so the project must measure that itself.

### Cited Findings

**Direct comparison in the same kind of world** — [When2Ask, Hu et al. 2024](https://arxiv.org/abs/2306.03604), Table 1, 500 test runs per environment

| MiniGrid task | Calls: every step | Calls: learned asking | Fewer calls [C] | Success: every step → learned |
|---|---|---|---|---|
| SimpleDoorKey | 25.78 | 4.24 | 84% | 100% → 100% |
| KeyInBox | 26.78 | 4.33 | 84% | 100% → 100% |
| RandomBoxKey | 30.26 | 3.61 | 88% | 94% → 95% |
| ColoredDoorKey | 61.96 | 3.29 | 95% | 49% → 83% |
| MovingObstacle | 39.49 | 6.94 | 82% | 94% → 92% |

- Asking only at fixed moments was cheapest (1.58-2.29 calls) but reached only 43-59% success. So **when** to ask matters, not only how often — [Hu et al. 2024](https://arxiv.org/abs/2306.03604)
- In the more realistic Habitat world: 7.99 calls and 35.6% final-stage success, against 1.00 call and 2.0% for fixed moments — [Hu et al. 2024](https://arxiv.org/abs/2306.03604)

**Time**
- "32 of 42 papers treat real-time feasibility as a concern, but only seven report numerical latency measurements" (RQ6). Cloud models take about 2.6-15 s per answer — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- Scoring every step with a local 14B model would need "roughly two LLM calls per environment step, extending training to weeks of wall clock", so it was switched off (section 4.7.2). Cached plans needed about 30 calls per seed. **That hybrid did not beat plain RL** (9.3% against 28.1% success, 3 seeds, training far too short) — [Hounwanou et al. 2026](https://arxiv.org/abs/2608.18008)
- GARP on a local 3B model: about 13 s per answer and about 130 chat calls per agent and simulated day. About 30 rate the importance of a memory, **once per memory**, and about 30 choose actions. Ten agents in sequence would need about 4.7 hours for one simulated day — [Molino et al. 2026](https://arxiv.org/abs/2611.11064)
- Reading one character's history afresh took 57.5 s on a laptop GPU. Updating only what changed took 3.5 s for eight changes, against an estimated 81.6 s for rebuilding — [Xu 2026](https://arxiv.org/abs/2609.18935)
- Looking up memories without an LLM is cheap: under 0.042 s with 1,000 entries, and under 0.03 s to swap one NPC's memory for another's. The full answers took 0.8-5.5 s, or 34.6 s for the compressed model — [Andreasen and Esterle 2025](https://arxiv.org/abs/2511.10277)

**Money and tokens**
- Generative Agents: 25 agents for two days cost "thousands of dollars in token credits" and took several days (section 8.2). It already rates importance once, when a memory is created (section 4.1) — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- Estimates per agent and simulated hour: Generative Agents about $25, Affordable Generative Agents about $0.75, Lyfe Agents about $0.50, GARP in the cloud about $0.04. The authors say these are "estimates from different configurations and pricing assumptions, rather than a controlled cost benchmark" — [Molino et al. 2026](https://arxiv.org/abs/2611.11064)
- "A title with one million daily active players generating 50 LLM-based NPC exchanges each produces 50 million API calls per day" and "No reviewed paper quantifies cost at player scale" (section IV-B) — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- 3 of 42 papers generate content before play, which removes the LLM from the running game — [Mian et al. 2026](https://arxiv.org/abs/2611.05427)
- Two public agents that resend their whole history used 66-90 times more fresh tokens per score point than the bounded agent, and won 0/5 and 0/5 against 6/10. The authors warn that it is "a comparison of shipped systems, not a controlled ablation of the memory contract" (section 7) — [Cheng et al. 2026](https://arxiv.org/abs/2607.02255)
- "None of the current benchmarks systematically report efficiency metrics alongside effectiveness" (section 5.4) — [Du 2026](https://arxiv.org/abs/2603.07670)

**Evidence against small memories**
- With a strong LLM that can search its log with code, a complete log beat a shortened one: 60.1-60.6 against 51.9, and 34.2 with none (ARC-AGI-3, best of five). It is expensive: about 150 million tokens, or $1,500, for the best run — [Fox et al. 2026](https://arxiv.org/abs/2607.20064)
- On household tasks 50 slots equalled unlimited memory, with 37-55% fewer steps than no memory — [Reddy 2026](https://arxiv.org/abs/2606.29178)

### Inferences
- **"Once per memory" is not a new principle.** Generative Agents and GARP rate each memory once with an LLM. The new part can only be *what* is written (a danger rule) and that its influence is learned.
- The honest case for a small memory is **cost per character, not better play**. The project's own numbers agree: unlimited memory dies 19.1 times per life, the 16-slot one 17.8.
- With one call per memory, calls grow with *new* experiences instead of time. The project already reports 20 calls instead of 703-881, but for an ideal reader. The paper should report the same for the real LLMs, with tokens and milliseconds.
- When2Ask must be cited wherever the paper discusses asking the LLM rarely, because it answers the question in MiniGrid itself.
- The README's "only +0.7 points" for the LLM over memory alone fits the unfavourable pilot of Hounwanou et al. A hybrid is not automatically better.

### Gaps
- No head-to-head test of "LLM every step" against "LLM once per memory" for NPC memory was found.
- No paper read gives costs from a **shipped** game. All figures are prototypes, estimates or single machines.
- When2Ask reports numbers of calls, not seconds or money, in the sections read. It used Vicuna 7B and 13B, which are old and small.

## 4. Which honest limits apply when going from a small grid world to real games or bots?

### Takeaway
Authors of similar studies say openly that toy worlds hide the hard parts: seeing, recognising danger, variety and scale. **A grid world is accepted for showing a mechanism, but nearly every respected paper here adds a second, richer world.** That is the most useful next step.

### Cited Findings
- **Scale.** "This suggests that the implementation of HIRL in this paper would not scale to other Atari games, let alone to environments with more variety and visual complexity (such as Minecraft)" (section 4.1.1) — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **What a death means.** "In Atari there are no catastrophic actions: the human researchers running Atari agents don't care if their agents die millions of times" (section 3.1.1) — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **Only easy dangers.** That study used only catastrophes that can be avoided at the last moment — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **Clever agents find holes.** Their first blocker worked for millions of frames, then the agent found situations that fooled it — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **Someone must know the danger.** Shielding's "main downside" is that "some approximate model of when which action is unsafe needs to be available" (section 9) — [Alshiekh et al. 2017](https://arxiv.org/abs/1708.08611)
- **Learning from deaths needs deaths.** "Without prior knowledge, a model-free RL agent will not avoid a catastrophic action unless it has tried the action (or a similar action) and learned from the negative experience." — [Saunders et al. 2017](https://arxiv.org/abs/1707.05173)
- **Language and vision.** The problem is "far from being solved, especially in tasks with high-dimensional observations, complex textual constraints and those requiring high-level planning or memory-based systems" (section 1). HazardWorld is "also not all-encompassing" (section 7) — [Yang et al. 2021](https://arxiv.org/abs/2010.05150)
- **Integration.** An LLM's wording never matched the checker's keywords in a MiniGrid hybrid, so the number of completed subgoals was zero in all three seeds — [Hounwanou et al. 2026](https://arxiv.org/abs/2608.18008)
- **One game is one game.** AgenticSTS excludes real-time control, visual input, multi-agent play and transfer to other games. A memory store built with one LLM raised a second model's score by 84.5% and lowered a third's by 18.1% — [Cheng et al. 2026](https://arxiv.org/abs/2607.02255)
- **One character, one machine.** "no multi-NPC throughput measurement is reported here", and no gain in player enjoyment is shown — [Xu 2026](https://arxiv.org/abs/2609.18935)
- **One benchmark, one model.** The results "may not generalize to weaker agents or naturally noisier streams" (impact statement) — [Reddy 2026](https://arxiv.org/abs/2606.29178)
- **Time scale.** Generative Agents was "limited to a relatively short timescale" (section 8.2) — [Park et al. 2023](https://arxiv.org/abs/2304.03442)
- **Players.** The persona paper leaves player studies to future work — [Andreasen and Esterle 2025](https://arxiv.org/abs/2511.10277)

**Precedent for starting small**

| Paper | Small world | Second, richer world |
|---|---|---|
| Intrinsic Fear | Adventure Seeker, CartPole | three Atari games |
| Prioritized Replay | Blind Cliffwalk | 49 Atari games |
| Shielding | 9×9 and 15×9 grids | self-driving car, Seaquest, water tank |
| HazardWorld | 13×13 grid | robot simulation |
| When2Ask | five MiniGrid tasks | Habitat |

Sources: [Lipton](https://arxiv.org/abs/1611.01211), [Schaul](https://arxiv.org/abs/1511.05952), [Alshiekh](https://arxiv.org/abs/1708.08611), [Yang](https://arxiv.org/abs/2010.05150), [Hu](https://arxiv.org/abs/2306.03604)

### Inferences

**Limits the paper should state itself**
1. The NPC is *given* clean features (what a thing is, how similar two things are). A real game would have to supply or learn them.
2. Deaths are cheap and frequent in the simulation. Player-facing characters rarely get dozens of lives.
3. No players, no dialogue, no believability test. So: "fewer deaths and better choices", never "better NPCs for players".
4. One type of world, one memory size (16) in the main result, small rooms. The learned weights may not transfer.
5. "Lying" means wrong gossip at a fixed rate, not an adversary who adapts.
6. The LLM's added value is small (+0.7 points) and the hybrid does not die less.
7. The learned score does not win everywhere: "safe events first" has fewer deaths in the unchanged world.

**Most useful next experiments, in order**
1. The same forgetting comparison in a second, richer world with real death. Crafter, MiniHack or NetHack are natural candidates (our suggestion, not a test anyone reported).
2. A strong "never forget danger" rival, as in Intrinsic Fear, with and without a changing world.
3. Memory sizes from small to unlimited, to answer the PRO-LONG result.
4. Calls, tokens and milliseconds per NPC, for 1, 10 and 100 NPCs.
5. Wrong fear: can the NPC unlearn a false danger?

### Gaps
- No peer reviews of similar small-world papers were read (openreview.net was not reachable). The points above are the authors' own words, not reviewers'.
- No study was found that measures how a memory result from a grid world transfers to a commercial game.
- A direct published critique of MiniGrid for memory research was not found.
