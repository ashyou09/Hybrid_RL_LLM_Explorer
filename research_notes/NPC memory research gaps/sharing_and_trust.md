# Sharing memories and knowledge among AI agents when some agents lie or are unreliable (2023 to Dec 2026, plus classic reputation work)

**How to read the evidence tags.** Every entry carries one tag.
- **[read page]**: full text or publisher metadata was opened. Only three papers qualify: Van Calck 2023 and FedKD 2022 (full text, via PubMed), and Strobel 2023 (abstract and metadata, via PubMed).
- **[search summary only]**: arxiv.org and proceedings.mlr.press are blocked in this session, so title, authors and numbers come from search-engine summaries of the linked page. Check these against the PDF before the number goes into the paper.

"Does NOT do" lines for [search summary only] papers mean "nothing in the abstract or summary shows it", not "confirmed absent from the full text". All numbers are self-reported by the authors unless stated.

**Setting being compared ("ours").** Five game characters share memories, two lie. Trusting the sender (score updated from own experience) is compared with testing the claim itself, under four attacks: always lie, sleeper, lie only about dangers, lie only about safe things. Verification costs deaths.

## Q1. Memory poisoning of LLM agents and defences (AgentPoison, MINJA, A-MemGuard, SuperLocalMemory and others)

### Takeaway
2603.02240 is confirmed: "SuperLocalMemory: Privacy-Preserving Multi-Agent Memory with Bayesian Trust Defense Against Memory Poisoning", sole author Varun Pratap Bhardwaj. It scores the *sender* and does test a sleeper, so "nobody has tested sleepers against a trust score" would be a false claim. Most defences judge a memory by text, consistency, source or provenance; the exceptions that execute something are in Q3.

### Cited Findings

**SuperLocalMemory (closest trust-score baseline)** [search summary only]
- Title, sole author Varun Pratap Bhardwaj, submitted 17 Feb 2026, arXiv cs.AI/cs.CR preprint — [arXiv 2603.02240](https://arxiv.org/abs/2603.02240)
- Method: local-first memory; each agent has a Beta-Binomial trust posterior α/(α+β); prior reported as Beta(2,1), i.e. 0.667; agents below 0.3 are blocked from writing — [ResearchGate copy](https://www.researchgate.net/publication/400976053_SuperLocalMemory_Privacy-Preserving_Multi-Agent_Memory_with_Bayesian_Trust_Defense_Against_Memory_Poisoning). A blog instead says the score starts at 1.0 and that trust does not affect search ranking; the prior is therefore **conflicting** — [DEV post](https://dev.to/alchemic_technology/your-ai-agents-memory-can-be-poisoned-heres-how-to-defend-it-1m1h)
- Numbers: benign baseline (10 agents) 0.945; single poisoner (9 benign + 1) 0.946 vs 0.048, gap 0.898; sleeper 0.902 vs 0.249, gap 0.653, a 72.4% fall — [arXiv HTML v1](https://arxiv.org/html/2603.02240v1)
- **Citation trap:** the abstract's "gap = 0.90" belongs to the single-poisoner row, not the sleeper row (0.653) — [arXiv HTML v1](https://arxiv.org/html/2603.02240v1)
- Also reports 10.6 ms median search latency — [arXiv 2603.02240](https://arxiv.org/abs/2603.02240)
- Does NOT do (as far as visible): claim testing by acting; topic-selective liars (dangers only / safe things only); a task outcome such as deaths. It reports the trust score separating, not whether agents behaved better.

**AgentPoison (attack)** [search summary only]
- "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases", Zhaorun Chen, Zhen Xiang, Chaowei Xiao, Dawn Song, Bo Li, NeurIPS 2024 — [arXiv 2407.12784](https://arxiv.org/pdf/2407.12784), [NeurIPS poster](https://neurips.cc/virtual/2024/poster/94715)
- Attack: optimised backdoor trigger retrieves poisoned records in a driving agent, a QA agent and EHRAgent — [arXiv 2407.12784](https://arxiv.org/pdf/2407.12784)
- Numbers **conflict by version**: average attack success about 80% at <0.1% poison rate ([project page](https://billchan226.github.io/AgentPoison)) versus ≥88% at ≤1% poison rate ([NeurIPS listing](https://neurips.cc/virtual/2024/poster/94715)). State which version is cited.
- Does NOT do: multiple agents sharing honest and false memories; reputation; verification by the receiver. It is an outside attacker on one agent's store.

**MINJA (attack)** [search summary only]
- "Memory Injection Attacks on LLM Agents via Query-Only Interaction" (earlier title "A Practical Memory Injection Attack against LLM Agents"), NeurIPS 2025 poster — [NeurIPS](https://neurips.cc/virtual/2025/poster/118152), [arXiv 2503.03704](https://arxiv.org/abs/2503.03704). Author list was not returned by search; take it from the arXiv page.
- Attacker only sends queries, no write access. An earlier arXiv version reports 98.2% average injection success and 76.8% average attack success — [arXiv v2](https://arxiv.org/html/2503.03704v2). Not confirmed for the camera-ready.
- Does NOT do: peer agents that lie; defence; verification cost.

**MemoryGraft (attack on "successful experience")** [search summary only]
- "MemoryGraft: Persistent Compromise of LLM Agents via Poisoned Experience Retrieval", Saksham Sahai Srivastava, Haoyu He, arXiv, Dec 2025. Fake "successful" experiences are planted and later imitated; tested on MetaGPT DataInterpreter with GPT-4o; persists until purged — [arXiv 2512.16962](https://arxiv.org/abs/2512.16962v1)
- Does NOT do: compare trust with testing; the defence (signed entries) is proposed, not a measured multi-agent result.

**A-MemGuard (content-consistency defence)** [search summary only]
- "A-MemGuard: A Proactive Defense Framework for LLM-Based Agent Memory", Qianshan Wei, Tengchao Yang, Yaochen Wang, Xinfeng Li, Lijun Li, Zhenfei Yin, Yi Zhan, Thorsten Holz, Zhiqiang Lin, Xiaofeng Wang, ICML 2026 (PMLR v306) — [PMLR](https://proceedings.mlr.press/v306/wei26ac.html), [ICML](https://icml.cc/virtual/2026/poster/61006), [arXiv 2510.02373](https://arxiv.org/abs/2510.02373)
- Compares reasoning paths from several related memories and stores "lessons" from detected failures; claims attack success cut by over 95% — [ICML](https://icml.cc/virtual/2026/poster/61006)
- Independent result is weaker: flags 72–81% of poisoned but also 41–48% of benign memories in the MAFIA paper — [arXiv 2608.03844](https://arxiv.org/pdf/2608.03844). An A-MemGuard-style baseline gave 3.8% attack success vs 93.3% undefended in the SMSR paper — [arXiv 2606.12703](https://arxiv.org/pdf/2606.12703)
- Does NOT do: test the claim in an environment (its "consensus" is among memories); per-sender trust; sleeper or topic-selective peers.

**Sunil et al. (trust score per memory)** [search summary only]
- "Memory Poisoning Attack and Defense on Memory Based LLM-Agents", Balachandra Devarangadi Sunil, Isheeta Sinha, Piyush Maheshwari, Shantanu Todmal, Shreyan Mallik, Shuchi Mishra, arXiv, Jan 2026 — [arXiv 2601.05504](https://arxiv.org/abs/2601.05504)
- EHR agents. Composite trust score, sanitisation with temporal decay; reports that one configuration rejected *all* candidate memories, i.e. thresholds are hard to set — [arXiv 2601.05504](https://arxiv.org/pdf/2601.05504)
- One search summary says it includes answer verification and *optional sandboxed re-execution of code*, switchable to measure confidence against runtime cost — [arXiv 2601.05504](https://arxiv.org/pdf/2601.05504). A second search did not find this. **Read this PDF before claiming that nobody trades verification against cost.**
- Does NOT do: several agents with liars; compare sender trust against claim testing; harm to the verifier as the cost.

**Proof-of-Execution Memory (PoEM)** [search summary only]
- "Proof-of-Execution Memory: Defending LLM Agents Against Forged-Reasoning Attacks by Verifying What Actually Happened", Md Habibur Rahman, Jaeho Kim, arXiv, Aug 2026. Keeps a tamper-proof log of steps actually executed instead of reading memory content. Attack succeeds 98–100% on GPT-4o / GPT-4o-mini vs 44% on Llama-3.1-8B — [arXiv 2608.16032](https://arxiv.org/abs/2608.16032)
- Does NOT do: check facts about the world; it checks the agent's own past actions. No lying peers.

**Benchmarks and cost of defences** [search summary only]
- "A Benchmark and Diagnostic Study of Epistemic Admission in Shared Agent Memory", Xiaoyang Li and 8 others, arXiv, Sep 2026. Eight admission policies, four agent families. Gating on source type cut false adoption to 0.06–0.09 vs 0.22–0.47 for other answering policies; once a false belief is stored uncontested, the reader repeats it in 0.97–0.99 of probes — [arXiv 2609.30813](https://arxiv.org/abs/2609.30813). Does NOT do (visible): learned trust under strategic liars; testing by acting. **Strong support for our motivation and a direct neighbour.**
- "The Price of Safety: Benign-Case Utility and Token Overhead of Memory-Poisoning Defenses in LLM Agents", Pritom Bhowmik, arXiv, Sep 2026. Four defences on half of LoCoMo; the reranker withheld memory on 45% of questions — [arXiv 2609.22818](https://arxiv.org/abs/2609.22818). Token overhead differs by source: 1.2–2.7% ([mirror](https://bytez.com/docs/arxiv/2609.22818/paper)) vs 1.5–4.5% ([GitHub](https://github.com/pritom02bh/memdefense)). Cost here is tokens and accuracy, never harm to the agent.
- Agent Security Bench, ICLR 2025: memory poisoning was the *least* effective attack, average success 7.92% — [arXiv 2410.02644](https://arxiv.org/html/2410.02644v4). Useful counterweight to the 77–98% figures above.
- "How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior", Zidi Xiong, Yuping Lin, Wenya Xie, Pengfei He, Zirui Liu, Jiliang Tang, Himabindu Lakkaraju, Zhen Xiang, ACL 2026. Agents copy stored experience, so errors propagate; selective addition plus deletion gives about 10% average absolute gain over naive growth; later task outcomes act as free quality labels — [arXiv 2505.16067](https://arxiv.org/abs/2505.16067), [ACL](https://aclanthology.org/2026.acl-long.27/). Does NOT do: adversaries; multiple agents.

### Inferences
- The field scores text, consistency, source or provenance. A liar with a plausible, well-formed, but false claim about the world is the case those checks handle worst. Our "test the claim" arm targets exactly that.

### Gaps
- MINJA and SMSR author lists, MemoryGraft's numeric results and PoEM's own defence numbers were not obtainable.
- No independent replication of SuperLocalMemory's trust numbers was found.

## Q2. Trust or reputation for shared memory or messages (LLM multi-agent and MARL); are sleeper or on-off attacks studied?

### Takeaway
Yes. Sleepers are studied against trust scores in at least five 2026 LLM papers (SuperLocalMemory, DynaTrust, MiniRep, Swarm Shepherd, Trust-Gated Capability Control), and on-off attacks have been a named weakness of trust systems since 2006. No paper was found testing *topic-selective* liars (only dangers / only safe things) on shared memory; that is the safer novelty claim.

### Cited Findings

**LLM multi-agent systems** [all search summary only]
- **DynaTrust**: "DynaTrust: Defending Multi-Agent Systems Against Sleeper Agents via Dynamic Trust Graphs", Yu Li, Qiang Hu, Yao Zhang, Lili Quan, Jiongchi Yu, Junjie Wang, arXiv, Mar 2026 — [arXiv 2603.15661](https://arxiv.org/html/2603.15661v1). Trust graph, trust-weighted consensus, graph repair. Targets sleepers *and agents that alternate* benign and malicious actions. Defence success above 86% in all cases over four frameworks and five LLMs; 41.7% better than AgentShield (relative or points: unclear) — [arXiv 2603.15661](https://arxiv.org/html/2603.15661v1). Claims trust *does* work on sleepers, so **our opposite result must be explained** (it judges visible behaviour; ours judges claims that are only later checked). Does NOT do: shared world facts, topic-selective lies, testing by acting.
- **MiniRep**: "MiniRep: Robust Reputation-Based Aggregation for Multi-Agent Debate", Jiaming Zhang, Yuwan Liu, Yue Huang, Sisi Duan, arXiv, Sep 2026 — [arXiv 2609.39297](https://arxiv.org/abs/2609.39297). Explicit attack: behave honestly to build reputation, then strike. Combines past reputation with the quality of the *current* proposal, on the argument that history alone is exploitable. MATH benchmark, ten agents, 28 attack scenarios; beats reputation-only methods — [summary](https://aiunderstanding.org/news/minirep-proposes-reputation-based-aggregation-for-multi-agent-debate-to-curb-malic). **Closest to our conclusion that trust in the sender alone fails.** Does NOT do: environment testing, memory, danger, cost of checking.
- **Swarm Shepherd**: "Swarm Shepherd: Securing Multi-Agent Ecosystems Against Persistent Latent Compromise", listed authors Wuyang Zhang, Shichao Pei, NeurIPS 2026 poster — [NeurIPS](https://neurips.cc/virtual/2026/poster/153934), [arXiv 2611.18693](https://arxiv.org/abs/2611.18693). Defines "Agentic Sleeper", which gains routing trust and then activates; it evades per-turn and stateful defences above 80% of the time; trace-back reaches 0.69 top-1 accuracy, 0.72 macro-F1 — [NeurIPS](https://neurips.cc/virtual/2026/poster/153934). Does NOT do: receiver tests the claim; topic-selective lies.
- **Trust-Gated Capability Control**: Mehedi Hasan Nipu, Chinmoy Mitra, Tarannum Ahmed Nowshin, Israt Moyeen Noumi, arXiv, Oct 2026 — [arXiv 2610.07000](https://arxiv.org/abs/2610.07000). In a sleeper simulation the high-risk capability is revoked about three interactions after compromise — [alphaXiv](https://www.alphaxiv.org/abs/2610.07000). Controls permissions, not belief in shared facts.
- **Conflict Resolution Tracer**: "Deterministic Conflict Resolution for Shared Memory in Multi-Agent LLM Systems", Maryem Jlassi, Hadi Hasan, Ali Chehab, arXiv, Nov 2026 — [arXiv 2611.41382](https://arxiv.org/abs/2611.41382). Resolves conflicting writes by recency, verified evidence and trust *per agent and per domain*. **Per-domain trust is the obvious counter to our "dangers only" liar; reviewers may ask for it as a baseline.** Does NOT do (visible): sleeper test; testing by acting.
- **Σ-Mem**: "Σ-Mem: An Online Reliability Memory for LLM-based Multi-Agent Systems", Peilin Feng, Suorong Yang, Soujanya Poria, arXiv, Jul 2026 — [arXiv 2607.27958](https://arxiv.org/pdf/2607.27958). Learns which peers to trust under which conditions from correctness feedback; adapts to reliability shifts on five Qwen models — [HF page](https://huggingface.co/papers/2607.27958). Does NOT do (visible): strategic liars; cost of obtaining the feedback.
- **CP-WBFT**: "Rethinking the Reliability of Multi-agent System: A Perspective from Byzantine Fault Tolerance", Nov 2025: confidence-weighted consensus; reports surviving 6 malicious of 7 — [arXiv 2511.10400](https://arxiv.org/html/2511.10400). **Contradicted by** "Robust Multi-Agent LLMs under Byzantine Faults": one adversary faking confidence 1.0 pushed it below baseline in all configurations — [arXiv 2605.09076](https://arxiv.org/html/2605.09076v2)
- "On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents", Jen-tse Huang et al. Hierarchical teams lose 5.5% vs 10.5% and 23.7% for the other two structures; inspector/challenger recover up to 96.4% of errors — [arXiv 2408.00989](https://arxiv.org/pdf/2408.00989). Older versions give different drops (v3: 9.2 / 26.0 / 31.2%), so cite the version — [v3](https://arxiv.org/html/2408.00989v3). No trust learning, no memory.
- "Do LLMs Trust the Accuser or the Accusation? Measuring Belief Shifts in Werewolf", first author Yu-Yu Yang, arXiv, Sep 2026. 40 open-weight configurations, 1,224 messages; models believe an already trusted accuser even when that accuser is a wolf — [arXiv 2609.12446](https://arxiv.org/pdf/2609.12446). **Same source-versus-claim distinction as ours, but measures belief shift only: no testing, no repeated learning, no cost.**
- "Trust, Lies, and Long Memories: Emergent Social Dynamics and Reputation in Multi-Round Avalon with LLM Agents", 2026: evil players pass early missions to build trust in 75% of high-effort vs 36% of low-effort games — [arXiv 2604.20582](https://arxiv.org/pdf/2604.20582). Shows sleeper behaviour arises on its own in games.
- RA-RAG, "Retrieval-Augmented Generation with Estimation of Source Reliability": estimates source reliability by cross-checking sources and takes a weighted vote — [arXiv 2410.22954](https://arxiv.org/abs/2410.22954). Source-level only; no acting, no strategic change over time (visible).

**Multi-agent and federated RL** [all search summary only]
- **Peer Learning**: "Peer Learning: Learning Complex Policies in Groups from Scratch via Action Recommendations", Cedric Derstroff, Mattia Cerrato, Jannis Brugger, Jan Peters, Stefan Kramer, AAAI 2024, 38(10):11766–11774 — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/29061). Trust in peers learned as a non-stationary bandit from the outcome of following advice; learns to ignore untrustworthy peers and isolate adversarial ones — [arXiv 2312.09950](https://arxiv.org/pdf/2312.09950v1). **Closest RL analogue of our "trust from own experience" arm.** Does NOT do (visible): sleepers or topic-selective liars; claim-level testing; counting harm.
- **ADMAC**: "Robust Communicative Multi-Agent Reinforcement Learning with Active Defense", Lebin Yu, Yunbo Qiu, Quanming Yao, Yuan Shen, Xudong Zhang, Jian Wang, AAAI 2024, 38(16):17575–17582 — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/29708). Estimates reliability of each *message* and lowers its weight. Does NOT do: test by acting; persistent memories; sender reputation over time.
- **AME**: "Certifiably Robust Policy Learning against Adversarial Multi-Agent Communication", Yanchao Sun, Ruijie Zheng, Parisa Hassanzadeh, Yongyuan Liang, Soheil Feizi, Sumitra Ganesh, Furong Huang, ICLR 2023 — [ICLR](https://www.iclr.cc/virtual/2023/poster/11377). Guarantee needs more benign than adversarial messages — [arXiv 2206.10158](https://arxiv.org/pdf/2206.10158). Majority-based, so weak when only one agent has seen a place.
- **FedPG-BR**: "Fault-Tolerant Federated Reinforcement Learning with Theoretical Guarantee", NeurIPS 2021: filters gradients, tolerates under 50% Byzantine agents, sends no raw trajectories — [NeurIPS PDF](https://proceedings.neurips.cc/paper/2021/file/080acdcce72c06873a773c4311c2e464-Paper.pdf). A decentralised version is at [AAMAS 2024](https://aamas.csc.liv.ac.uk/Proceedings/aamas2024/pdfs/p964.pdf). Gradients, not human-readable claims.

**Classic reputation work** [search summary only]
- "The Beta Reputation System", Audun Jøsang, Roslan Ismail, 15th Bled eCommerce Conference, 2002 — [PDF](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf). Basis of Beta trust scores.
- "The EigenTrust Algorithm for Reputation Management in P2P Networks", Sepandar Kamvar, Mario Schlosser, Hector Garcia-Molina, WWW 2003, pp. 640–651 (surnames and pages from a reference list; first names [unverified]) — [reference entry](https://link.springer.com/rwe/10.1007/978-1-4614-7163-9_228-1)
- "TRAVOS: Trust and Reputation in the Context of Inaccurate Information Sources", W. T. Luke Teacy, Jigar Patel, Nicholas R. Jennings, Michael Luck, Autonomous Agents and Multi-Agent Systems 12:183–198, 2006 — [Springer](https://link.springer.com/article/10.1007/s10458-006-5952-x)
- **On-off attack:** "A Trust Evaluation Framework in Distributed Networks: Vulnerability Analysis and Defense Against Attacks", Yan Lindsay Sun, Zhu Han, Wei Yu, K. J. Ray Liu, IEEE INFOCOM 2006 — [record](https://researchr.org/publication/SunHYL06/bibtex); and "Defense of Trust Management Vulnerabilities in Distributed Networks" (Sun et al.): alternating good and bad conduct beats a fixed forgetting factor; adaptive forgetting is the proposed fix — [PDF draft](https://userpages.cs.umbc.edu/nicholas/601/601%20tenMinute%20papers/sun_CommMagazine_draft.pdf)
- **Playbook-type attack:** "Challenges for Robust Trust and Reputation Systems", Audun Jøsang, Jennifer Golbeck (her first name [unverified]), STM 2009, lists nine attack types, including treating only a subset of partners badly — [PDF](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/jg2009-stm.pdf). The nearest classic ancestor found for a selective liar, but selective by *partner*, not by *topic*.

### Inferences
- "Part-time liars fool trust scores" is a known result in principle (2006 onward). Ours should be presented as a new instance and measurement with shared game memories, not as a discovery.
- What looks new is the *direction* of the lie: false danger (costs opportunity) versus false safety (costs lives), against the same trust score.
- With 2 liars of 5, majority or second-witness rules can still fail when the two liars agree or few honest agents have seen the place.

### Gaps
- No paper found that names topic- or valence-selective lying in shared agent memory. This is absence in about 40 searches, not proof.
- First names for the FedPG-BR authors and author lists of CP-WBFT and 2605.09076 were not returned.

## Q3. Which works verify a claim by acting before believing it, and do any count the cost?

### Takeaway
Claims are verified by a second witness (robot swarms), by independent evaluators or statistical trials (skill libraries), or by paid checks in a game. Costs are reported as lost efficiency, a check budget, or trial counts. No work was found where the *receiver risks its own life* to test a peer's claim and the deaths are counted.

### Cited Findings
- **Van Calck et al. 2023 — the single closest prior work.** [read page] "A blockchain-based information market to incentivise cooperation in swarms of self-interested robots", Ludéric Van Calck, Alexandre Pacheco, Volker Strobel, Marco Dorigo, Andreagiovanni Reina, Scientific Reports 13:20417 — [DOI](https://doi.org/10.1038/s41598-023-46238-1) (retrieved from PubMed)
  - Setting: 25 simulated foraging robots share the direction of food and nest; liars send vectors rotated, mostly by 90 degrees — [DOI](https://doi.org/10.1038/s41598-023-46238-1)
  - Claim-side defence: "sceptical" robots use new information only if it matches their own estimate or a second robot's. Sender-side defence: payments that penalise outliers, plus staking — [DOI](https://doi.org/10.1038/s41598-023-46238-1)
  - Numbers: 128 simulations per condition, 15,000 steps. With one liar, sceptical swarms collect almost double what naive swarms do, but with no liar they collect *less* than naive ones ("Security comes with an efficiency cost"). One liar ends with about 3% of wealth vs slightly above 4% per honest robot. With one liar the payment system adds nothing over scepticism; with three it helps significantly — [DOI](https://doi.org/10.1038/s41598-023-46238-1)
  - Does NOT do: test a claim by acting on it (it waits for a second message); sleepers; lies about danger only or safety only (it does vary the lie *angle*, nine behaviours, but each liar is constant); deaths (cost is items collected); LLMs or lasting memories. It names reputation-dependent scepticism as future work.
- **Strobel et al. 2023.** [read page: abstract] "Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy", Volker Strobel, Alexandre Pacheco, Marco Dorigo, Science Robotics 8(79):eabm4636. Contributions are rewarded with tokens, so liars run out; up to 24 physical and over 100 simulated robots — [DOI](https://doi.org/10.1126/scirobotics.abm4636) (retrieved from PubMed). Sender-side only; collective sensing; no claim testing, sleepers or selective lies in the abstract.
- **MixTalk.** [search summary only] "Verification Required: The Impact of Information Credibility on AI Persuasion", Saaduddin Mahmud, Eugene Bagdasarian, Shlomo Zilberstein, arXiv, Feb 2026. Sender mixes checkable and uncheckable claims; receiver has a *limited budget for costly checks*; current LLMs do this poorly; a distillation method (TOPD) helps — [arXiv 2602.00970](https://arxiv.org/abs/2602.00970). **Closest work on cost of verification.** Does NOT do: checking by acting in a world; multi-agent shared memory; sender trust built over time (visible); harm as the cost.
- **PROVE.** [search summary only] "PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence", Haochen Luo, Jie Fu, Mukai Li, Yuqi Wang, Qi Liu, arXiv, Nov 2026. Because evidence is costly, agents drift into approving each other without it; training on evidence cuts collusion from 65.0% to 1.0% — [arXiv 2611.34215](https://arxiv.org/pdf/2611.34215), [abstract mirror](https://deeplearn.org/arxiv/879315/prove:-mitigating-long-horizon-llm-collusion-with-reinforcement-learning-from-verified-evidence). Does NOT do: lying about world facts; trust-versus-test comparison.
- **S-Code.** [search summary only] "Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents", Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu, arXiv, Dec 2026. A lesson exists only after a failing check passes; a shared skill is released once two evaluators other than its publisher report good results; up to +12 points success ([arXiv 2612.07455](https://arxiv.org/abs/2612.07455); the 12-point figure is from a [secondary summary](https://arxivtldr.org/abs/2612.07455)). **Closest "test before sharing" system for LLM agents.** Does NOT do (visible): lying agents as an experiment; trust comparison; harm from testing.
- **Skill certification.** [search summary only] "Certifying That an Agent Skill Helps: Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries", Sai Praveen Chettupalli, Narahara C. Dingari, arXiv, Nov 2026. Shared skills are tried in paired runs before admission; no betting test admits a skill from 10 paired units, and online control admits 2.4 of 87 skills from 18 — [arXiv 2611.40028](https://arxiv.org/abs/2611.40028). **Useful: shows how many trials claim testing needs.** Does NOT do: peers or reputation; harm.
- **Signed trajectories.** [search summary only] "Protecting Shared Agent Workflows from Invalidation Attacks with Signed Trajectories and Runtime Verification", Ruixiao Li, Fahao Chen, Peng Li, arXiv, Oct 2026. Attacks cut accuracy by up to 73.16 points; full checking has "prohibitive" communication and verification overhead, so only relevant evidence is fetched — [arXiv 2610.14795](https://arxiv.org/abs/2610.14795). Checks signatures and consistency, not the world.
- **Skill poisoning.** [search summary only] "Cross-Client Skill Poisoning in Federated Agent Systems", Yu Qiao, Yuyi Ou, Kaiwen Chen, Mingyu Zheng, arXiv, Dec 2026. A poisoned skill spreads through server aggregation to honest clients and *fires only under specific conditions* — [arXiv 2612.26296](https://arxiv.org/abs/2612.26296v1). Conditional harm is a hard case for one-off testing; worth naming as a limit of our approach.

### Inferences
- Our distinct contribution, stated safely: "to our knowledge, the first direct comparison of sender trust with claim testing for shared agent memories under sleeper and topic-selective liars, with the cost of testing counted in agent deaths."
- "Testing claims resists liars but costs something" is *not* new in general: Van Calck et al. showed it for robots with a second-witness test. Cite it prominently.

### Gaps
- Whether Sunil et al. (2601.05504) quantify the cost of sandboxed re-execution is unresolved and matters for the novelty claim.
- No RL paper was found where agents test a possibly malicious peer's claim by own trials and count the samples or harm.

## Q4. Communication cost: rules or summaries versus logs, weights or raw experience

### Takeaway
Reported evidence supports "text skills are far smaller than weights" (hundreds of KB per run versus tens of MB per round), but the units differ between studies. No like-for-like measurement in bytes of rules versus logs versus weights, with liars present, was found.

### Cited Findings
- **Skills vs adapters.** [search summary only, second-hand] "Federated Agent Optimization" says FederatedSkill needs 99–281 KB per task family over a complete run, versus tens of MB per round for adapters: about three orders of magnitude, "at different granularities" — [arXiv 2610.01195](https://arxiv.org/pdf/2610.01195)
- **FederatedSkill.** [search summary only] "FederatedSkill: Federated Learning for Agentic Skill Evolution", Jingbo Yang, Guanyu Yao, Yang Zhang, Ramana Rao Kompella, Gaowen Liu, Shiyu Chang, arXiv Jun 2026, listed as Findings of EACL 2027. Shares structured skill patches instead of raw trajectories; up to 44.4% higher success and 37.5% lower *compute* cost (not communication) — [arXiv 2606.03143](https://arxiv.org/abs/2606.03143). No liars.
- **Adapter size.** [search summary only] Fed-SE reports 76.3 MB at LoRA rank 8 and 152.5 MB at rank 16 — [arXiv 2512.08870](https://arxiv.org/pdf/2512.08870). Another paper has an adapter of about 5 MB, so sizes vary widely — [arXiv 2609.32485](https://arxiv.org/pdf/2609.32485) (attribution to this ID not certain; verify).
- **FedKD (weights vs distilled model).** [read page] "Communication-efficient federated learning via knowledge distillation", Chuhan Wu, Fangzhao Wu, Lingjuan Lyu, Yongfeng Huang, Xing Xie, Nature Communications 13:2032, 2022. Per client on MIND: 2.05 GB for the full model vs 0.19 GB (10.8× less, same 71.0 AUC as centralised) or 0.11 GB (18.6×, AUC 70.5); maximum saving 94.89% — [DOI](https://doi.org/10.1038/s41467-022-29763-x) (retrieved from PubMed). Supervised learning, not RL; assumes no attackers on the server or channel.
- **SUPER (selected raw experience).** [search summary only] "Selectively Sharing Experiences Improves Multi-Agent Reinforcement Learning", Matthias Gerstgrasser, Tom Danino, Sarah Keren (first names [unverified]), NeurIPS 2023. Sharing only a small number of high-error experiences beats sharing all of them — [arXiv 2311.00865](https://arxiv.org/abs/2311.00865v2). Exact fraction not obtained; all agents honest.
- **Tan 1993 (classic).** [search summary only] "Multi-Agent Reinforcement Learning: Independent versus Cooperative Agents", ICML 1993. Compares sharing sensations, episodes and policies; sharing policies or episodes speeds learning at a communication cost — [ML Anthology](https://mlanthology.org/icml/1993/tan1993icml-multi/). All agents honest.
- **Lessons vs raw traces.** [search summary only] "Decocted Experience for Efficient LLM Inference": distilled lessons beat raw trajectories in accuracy and compute on agentic tasks, while mathematics benefits from raw traces — [summary of 2604.04373](https://www.emergentmind.com/papers/2604.04373). Single agent.
- **ShareMem.** [search summary only] "Learning from Others, Acting for You: Cross-User Memory Sharing for LLM Agents", Jinming Hu, Haodong Zhao, Qi Jia, Die Chen, Tianhang Zhao, Sufeng Duan, Gongshen Liu, arXiv, Sep 2026. Refining locally before sharing gives smaller pools and lower token use; sharing helps most when own experience is scarce, and source quality limits transfer — [arXiv 2609.32511](https://arxiv.org/abs/2609.32511). No liars (visible).

### Inferences
- If our paper reports bytes for rules vs logs vs weights measured in one environment, that same-setting measurement is itself useful. Do not claim "first to show rules are smaller".
- A trade-off worth stating: a compact rule is cheap to send but hides the evidence behind it, so the receiver must trust it or pay to test it.

### Gaps
- No bytes-per-message figures for rules vs logs in a game or RL setting were found; no study combining communication cost with lying agents.

## Shortlist and claims to avoid

### Takeaway
Cite these first, and drop three over-broad claims.

### Cited Findings
- Must cite: Van Calck 2023 ([DOI](https://doi.org/10.1038/s41598-023-46238-1)); SuperLocalMemory ([arXiv](https://arxiv.org/abs/2603.02240)); DynaTrust ([arXiv](https://arxiv.org/html/2603.15661v1)); MiniRep ([arXiv](https://arxiv.org/abs/2609.39297)); MixTalk ([arXiv](https://arxiv.org/abs/2602.00970)); Epistemic Admission ([arXiv](https://arxiv.org/abs/2609.30813)); Peer Learning ([AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/29061)); Sun et al. 2006 ([record](https://researchr.org/publication/SunHYL06/bibtex)).

### Inferences
- Avoid: "first to study sleepers against trust scores" (false); "first to show verification has a cost" (false); "first to verify shared knowledge before use" (false).
- Likely reviewer requests: a per-topic trust baseline (as in the Conflict Resolution Tracer), a forgetting/decay trust baseline (Sun et al.), and a second-witness baseline (Van Calck et al.).

### Gaps
- Read in full before submission: 2601.05504, 2603.02240, 2603.15661, 2609.39297, 2602.00970, 2609.30813, 2611.41382. Allowing arxiv.org in the environment's network settings would make this possible here.
