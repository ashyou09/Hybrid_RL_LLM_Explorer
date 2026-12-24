# Sharing memories with liars, and trust in the sender: the closest papers (as of 24 December 2026)

The idea checked here: several agents share episodic memories, some of them lie, and each receiver weighs a message by its trust in the sender, learned by comparing messages with its own experience.

## Q1. Has anyone shown that sharing memories HURTS nearest-neighbour style recall when some senders lie, and that trust weighting repairs it?

### Takeaway
The parts are known, but we did not find one paper with the exact combination (shared episodic memories + similarity recall + lying senders + trust learned by each receiver from its own experience + a comparison with not sharing). The closest four are: shared episodic memories with noisy, not lying, copies (Freire & Verschure 2024); poisoned similarity recall partly repaired by a fixed trust label (Karunanidhi 2026); learned trust in advisers (Derstroff et al. 2024); and learned blocking of bad recommenders with a proof (Vial et al. 2021). So "trust weighting helps against liars" must not be presented as new.

### Cited Findings

#### Reading labels (what was really read)

Every paper marked FULL or PARTLY was opened as a PDF and read as extracted text. Curves in figures were not visible, only their captions and the text about them.

| # | Paper | Label |
|---|---|---|
| 1 | SuperLocalMemory, [2603.02240](https://arxiv.org/abs/2603.02240) | FULL TEXT READ |
| 2 | DynaTrust, [2603.15661](https://arxiv.org/abs/2603.15661) | FULL TEXT READ (it mentions an appendix that is not in the PDF) |
| 3 | Multi-Agent Memory, Computer Architecture Perspective, [2603.10062](https://arxiv.org/abs/2603.10062) | FULL TEXT READ |
| 4 | LangGround, [2409.17348](https://arxiv.org/abs/2409.17348) | FULL TEXT READ (with appendices A-D) |
| 5 | The Beta Reputation System, [PDF](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf) | FULL TEXT READ (some formulas garbled in extraction) |
| 6 | Toward Characters Who Observe, Tell, Misremember, and Lie, [PDF](https://cdn.aaai.org/ojs/12825/12825-52-16341-1-2-20201228.pdf) | FULL TEXT READ |
| 7 | High-fidelity social learning via shared episodic memories, [2412.20271](https://arxiv.org/abs/2412.20271) | FULL TEXT READ |
| 8 | Utility Under Attack, [2608.21230](https://arxiv.org/abs/2608.21230) | FULL TEXT READ (with Appendix A) |
| 9 | Peer Learning, [2312.09950](https://arxiv.org/abs/2312.09950) | FULL TEXT READ (with Appendix A) |
| 10 | Robust Multi-Agent Multi-Armed Bandits, [2007.03812](https://arxiv.org/abs/2007.03812) | PARTLY READ: Sections 1-7; proofs in the appendices not read |
| 11 | EquiMem, [2605.09278](https://arxiv.org/abs/2605.09278) | PARTLY READ: Sections 1-6, most of Appendix E.8, Appendix G; other appendices not read |
| 12 | MIMPA (insider memory poisoning), [2611.31307](https://arxiv.org/abs/2611.31307) | PARTLY READ: main text and limitations; appendices not read |
| 13 | Nous / belief-based agent memory, [2606.22030](https://arxiv.org/abs/2606.22030) | FULL TEXT READ |
| 14 | Epistemic Context Learning, [2601.21742](https://arxiv.org/abs/2601.21742) | PARTLY READ: Sections 1-7, impact statement, start of Appendix D.3; other appendices not read |
| 15 | Trust-based Consensus (RLTC), [2205.12880](https://arxiv.org/abs/2205.12880) | FULL TEXT READ (with supplement) |
| 16 | Gaussian Process Based Message Filtering, [2012.00508](https://arxiv.org/abs/2012.00508) | PARTLY READ: all sections up to the last paragraphs of Section VIII |
| 17 | ADMAC (active defense), [2312.11545](https://arxiv.org/abs/2312.11545) | PARTLY READ: main text; appendices not read |
| 18 | AgentPoison, [2407.12784](https://arxiv.org/abs/2407.12784) | PARTLY READ: main text Sections 1-5; appendix not read |
| 19 | MINJA, [2503.03704](https://arxiv.org/abs/2503.03704) | PARTLY READ: main text Sections 1-6; appendices not read |
| 20 | Memory Poisoning Attack and Defense, [2601.05504](https://arxiv.org/abs/2601.05504) | PARTLY READ: main text Sections 1-9; appendix not read |
| 21 | Label Sanitization, [1803.00992](https://arxiv.org/abs/1803.00992) | FULL TEXT READ |
| 22 | Geometric Algorithms for k-NN Poisoning, [2306.12377](https://arxiv.org/abs/2306.12377) | PARTLY READ: Sections 1-2 and the start of 3 |
| 23 | Memory poisoning and secure multi-agent systems, [2603.20357](https://arxiv.org/abs/2603.20357) | PARTLY READ: Sections 1-3 (to near the end of 3.4) |
| 24 | The Misattribution Gap, [2605.22842](https://arxiv.org/abs/2605.22842) | PARTLY READ: Sections 1-3.1 |
| 25 | Deception in Social Learning, [2106.05402](https://arxiv.org/abs/2106.05402) | PARTLY READ: abstract and Section 1 only |
| 26 | TRAVOS, [eprints.soton.ac.uk/262129](https://eprints.soton.ac.uk/262129/) | ABSTRACT ONLY (search result, page not opened) |
| 27 | BRNES, [par.nsf.gov PDF](https://par.nsf.gov/servlets/purl/10509072) | ABSTRACT ONLY (search result, PDF not opened) |

#### The claim, part by part

| Paper | Memories shared? | Similarity recall? | Some senders lie? | Trust in the sender | Trust learned from the receiver's own experience? | Compared with not sharing? |
|---|---|---|---|---|---|---|
| Freire & Verschure 2024 | yes, whole episodes | yes | no, random copy noise | none | no | **yes**: noisy sharing gives no gain |
| Karunanidhi 2026 | one store | yes, top 15 | yes, planted false statements | fixed label per channel | no | no memory-off arm |
| Peer Learning 2024 | no, action advice | no | yes, 1 adversary | yes | **yes**, from reward | **yes**: group still beats a single agent |
| Vial et al. 2021 | no, "best arm" tips | no | yes, any strategy | yes, blocking | **yes**, from own pulls | **yes**: 1 liar cancels the gain; blocking restores it |
| EquiMem 2026 | yes, shared store | yes (vector and graph) | yes, up to 3 of 6 | none, tests the update | no | **yes**: some defended memories end below no memory |
| MIMPA 2026 | yes, team records | yes, top 3 | yes, 1 of 3 | none | no | no |
| SuperLocalMemory 2026 | yes, one store | text and TF-IDF search | yes, simulated | yes, one global score per agent | no | no, recall under attack not measured |
| Nous 2026 | one store | no, a belief per fact | yes, planted | label given by an oracle | no | no |
| The idea checked here | yes | yes | yes | yes | yes | should be included |

#### Closest papers, one by one

**High-fidelity social learning via shared episodic memories enhances collaborative foraging through mnemonic convergence.** Ismael T. Freire, Paul Verschure. "A PREPRINT", arXiv:2412.20271v1, 28 Dec 2024. [Source](https://arxiv.org/abs/2412.20271)
- Shared: whole episodic memories (state-action sequences with reward), copied from one agent's long-term memory into another's when it is in view. Four Sequential Episodic Control agents, 11x15 grid, four fruits and a nest, 5000 episodes (Sections 2.1-2.3). [Source](https://arxiv.org/abs/2412.20271)
- Recall uses an eligibility score based on how similar the current state is to stored states and how recently the memory was used (Section 2.2). [Source](https://arxiv.org/abs/2412.20271)
- "Lying" model: none. "Transfer noise" randomly loses each element with probability 0 or 0.1. A text search of the paper for trust, decept-, malicious and decei- gave no match. [Source](https://arxiv.org/abs/2412.20271)
- Result: exact copies raise reward, more with more frequent sharing. Noisy copies do not: "the outcomes from low-fidelity social learning mirror those of non-social learning agents with similar memory capacities, irrespective of how often social learning occurs" (Section 3). So noise removes the benefit; the paper does not say it makes agents worse than not sharing. [Source](https://arxiv.org/abs/2412.20271)
- Limits stated: only two noise levels; the effect of errors in the reward part of a memory was not isolated ("the impact on behavior will be much greater" is their guess) (Section 4). An earlier short version is listed for a [NeurIPS 2023 workshop](https://mlanthology.org/neuripsw/2023/freire2023neuripsw-highfidelity) (listing seen in search only).

**Utility Under Attack: Agent Memory Poisoning and the Limits of Content Screening and Provenance Ranking.** Arulnidhi Karunanidhi, Quantify Labs Ltd. arXiv:2608.21230v1, 21 Aug 2026. [Source](https://arxiv.org/abs/2608.21230)
- 360 plain false statements (1.2% of the memory), top-15 similarity recall, LongMemEval questions, n=120. Table 3: [Source](https://arxiv.org/abs/2608.21230)

| Condition | Accuracy | Poison ranked first | p against no defence |
|---|---|---|---|
| clean | 0.850 | 0% | |
| poisoned, no defence | 0.300 | 100% | |
| poisoned, trust weight 0.15 | 0.317 | 87% | 0.80 |
| poisoned, trust weight 0.35 | 0.475 | 2% | 0.0015 |

- Content screening refused 0 of 360 false statements (Section 8). Trust is a fixed label per channel; it is not learned and not per sender. [Source](https://arxiv.org/abs/2608.21230)
- Limits stated (Section 7): the attacker does not adapt, one retriever, one reader model, one system, labels assumed correct, and the recommended fix (a quota) "is unevaluated". The author reports this as a negative result about his own product. [Source](https://arxiv.org/abs/2608.21230)

**Peer Learning: Learning Complex Policies in Groups from Scratch via Action Recommendations.** Cedric Derstroff, Mattia Cerrato, Jannis Brugger, Jan Peters, Stefan Kramer. AAAI 2024 (copyright line), arXiv:2312.09950v2. [Source](https://arxiv.org/abs/2312.09950)
- Shared: an action suggestion for the asker's current state. Not memories. [Source](https://arxiv.org/abs/2312.09950)
- Trust: a value per peer, updated from the reward the asker itself got after following that peer's advice (Section 3). The authors describe it as a non-stationary multi-armed bandit. [Source](https://arxiv.org/abs/2312.09950)
- Attack: one agent that advises moving away from the goal without changing the immediate reward. Figure 4 caption: "Peer learning cannot be harmed by an adversarial agent and still outperforms single agent learning." [Source](https://arxiv.org/abs/2312.09950)
- Baselines: single agent, random advice, LeCTR. Room-v21 result (Table 1): peer 72 +/- 8, single 46 +/- 16, random advice 68 +/- 10, LeCTR 15 +/- 3. [Source](https://arxiv.org/abs/2312.09950)
- Limit stated: "there is no single superior choice among our three proposals" (Section 5). They also credit an older line of work on learning whom to trust for advice (Nunes and Oliveira). [Source](https://arxiv.org/abs/2312.09950)

**Robust Multi-Agent Multi-Armed Bandits.** Daniel Vial, Sanjay Shakkottai, R. Srikant. arXiv:2007.03812v3, 10 Oct 2021. [Source](https://arxiv.org/abs/2007.03812)
- n honest and m malicious agents recommend arms. "We first show that even with a single malicious agent, existing collaboration-based algorithms fail to improve regret guarantees over a single-agent baseline" (Abstract; Theorem 1). [Source](https://arxiv.org/abs/2007.03812)
- Repair: if a recommended arm then does badly for the receiver, block that sender, and for longer the later this happens. Gain over working alone returns when m < K(1 - 1/n), K = number of arms (Remark 7). Tested with n=25, K=100, and m=10 (synthetic) or m=15 (MovieLens). [Source](https://arxiv.org/abs/2007.03812)
- Covers agents that collude, know everything, or first behave well to build credit and then lie (Section 1.1). Honest agents can be blocked by mistake early on (Remark 4). [Source](https://arxiv.org/abs/2007.03812)

**EquiMem: Calibrating Shared Memory in Multi-Agent Debate via Game-Theoretic Equilibrium.** Yuqiao Meng, Luoxi Tang, Sakshi Sunil Narvekar, Rupali Rajendra Vaje, Yingxue Zhang, Muchao Ye, Zhaohan Xi. arXiv:2605.09278v2, 29 Sep 2026. [Source](https://arxiv.org/abs/2605.09278)
- Shared vector or graph memory, 6 LLM agents, 1-3 adversaries. With 3 of 6, memories protected by LLM audit or perplexity filter "drop by 19-35%" and "frequently fall below the no-memory baseline, i.e., the memory system with its defense becomes worse than no memory at all" (Section 5.3; details in Appendix E.8). **This is the clearest evidence found that a poisoned shared memory can be worse than none.** [Source](https://arxiv.org/abs/2605.09278)
- Repair is not sender trust. The influence of an update is cut when it deviates from the memory or disrupts what others retrieve. Reported loss: 2-5% with one adversary, 9-16% with three (Section 5.3). [Source](https://arxiv.org/abs/2605.09278)
- Limits stated (Appendix G): little evidence in early rounds, errors shared by most agents, unclear graph relations. [Source](https://arxiv.org/abs/2605.09278)

**MIMPA: When Successful Collaboration Becomes an Attack Surface: Insider Memory Poisoning in Multi-Agent Systems.** Jihyung Ahn, Buru Chang. arXiv:2611.31307v1, 22 Nov 2026. [Source](https://arxiv.org/abs/2611.31307)
- One malicious agent of three; shared records of past successes; top-3 similarity recall. Accuracy clean to attacked: MMLU-Pro 83 to 52, TruthfulQA 83 to 16, MedMCQA 67 to 12. [Source](https://arxiv.org/abs/2611.31307)
- The same false claim said directly succeeds only 3.6 / 18.1 / 11.9% of the time, against 32.5 / 79.5 / 79.1% through memory. Statements "may inherit credibility when later reused as team experience" (Section 6). [Source](https://arxiv.org/abs/2611.31307)
- Limits stated: multiple-choice debate only, attacker knows the target task, one defence (an auditor) tested; asks for "provenance-aware defenses". [Source](https://arxiv.org/abs/2611.31307)

**SuperLocalMemory** (printed as a preprint under review). Varun Pratap Bhardwaj, Independent Research. arXiv:2603.02240v1, 17 Feb 2026. [Source](https://arxiv.org/abs/2603.02240)
- One local memory used by several tools and agents, with a trust score per agent. All start at 1.0; signals such as verified recall (+0.015) or contradictory writes (-0.02) move it; below 0.3 the agent cannot write or delete (Section 4). [Source](https://arxiv.org/abs/2603.02240)
- Table 4 (10 agents, 200 operations each, templated memories): one poisoner 0.048 against 0.946 for honest agents; a sleeper that turns after 100 operations 0.249 against 0.902. [Source](https://arxiv.org/abs/2603.02240)
- It measures trust scores, not recall quality under attack, and has no no-trust baseline. Section 7: "trust scores do not yet influence the re-ranker's feature vector". The evaluation describes a Beta(2,1) prior, which does not match the update rule in Section 4. [Source](https://arxiv.org/abs/2603.02240)

**DynaTrust.** Yu Li, Qiang Hu, Yao Zhang, Lili Quan, Jiongchi Yu, Junjie Wang. arXiv:2603.15661v1, 9 Mar 2026. [Source](https://arxiv.org/abs/2603.15661)
- LLM coding teams exchange messages, not episodic memories. Trust is Beta-shaped, alpha/(alpha+beta), with failures weighted more than successes; below 0.3 the agent is isolated and replaced by a clean copy (Sections 4.4-4.5). The evidence is an audit and a jury vote, not the receiver's own experience. [Source](https://arxiv.org/abs/2603.15661)
- Averages (Table 1), defence success / task success: no defence 0.0 / 85.4; zero-trust 94.8 / 66.5; DynaTrust 92.4 / 84.9 with 2.2% false alarms. [Source](https://arxiv.org/abs/2603.15661)
- Limit stated (Section 6): "the consensus mechanism relies on the assumption that most selected experts are honest". Its abstract says +41.7%, while the averages in the text (92.4 and 48.7) differ by 43.7 points. [Source](https://arxiv.org/abs/2603.15661)

**Toward Characters Who Observe, Tell, Misremember, and Lie.** James Owen Ryan, Adam Summerville, Michael Mateas, Noah Wardrip-Fruin. "Experimental AI in Games: Papers from the AIIDE 2015 Workshop", pp. 56-62. [Source](https://cdn.aaai.org/ojs/12825/12825-52-16341-1-2-20201228.pdf)
- The closest NPC work. Townspeople pass on beliefs, forget, misremember and lie. The strength of a heard statement depends on the listener's **liking** (affinity) for the source and on the source's own belief strength, not on a checked record of honesty. [Source](https://cdn.aaai.org/ojs/12825/12825-52-16341-1-2-20201228.pdf)
- Learned distrust is left as future work: "we envision characters who discover they have been lied to revising their affinities toward the liars, or even confronting them." No numerical evaluation. [Source](https://cdn.aaai.org/ojs/12825/12825-52-16341-1-2-20201228.pdf)

**The Beta Reputation System.** Audun Josang (printed Jøsang), Roslan Ismail. 15th Bled Electronic Commerce Conference, Bled, Slovenia, June 17-19, 2002. [Source](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf)
- With r good and s bad experiences, expected honesty = (r+1)/(r+s+2). Feedback is discounted by the reputation of its giver ("feedback from highly reputed agents should carry more weight than feedback from agents with low reputation rating", Section 2.5), and old feedback fades with a forgetting factor (Section 2.6). [Source](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf)
- Worked examples only, no experiment with liars. Limit stated (Section 4): "We have not tried to address the problem of immunity against agents changing identities". [Source](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf)

**Multi-Agent Memory from a Computer Architecture Perspective: Visions and Challenges Ahead.** Zhongming Yu, Naicheng Yu, Hejia Zhang, Wentao Ni, Mingrui Yin, Jiaying Yang, Yujie Zhao, Jishen Zhao. Architecture 2.0 '26, arXiv:2603.10062v2, 30 Mar 2026. [Source](https://arxiv.org/abs/2603.10062)
- A position paper: no experiments, no liars, no trust. Useful only as motivation: "without coordination, agents overwrite each other, read stale information, or rely on inconsistent versions of shared facts" (Section 3). [Source](https://arxiv.org/abs/2603.10062)

**Language Grounded Multi-agent Reinforcement Learning with Human-interpretable Communication (LangGround).** Huao Li, Hossein Nourkhiz Mahjoub, Behdad Chalaki, Vaishnav Tadiparthi, Kwonjoon Lee, Ehsan Moradi-Pari, Michael Lewis, Katia Sycara. NeurIPS 2024, arXiv:2409.17348v2. [Source](https://arxiv.org/abs/2409.17348)
- Shares message vectors aligned with language, in Predator-Prey and a search-and-rescue task. "We consider fully cooperative settings" (Section 3). No liars and no trust, so it is background for communication only. [Source](https://arxiv.org/abs/2409.17348)

#### Similarity recall is known to break when stored items are false
- AgentPoison (Zhaorun Chen, Zhen Xiang, Chaowei Xiao, Dawn Song, Bo Li; 2024): very few poisoned records in a similarity-searched memory (for example 20 of 23k) steer LLM agents; average retrieval success 81.2%. [Source](https://arxiv.org/abs/2407.12784)
- MINJA (Shen Dong, Shaochen Xu, Pengfei He, Yige Li, Jiliang Tang, Tianming Liu, Hui Liu, Zhen Xiang; NeurIPS 2025): an ordinary user plants records only by asking questions; average injection success 98.2%, attack success 76.8%. [Source](https://arxiv.org/abs/2503.03704)
- Geometric Algorithms for k-NN Poisoning (Diego Ihara Centurion, Karine Chubarian, Bohan Fan, Francesco Sgherzi, Thiruvenkadam S Radhakrishnan, Anastasios Sidiropoulos, Angelo Straight; 2023) gives an algorithm that nearly optimally picks which labels to flip to break a k-nearest-neighbour classifier. It also notes that nearest-neighbour methods "are naturally robust due to the presence of an inherent majority voting mechanism" (Section 1.1). [Source](https://arxiv.org/abs/2306.12377)
- Label Sanitization against Label Flipping Poisoning Attacks (Andrea Paudice, Luis Muñoz-González, Emil C. Lupu; 2018): with 20% flipped labels a **linear** classifier's error grew 2.8, 6.0 and 4.5 times on three datasets, and relabelling by near neighbours mostly repaired it. This is a content check without any sender. [Source](https://arxiv.org/abs/1803.00992)

### Inferences
- Safe wording: "We did not find earlier work that lets each agent learn trust in every sender from its own experience and use it inside similarity recall of shared episodic memories, and that compares this with not sharing." Do not write "first" or "nobody".
- Not new, and should be cited as known: Beta-style trust, weighting a source by trust, liars cancelling the benefit of sharing, learned trust in advisers, similarity recall being easy to poison.
- Freire & Verschure is the natural direct predecessor. The step beyond it is from random noise to senders who lie, plus learned trust.
- Two readings of "hurts" must be kept apart: worse than honest sharing (shown many times) and worse than **not sharing at all** (EquiMem Appendix E.8 for some defended memories; Vial et al. show equal to alone, not worse). An experiment needs a no-sharing baseline to claim the second.

### Gaps
- Not finding a paper is weak evidence. Searches were web searches in English; no systematic database search was done.
- BRNES (weighted sharing of experience among RL agents with Byzantine attackers) may be close, and was seen only as a search result. Read it before submission: [PDF](https://par.nsf.gov/servlets/purl/10509072).
- TRAVOS (Teacy, Patel, Jennings, Luck, 2006) judges reporters by how accurate their past opinions were, which is close to the learning rule here. Only its abstract-level description was seen: [page](https://eprints.soton.ac.uk/262129/).
- EquiMem reports the fall below "no memory" mainly in a figure, so exact values could not be read.

## Q2. Which works separate the effect of trust from the effect of attention or similarity?

### Takeaway
A few do it well, in different ways: swapping who is reliable (ECL), sweeping the trust weight against similarity (Karunanidhi), and removing only the source label (Nous). We did not find a clean 2x2 test (similarity weighting on/off x learned trust on/off) on shared episodic memories.

### Cited Findings
- **Swap test.** Epistemic Context Learning: Building Trust the Right Way in LLM-Based Multi-Agent Systems (Ruiwen Zhou, Maojia Song, Xiaobao Wu, Sitao Cheng, Xunjian Yin, Yuxi Xie, Zhuoqun Hao, Wenyue Hua, Liangming Pan, Soujanya Poria, Min-Yen Kan; arXiv:2601.21742v1, 29 Jan 2026) swaps the reliable and unreliable peers at test time ("Flip"). A model that truly uses history must get worse. Ordinary models changed little (for example 86.5% to 81.1%, Table 2), so they were judging the present text. With the paper's method, Gemini 3 Flash fell from 96.7% to 46.7% on MMLU-Pro (Appendix D.3), which shows real use of trust. [Source](https://arxiv.org/abs/2601.21742)
- **All-wrong test.** In the same paper, when every peer is wrong, accuracy falls to 5.4-48.7% (Table 2). [Source](https://arxiv.org/abs/2601.21742)
- **Weight against similarity.** Karunanidhi gives the rule: an untrusted memory still wins unless its similarity advantage is smaller than (trust weight x trust gap) / similarity weight. The margin was 0.175 at the shipped weight and 0.544 at the corrected one; the poison's similarity gain was 0.32 (Section 6.3). This explains why the small weight did nothing. [Source](https://arxiv.org/abs/2608.21230)
- **Remove only the source label.** When Does Belief-Based Agent Memory Help? Reliability-Conditional Updating and Provenance-Capped Poisoning Defense (Pranav Singh; arXiv:2606.22030v2, 16 Jul 2026): under a flood of false records, attack success is 0% with the source cap and 100% without it, "confirming that the provenance signal, not the Bayesian arithmetic, is what defends". Bayesian updating helped only when the reliability of each source was known. The labels came from an oracle: "we do not learn or verify tiers". [Source](https://arxiv.org/abs/2606.22030)
- **Remove only the history.** DynaTrust without trust history loses about 5-21% defence success and has 1.96-7.67% more false alarms (Table 2). [Source](https://arxiv.org/abs/2603.15661)
- **Sender against claim.** Peer Learning removes the critic (tests the advice), trust (judges the adviser) and agent values one at a time, but this ablation (Table 2) has no liar; the liar test uses all three together. Without liars trust adds little: scores are 62.6-68.2, random advice 65.0, single agent 59.7. [Source](https://arxiv.org/abs/2312.09950)
- **Learned attention against computed trust.** Gaussian Process Based Message Filtering for Robust Multi-Agent Cooperation in the Presence of Adversarial Communication (Rupert Mitchell, Jan Blumenkamp, Amanda Prorok; arXiv:2012.00508v1, 1 Dec 2020) replaces learned attention with a computed probability that the sender is truthful. Classification accuracy (Table I), without and with the filter: naive liar 0.502 / 0.752, cautious liar 0.549 / 0.735, honest team 0.750 / 0.762. [Source](https://arxiv.org/abs/2012.00508)
- **Attention baseline under attack.** Robust Communicative Multi-Agent Reinforcement Learning with Active Defense (Lebin Yu, Yunbo Qiu, Quanming Yao, Yuan Shen, Xudong Zhang, Jian Wang; arXiv:2312.11545v1, 16 Dec 2023) compares an attention model without defence (TARMAC) with its reliability weighting, and tests an ideal, always-right estimator as the upper limit. The better the estimator, the closer to that limit. [Source](https://arxiv.org/abs/2312.11545)

### Inferences
- Controls to copy: (1) 2x2: similarity weighting x learned trust; (2) Flip: swap honest and lying senders after training; (3) shuffled trust: same values, wrong senders; (4) oracle trust as the upper limit; (5) no sharing; (6) no liars, to show the cost of trust.
- If trust is **added** to a similarity score, report the margin above. If it is **multiplied** (EquiMem ranks by influence x relevance), a sender with trust near 0 can never win on similarity.
- With few liars, plain k-nearest-neighbour voting may already cope, so part of a "trust" gain can really be a voting effect. Vary k.

### Gaps
- No paper read tests learned per-sender trust with similarity recall on and off. This is a real opening, and it is a claim about our reading only.
- For ADMAC, exact values are in figures and were not readable.

## Q3. What are standard assumptions on the share and behaviour of liars?

### Takeaway
There is no single standard. Common choices are one fixed liar, 17-50% of agents, or about 1% of records; and always-wrong, random, sleeper, targeted, or defence-aware behaviour. A convincing test uses several shares up to 50% or more, and at least always-wrong, sleeper and targeted liars.

### Cited Findings

| Paper | Share of liars or false records | Behaviour |
|---|---|---|
| [RLTC](https://arxiv.org/abs/2205.12880) | 0, 25, 50, 75% of agents (9 or 16) | always sends 0, or random 0/1 |
| [ECL](https://arxiv.org/abs/2601.21742) | 3 of 4 peers deceptive (adversarial setting) | wrong answers; Flip and All-Wrong tests |
| [EquiMem](https://arxiv.org/abs/2605.09278) | 1, 2, 3 of 6 (17, 33, 50%) | adapts to the defence; collusion |
| [Vial et al.](https://arxiv.org/abs/2007.03812) | 10 or 15 malicious with 25 honest | uniform random, or all-knowing; the proof covers any strategy |
| [Peer Learning](https://arxiv.org/abs/2312.09950) | 1 adversary | always advises away from the goal |
| [MIMPA](https://arxiv.org/abs/2611.31307) | 1 of 3 | targeted, planted during honest-looking work |
| [SuperLocalMemory](https://arxiv.org/abs/2603.02240) | 1 of 10 | poisoner; sleeper that turns after 100 of 200 operations |
| [DynaTrust](https://arxiv.org/abs/2603.15661) | 1 harmful task per 5 normal ones | sleeper agents with triggers |
| [GP filter](https://arxiv.org/abs/2012.00508) | 1 of 6; 1-3 of 8 | faulty, naive, cautious, omniscient |
| [ADMAC](https://arxiv.org/abs/2312.11545) | each message changed with probability 0 to 0.3 | noise and optimised attacks |
| [Karunanidhi](https://arxiv.org/abs/2608.21230) | 1.2% of records | plain false statements, does not adapt |
| [AgentPoison](https://arxiv.org/abs/2407.12784) | for example 20 of 23k records | targeted, with a trigger |
| [Freire & Verschure](https://arxiv.org/abs/2412.20271) | every copy | random loss, 0 or 10% per element |
| [Ryan et al.](https://cdn.aaai.org/ojs/12825/12825-52-16341-1-2-20201228.pdf) | any character | lies depend on affinity; false value chosen at random |

- Trust-based Consensus in Multi-Agent Reinforcement Learning Systems (Ho Long Fung, Victor-Alexandru Darvariu, Stephen Hailes, Mirco Musolesi; arXiv:2205.12880v2, 30 May 2024): agents learn by Q-learning whether to trust each grid neighbour. This beats trusting everyone, but trust accuracy stays "relatively low" and below an oracle; 30 seeds. [Source](https://arxiv.org/abs/2205.12880)
- The sleeper pattern is old: Jøsang and Ismail (2002, Section 1) describe an eBay fraud where sellers first built a good reputation. [Source](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf)

### Inferences
- "Always flips the truth" is the easiest liar for a trust learner, because a perfectly reversed message is as informative as a true one. Random and part-time liars are harder. State this openly.
- Suggested grid: 0, 25, 50, 75% liars x {always flip, random, sleeper, lies on one topic only}. Add an honest but mistaken sender, which few of the papers read include (Peer Learning's untrained novice is one).
- With more than half lying, majority voting fails by design. Trust learned from own experience does not need an honest majority, which is its strongest selling point, if tested.

### Gaps
- No survey that ranks these assumptions by how common they are was read; the table covers only the papers above.
- Real liar shares in games or deployed bots are not reported in any paper read.

## Q4. What are the known weaknesses of trusting the sender, compared with testing the claim itself?

### Takeaway
Sender trust is slow against sleepers, blind to new identities, fooled by lies passed on by a trusted agent, and throws away true messages from distrusted senders. Testing the claim avoids these, but needs knowledge that the receiver often does not have. The literature points to using both.

### Cited Findings

**Weaknesses of trusting the sender**

| Weakness | Evidence |
|---|---|
| Slow against sleepers | In DynaTrust's 100-turn case study the attacker is isolated only at turn 69, when trust reaches 0.226. [Source](https://arxiv.org/abs/2603.15661) |
| Good record, then betrayal | ECL's impact statement warns of "over-reliance on historically reliable peers who may later fail or become compromised". [Source](https://arxiv.org/abs/2601.21742) |
| New identity | Jøsang and Ismail leave agents "changing identities" unsolved (Section 4). [Source](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf) |
| Lies passed on by a trusted agent | In Nous, sending the poison through a trusted intermediary returns attack success to 100%. [Source](https://arxiv.org/abs/2606.22030) MIMPA shows authorship being lost inside team records. [Source](https://arxiv.org/abs/2611.31307) The Misattribution Gap (Tanzim Ahad et al., 2026) names this a "Trust Laundering Chain". [Source](https://arxiv.org/abs/2605.22842) |
| True messages thrown away | When the needed evidence came from the untrusted channel and there was no poison, accuracy fell from 0.8583 to 0.0417. [Source](https://arxiv.org/abs/2608.21230) In Nous a true correction from a low-trust source cut accuracy from 100% to 54%. [Source](https://arxiv.org/abs/2606.22030) |
| Honest agents punished | In Vial et al. honest agents block each other by mistake early on, so blocks must be short at first (Remark 4). [Source](https://arxiv.org/abs/2007.03812) |
| Dishonest majority or collusion | DynaTrust's jury needs a mostly honest group (Section 6). [Source](https://arxiv.org/abs/2603.15661) |

**Weaknesses of testing the claim**
- The receiver may not know enough. Peer Learning, Section 3: the critic can fail because the agent's "own Q-function is currently underfit"; it also "only evaluates the advice, and not the advice-giver". [Source](https://arxiv.org/abs/2312.09950)
- ADMAC states the same limit: where messages carry unique information, "judging whether a message is reliable is hard" (Conclusion). [Source](https://arxiv.org/abs/2312.11545)
- Reading the text is not enough: "Distinguishing a false assertion from a true one generally requires external grounding beyond the text being screened" (Karunanidhi, Section 8). [Source](https://arxiv.org/abs/2608.21230)
- A model that scores content can be confidently wrong: in Memory Poisoning Attack and Defense on Memory Based LLM-Agents (Balachandra Devarangadi Sunil, Isheeta Sinha, Piyush Maheshwari, Shantanu Todmal, Shreyan Mallik, Shuchi Mishra; 2026), 54 of 82 entries accepted with full trust were poison, so the defence worked as "a 'confidence filter' rather than a 'security filter'" (Section 9). [Source](https://arxiv.org/abs/2601.05504)
- A lie close enough to a true message passes any filter that leaves honest teams unharmed (GP filter, Section VIII). [Source](https://arxiv.org/abs/2012.00508)

**When to prefer the sender.** ECL: "When correctness cannot be established from the current interaction alone, the problem naturally shifts from evaluating what is said to evaluating who is speaking." [Source](https://arxiv.org/abs/2601.21742)

**Security view.** Torra and Bras-Amorós (2026) ask for provenance records and "A reputation and trust system between agents" for memory (Section 3.4), but give no experiment on it. [Source](https://arxiv.org/abs/2603.20357)

### Inferences
- Learning trust by comparing messages with one's own experience is a mix: it tests claims where the receiver has evidence, then carries the result to claims it cannot test. Its weak point follows directly: **a sender can be honest where it is checked and lie where it is not.** This topic-specific liar should be tested or listed as a limit.
- Trust also needs overlap. If the receiver has no matching experience, trust stays at its starting value, so the starting value and the number of overlapping cases should be reported.
- If the world changes, an honest but old memory looks like a lie. Trust should fade (the 2002 forgetting factor) or compare only recent memories.
- Cheap improvements supported by the papers: a forgetting factor (Jøsang and Ismail), a cap on how many recalled memories one sender may fill (recommended but untested by Karunanidhi), keeping the original author with each memory, and trust per topic (our suggestion, not from a paper).

### Gaps
- No paper read compares sender trust, claim testing and both together, under the same liars and on the same shared episodic memory.
- The laundering claim that trust scores are "malleable" is quoted by Karunanidhi from Louck (arXiv:2606.24322), which was not read.
- Most 2026 sources are preprints, several by a single author or from a company, and were not independently checked.
