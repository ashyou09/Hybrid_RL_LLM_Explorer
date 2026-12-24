# References

Every entry marked ✅ was looked up (title, authors, venue) on the venue's page, arXiv or DBLP on 2026-12-23.
What was checked is the bibliographic entry and the abstract, **not** every page: read a paper before citing a
detail from it. BibTeX for all of them: [`paper/refs.bib`](../paper/refs.bib).

## Safe RL and shields

| Reference | What it does | Gap we address | |
|---|---|---|---|
| Alshiekh et al., *Safe Reinforcement Learning via Shielding*, AAAI 2018 ([arXiv](https://arxiv.org/abs/1708.08611)) | Blocks unsafe actions; the safety rule is given in formal logic | The rule must be known in advance; ours is learned from deaths | ✅ |
| Saunders et al., *Trial without Error*, AAMAS 2018 ([arXiv](https://arxiv.org/abs/1707.05173)) | A human blocks catastrophes, then a classifier imitates the human | Needs a human watching; we use the agent's own deaths | ✅ |
| Yang et al., *Safe RL with Natural Language Constraints*, NeurIPS 2021 ([arXiv](https://arxiv.org/abs/2010.05150)) | Agent obeys safety constraints written in text | The constraints are given and assumed true; ours are written by the system and may be wrong | ✅ |
| Chua et al., *Learning Natural Language Constraints for Safe RL of Language Agents*, 2025 ([arXiv](https://arxiv.org/abs/2504.03185)) | Learns text constraints from demonstrations | Closest work. Its abstract mentions neither hazards with unseen names, nor testing the constraints, nor sharing between agents: read it in full before submitting | ✅ |

## Language models that learn from experience

| Reference | What it does | Gap we address | |
|---|---|---|---|
| Shinn et al., *Reflexion*, NeurIPS 2023 ([page](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract.html)) | An LLM agent writes reflections after failures | Reflections are reused unverified by the same LLM agent | ✅ |
| Zhao et al., *ExpeL*, AAAI 2024 ([arXiv](https://arxiv.org/abs/2308.10144)) | Extracts insights from past tasks | Same; the actor is an LLM, not a small RL agent | ✅ |
| Chen et al., *AutoManual*, NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2405.16247)) | Agents build a rule manual by interaction | Same | ✅ |
| Du et al., *ELLM*, ICML 2023 ([arXiv](https://arxiv.org/abs/2302.06692)) | An LLM suggests goals that guide exploration | Uses the prior; does not test what happens when it is wrong | ✅ |
| Huang et al., *Language Models as Zero-Shot Planners*, ICML 2022 ([arXiv](https://arxiv.org/abs/2201.07207)) | LLM plans need grounding in executable actions | Motivation for leaving control to RL | ✅ |

## Wrong priors

| Reference | Used for | |
|---|---|---|
| Wu et al., *Reasoning or Reciting?*, NAACL 2024 ([doi](https://doi.org/10.18653/v1/2024.naacl-long.102)) | LLMs get worse on counterfactual versions of familiar tasks: the reason for our counter-intuitive worlds | ✅ |
| Xu et al., *Knowledge Conflicts for LLMs: A Survey*, EMNLP 2024 ([doi](https://doi.org/10.18653/v1/2024.emnlp-main.486)) | What happens when context contradicts what the model knows | ✅ |

## Many agents, sharing and trust

| Reference | Used for | |
|---|---|---|
| Li et al., *LangGround*, NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2409.17348)) | RL agents with human-readable messages. The proposal credited "Zhang et al." in one place: wrong | ✅ |
| Zhang et al., *ReAd*, Findings of ACL 2025 ([doi](https://doi.org/10.18653/v1/2025.findings-acl.84)) | RL feedback refines LLM plans. The proposal gave no venue | ✅ |
| Park et al., *Generative Agents*, UIST 2023 ([doi](https://doi.org/10.1145/3586183.3606763)) | Information spreads between LLM agents without checks | ✅ |
| Chen et al., *AgentPoison*, NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2407.12784)) | Poisoned memories hijack LLM agents | ✅ |
| Kamvar et al., *EigenTrust*, WWW 2003 ([doi](https://doi.org/10.1145/775152.775242)) | Classic reputation in peer-to-peer networks | ✅ |
| Yu et al., *Multi-Agent Memory from a Computer Architecture Perspective*, 2026 ([arXiv](https://arxiv.org/abs/2603.10062)) | Position paper on shared agent memory. It has no experiments: do not cite numbers from it | ✅ |

## Memory as attention

| Reference | What it does | Gap we address | |
|---|---|---|---|
| Vaswani et al., *Attention Is All You Need*, NeurIPS 2017 ([arXiv](https://arxiv.org/abs/1706.03762)) | The query–key–value rule we use for recall | — | ✅ |
| Pritzel et al., *Neural Episodic Control*, ICML 2017 ([page](https://proceedings.mlr.press/v70/pritzel17a.html)) | RL agent that looks up similar past states | Reads its own memory only; no senders, no trust | ✅ |
| Schaul et al., *Prioritized Experience Replay*, ICLR 2016 ([arXiv](https://arxiv.org/abs/1511.05952)) | Surprising experiences are replayed more | Uses surprise for training, not for forgetting or sharing | ✅ |
| Zhong et al., *MemoryBank*, AAAI 2024 ([arXiv](https://arxiv.org/abs/2305.10250)) | Forgetting curve for chatbot memory | Hand-set decay; no danger, no sharing | ✅ |
| Zhang et al., *Learn to Memorize*, 2025 ([arXiv](https://arxiv.org/abs/2508.16629)) | **Learns** the weights of relevance, importance and recency | So "learned memory weights" is **not new**. No unreliable senders in its abstract | ✅ |
| Wei et al., *FadeMem*, 2026 ([arXiv](https://arxiv.org/abs/2601.18642)) | Decay depends on relevance and use | Same | ✅ |
| Chen & Cheng, *Learning What to Remember*, 2026 ([arXiv](https://arxiv.org/abs/2606.12945)) | One learned value drives saving, forgetting and recall | **Very close to Level 11.** Tested on chat questions, not on an acting agent. Read in full before submitting | ✅ |
| Bhardwaj, *SuperLocalMemory*, 2026 ([arXiv](https://arxiv.org/abs/2603.02240)) | Bayesian trust against memory poisoning, with sleeper attacks | Close to our trust term; judged as a memory system, not in an acting agent's deaths | ✅ (search listing) |

## Joining rules, memory and RL (Level 12)

Checked through search listings of the arXiv and ACL pages, not read in full.

| Reference | What it does | Gap we address | |
|---|---|---|---|
| Shahmansoori, *PRECEPT*, 2026 ([arXiv](https://arxiv.org/abs/2603.09641)) | Rule retrieval, Bayesian source reliability, dropping rules that fail | **Closest work. Read in full before submitting.** Rules are matched exactly; no learned attention over episodes | ✅ |
| Yuan et al., *RPMS*, 2026 ([arXiv](https://arxiv.org/abs/2603.17831)) | Rules + episodic memory for LLM planners; rules win conflicts | Reliance on rules is fixed, not learned; no liars | ✅ |
| Yang et al., *Agentic Episodic Control*, Findings of ACL 2026 ([page](https://aclanthology.org/2026.findings-acl.654/)) | LLM describes states for an episodic RL memory | No senders, no trust | ✅ |
| Jain & Grossmann, 2025 ([arXiv](https://arxiv.org/abs/2510.08779)) | RL policy learns to use or ignore LLM hints | Same idea as our learned LLM weight, without memory or sharing | ✅ |
| Shoaeinaeini & Harrison, 2024 ([arXiv](https://arxiv.org/abs/2411.14457)) | LLM's own uncertainty sets its influence on RL | We learn the influence from outcomes | ✅ |

## Forgetting, characters and trust (added 2026-12-24)

From the literature review ([report](../reports/NPC%20memory%20research%20gaps.md)). Checked through search listings, not read in full.

| Reference | Why it matters here |
|---|---|
| Ryan et al., *Toward Characters Who Observe, Tell, Misremember, and Lie*, 2015 | *Talk of the Town*: NPCs that forget, gossip and lie existed in 2015. **We cannot claim these abilities as new** |
| Kim et al., *A Machine with Short-Term, Episodic, and Semantic Memory Systems*, AAAI 2023 | An RL agent learned what to forget with 1–32 slots |
| Yalnizyan-Carson & Richards, *Forgetting Enhances Episodic Control*, 2022 | Forgetting can improve RL memory; there, dropping the least recently updated memory worked |
| Zhang et al., *H2O*, NeurIPS 2023 | Dropping what gets little attention, in the cache of a language model |
| Hong & He, *ACAN*, 2025 | Trains cross attention over the memories of generative agents |
| Lipton et al., 2016 | Learners forget rare catastrophes and repeat them |
| Richards & Frankland, *The Persistence and Transience of Memory*, Neuron 2017 | Forgetting serves decisions, in people too |
| Doll et al., 2009 | People keep following false instructions against their own experience; our NPC does not |

Full entries: [`paper/refs.bib`](../paper/refs.bib).

## Tools and method

| Reference | Used for | |
|---|---|---|
| Chevalier-Boisvert et al., *Minigrid & Miniworld*, NeurIPS 2023 D&B ([arXiv](https://arxiv.org/abs/2306.13831)) | The environment | ✅ |
| Wang et al., *MiniLM*, NeurIPS 2020 ([arXiv](https://arxiv.org/abs/2002.10957)) | The sentence embeddings | ✅ |
| Hanjie et al., *Grounding Language to Entities and Dynamics*, ICML 2021 ([page](https://proceedings.mlr.press/v139/hanjie21a.html)) | RL agents that read descriptions of entities | ✅ |
| Agarwal et al., *Deep RL at the Edge of the Statistical Precipice*, NeurIPS 2021 ([arXiv](https://arxiv.org/abs/2108.13264)) | Why we report intervals over training runs | ✅ |

## Not checked yet

| Reference | Why it may matter |
|---|---|
| Reimers & Gurevych, *Sentence-BERT*, EMNLP 2019 | Origin of sentence embeddings of this kind |

**Novelty.** Our searches found no paper that turns an RL agent's own deaths into LLM-written rules and tests them as
a shield on hazards with unseen names. That is "we found none", not "none exists": search again before submitting.
