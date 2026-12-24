# Measuring what NPC forgetting costs in deaths

**The project fills gaps in measurement, not gaps in ideas, and its strongest claim, the one closest to a paper, is about forgetting.** The result: with 16 memory slots, dropping the least attended memory instead of the oldest cuts deaths per life from 37.4 to 16.9, with no language model involved ([Level 11](../conclusion/level_11/paper.md)). We found no earlier study that compares forgetting rules by how often an acting agent dies. Almost every ingredient is already published: learned memory weights, forgetting by attention or surprise, trust scores for sources, rules combined with memories, and NPCs that forget and lie. The paper must therefore never say "first" about any of them. The full hybrid (82.8% success) is not yet evidence about language models, because its answers were written by hand to be correct ([Level 12](../conclusion/level_12/paper.md)). A run with three real, blind open models (Llama 3.1 8B, Qwen 2.5 7B, Llama 3.2 3B) is in progress and **has no results yet**, so this report does not guess them. The best target is IEEE CoG 2027, with full papers due 1 March 2027 **[S]**. The needed work is a real-model result, a second environment, stronger forgetting baselines, 20 to 30 runs, and opening about 16 papers that we could only see through search summaries.

**How to read the labels.** Most paper sites were blocked during the research, so every outside fact carries a label. Do not copy a number marked [S] or [2nd] into the paper before opening the PDF.

| Label | Meaning |
|---|---|
| **[S]** | Seen only in a search summary |
| **[2nd]** | Seen only on a third-party page |
| **[A]** | Abstract read |
| **[P]** | Full paper read |
| **[R]** | Read in the authors' own code repository |
| **[calc]** | Calculated by us |

Numbers without a label come from this project's own write-ups. "Not found" means not found in our searches. It does not prove that nothing exists.

## Five gaps are real; two are filled without an LLM

Two 2026 reviews show where the field is thin. Among 42 papers on LLM-based NPCs, only **31% include long-term memory** ([mapping study](https://arxiv.org/abs/2611.05427)) **[S]**. A second review coded 113 works on game-agent memory and names **explicit forgetting** as an almost empty area ([SBGames 2026](https://sol.sbc.org.br/index.php/sbgames/article/view/45411)) **[S]**. NPC memory is also often judged by how believable it looks. *Generative Agents*, for example, asked 100 people to rank interview answers ([ACM](https://dl.acm.org/doi/fullHtml/10.1145/3586183.3606763)) **[S]**. This project asks a different question: does the memory keep the character alive?

| Gap in the literature | What the project adds | State today |
|---|---|---|
| **1. Forgetting rules compared by deaths** of an acting agent with few slots | 37.4 → 16.9 deaths per life; no LLM | **Filled for this one testbed**; needs harder baselines |
| **2. Does one learned score help every memory job?** | It helps forgetting but loses at recall: copying the nearest memory wins by 2.6 points | **Filled for this one testbed**; an honest negative result |
| **3. Trusting the sender versus testing the claim**, with liars who lie only about dangers or only about safe things, and the cost counted in deaths | Testing stays at 87.7% under all four attacks ([evidence map](../conclusion/evidence_map.md)) | **Partly filled**; rests on hand-written LLM answers |
| **4. Does an agent with a bad LLM fall back to its no-LLM level?** | With 50% wrong matches: 71.5% against 71.9% for memory alone | **Partly filled**; errors were simulated |
| **5. An LLM rule from a single failure, used as one learned term** beside similarity, age, surprise and trust, with liars and a changing world | Hybrid 82.8%, memory alone 71.9%, rules alone 77.0% | **Open** until real models are measured |

**Gap 1 is the strongest, with one weakness.** Forgetting the *least surprising* memory works as well as forgetting the least attended one ([Level 11](../conclusion/level_11/paper.md)). The safe message is therefore "do not forget by age", not "attention is the best way to forget". The result also fits an older finding: a learning agent forgets rare disasters and then repeats them ([Intrinsic Fear, 2016](https://arxiv.org/abs/1611.01211)) **[S]**. The project shows the same problem in a small, readable memory and shows a cheap fix.

**Gap 2 is useful because it is negative.** The best 16-slot NPC recalls by plain similarity and forgets by attention. It reaches 73.5%, almost the same as unlimited memory at 73.6%. Other fields also report that simple nearest-neighbour lookup matches complex learned methods ([kNN routing study](https://arxiv.org/pdf/2505.12601)) **[S]**, and one memory study advises reporting "what was kept" and "what was found" separately ([2610.00366](https://arxiv.org/abs/2610.00366)) **[S]**.

**Gap 3 needs careful wording.** The two predictions about trust in Level 9 (that trust helps against open liars, and that sleepers beat trust) went in the expected direction but were **not significant** ([evidence map](../conclusion/evidence_map.md)). The README sentence "part-time liars fool trust" is therefore stronger than the evidence. In Level 11, trust-weighted sharing beats naive copying by 9.0 points, but it beats an NPC that copies its own nearest memory and listens to *nobody* by only 1.4 points. The paper must print both numbers.

**Gaps 4 and 5 depend on real models.** We found no reinforcement learning (RL) study that reports, in numbers, a corrupted LLM ending at the no-LLM level. Poisoned guidance has been reported to end far below it: reward fell from 20.4 to −16.3 in a single NetHack run ([Untrusted Guidance](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6869558)) **[S]**. This makes the fallback question worth answering. The project's own result is "no more than 3 points worse", not "equal": the interval for the difference, −0.7 to −0.1, lies just below zero.

One more tension needs a sentence in the paper. **The hybrid wins on exam success, not on survival.** It dies 14.2 times per life, the same as rules alone, and memory alone dies 15.6 times. If the paper sells itself on deaths, the hybrid cannot be its headline.

## Ten claims the paper must not make

The table pairs each tempting claim with the work that already did it, and gives a sentence that is still true.

| Do not write | Because | Write instead |
|---|---|---|
| "First to learn memory weights" | [TraceRetain](https://arxiv.org/html/2606.29178), [TokenWorth](https://arxiv.org/abs/2610.26453) and a [seven-factor value model](https://arxiv.org/abs/2606.12945) all learn them **[S]** | "Prior work scores answers or task success; we score deaths" |
| "First single score for saving, forgetting and recalling" | The seven-factor model uses one score for all three and has a "reliability" factor **[S]** | "We add prediction-error surprise, sender trust and the choice of what to share" |
| "First to forget by attention" | [H2O](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6ceefa7b15572587b78ecfcebb2827f8-Abstract-Conference.html) drops low-attention items inside language models (2023) **[S]** | "We apply the same idea to life events" |
| "First to learn what to keep in few slots" | [Young et al. 2018](https://arxiv.org/abs/1806.00540); [Kim et al. 2023](https://ojs.aaai.org/index.php/AAAI/article/download/25075/24847) even tested 16 slots **[S]** | "We test this under danger, change and liars" |
| "First NPCs that forget, gossip or lie" | [*Talk of the Town*](https://ojs.aaai.org/index.php/AIIDE/article/view/12825) did this in 2015 **[S]**; the draft does not cite it | "We measure what forgetting and trust are worth" |
| "A new trust formula" | (good+1)/(total+2) is the textbook average of a Beta score, used since [2002](https://www.mn.uio.no/ifi/english/people/aca/josang/publications/ji2002-bled.pdf) **[S]** | "We use a standard Beta trust score" |
| "First to test sleepers against trust" | [SuperLocalMemory](https://arxiv.org/abs/2603.02240), [DynaTrust](https://arxiv.org/html/2603.15661v1), [MiniRep](https://arxiv.org/abs/2609.39297) **[S]**; on-off liars known since [2006](https://researchr.org/publication/SunHYL06/bibtex) **[S]** | "We compare the *direction* of the lie: false danger or false safety" |
| "First to show that checking claims has a cost" | [Robot swarms, 2023](https://doi.org/10.1038/s41598-023-46238-1): sceptical robots resist liars but collect less when nobody lies **[P]** | "We count the cost in the checker's own deaths" |
| "First to show rules plus memory beat each alone" | [ExpeL](https://ojs.aaai.org/index.php/AAAI/article/download/29936/31635) (AAAI 2024) and [RPMS](https://arxiv.org/abs/2603.17831) (2026) **[S]** | "We make the rule one learned term and test it with a bad reader" |
| "First to learn how much to rely on an LLM" | [Jain and Grossmann](https://arxiv.org/abs/2510.08779), [TrustFlow](https://neurips.cc/virtual/2026/poster/149919) **[S]** | "We measure whether the agent returns to its no-LLM level" |

**Two sentences look safe now, if "to our knowledge" stays in them and the PDFs are checked first.** One: "We did not find prior work that compares forgetting rules by how often an acting agent dies." Two: "We did not find a direct comparison of sender trust with claim testing for shared agent memories under topic-selective liars, with the cost counted in deaths." The second could still fall. One paper may already trade checking against cost, and our two searches disagreed about it ([2601.05504](https://arxiv.org/pdf/2601.05504)) **[S]**. Similarly, "nobody measures memory by safety" is false, because driving studies report collision rates ([Agent-Driver](https://arxiv.org/pdf/2311.10813v4)) **[S]**.

**"Human-like memory" should become "inspired by human memory".** The README says that for people, gossip counts for as much as the person who tells it. Experiments point the other way: people kept following false instructions despite their own experience ([Doll 2009](https://doi.org/10.1016/j.brainres.2009.07.007)) **[A]**, and repeated claims felt truer even to people who knew better ([Fazio 2015](https://doi.org/10.1037/xge0000098)) **[A]**. Very *expected* events are also remembered well, not only surprising ones ([Quent 2022](https://doi.org/10.1177/09567976221109134)) **[A]**. The best supporting source is the view that forgetting exists to improve decisions ([Richards and Frankland 2017](https://doi.org/10.1016/j.neuron.2017.04.037)) **[A]**.

## Real models and harder baselines decide acceptance

**The first job is to finish and report the real-model run, whatever it shows.** The hybrid needs about 9 of 10 rule–tile matches to be right for a clear gain: +10.9 points at 0% error, +4.4 at 10% and only +0.8 at 20% ([Level 12](../conclusion/level_12/paper.md)). Published tests suggest why perfect reading cannot be assumed. GPT-4o judged whether a phrase has a property with 82.6% accuracy ([2502.06086](https://arxiv.org/html/2502.06086)) **[S]**. That is a different task, so it is a warning and not a forecast.

Decide now, before seeing the results, how the paper will treat each outcome. If a model reads well enough, the hybrid becomes a second result. If none does, the paper reports "the design works only above this reading accuracy, and these three models are below it", and "LLM" leaves the title. For each model, report the exact version, prompt, temperature, measured error rate, tokens and time per NPC. Response times of 2.6 to 15 seconds are a known complaint about LLM NPCs ([mapping study](https://arxiv.org/html/2611.05427v1)) **[S]**, and one saved rule per memory is a good answer only if it is measured.

| Priority | Work to do | Why a reviewer will ask |
|---|---|---|
| **Must** | Real blind models, several samples per tile | Hand-written answers say nothing about any model |
| **Must** | A second environment with the same settings | One room cannot support a broad claim. [Mars](https://proceedings.neurips.cc/paper_files/paper/2024/file/1fb6d0b52f5e41b11392841a66dbfe7d-Paper-Datasets_and_Benchmarks_Track.pdf), a Crafter world with changed rules **[S]**, fits best; a multi-room MiniGrid is cheaper |
| **Must** | Forgetting baselines (next table) | "Forget the oldest" is an easy opponent |
| **Must** | 20 to 30 runs, and new worlds per run | Ten runs find an effect of one standard deviation 80% of the time, but only 36% at the strictest corrected level **[calc]** |
| **Should** | Remove one term at a time; vary slots from 4 to 64 and the share of liars from 0 to 80% | Shows which part does the work |
| **Should** | An LLM that is wrong *in a pattern*, and one that turns bad after the weights are learned | Independent errors are the easy case. In bandit tests, LLM starts helped up to about 30% corruption and hurt beyond 50% ([2604.02527](https://arxiv.org/html/2604.02527)) **[S]** |
| **Could** | A small player or observer study | Only needed if the paper says "NPC" without "NPC-like" |

**The baselines should come from the closest rivals, because each one answers a specific doubt.** Rows marked * are our own suggestion. Check the code first, since the project may already run some of them.

| Baseline | Source | Doubt it answers |
|---|---|---|
| Same score without softmax | * | Is it attention, or just a good score? |
| Keep deaths, drop safe events first | * | Does a one-line rule do as well? |
| Drop least surprising; drop at random; drop least recently or least often used | Surprise already ties with attention here | Is learning needed at all? |
| Linear score with searched weights | [TraceRetain](https://arxiv.org/html/2606.29178) **[S]** | How does it compare with a recent system? |
| Trust per topic, trust that fades, second witness | [Conflict Resolution Tracer](https://arxiv.org/abs/2611.41382) **[S]**, [Sun et al.](https://userpages.cs.umbc.edu/nicholas/601/601%20tenMinute%20papers/sun_CommMagazine_draft.pdf) **[S]**, [robot swarms](https://doi.org/10.1038/s41598-023-46238-1) **[P]** | Does testing claims beat *good* trust, or only simple trust? |
| Rules always first | [RPMS](https://arxiv.org/abs/2603.17831) **[S]** | Does learning the weight of the LLM matter? |
| Exact-match rules, deleted after two failures | [PRECEPT](https://github.com/arash-shahmansoori/precept-framework) **[R]** | Same question, with the closest system |

**The statistics are careful, but p-values say little here.** With ten paired runs, the smallest possible p is 0.00195 **[calc]**. Multiplied by the nine tests of Level 11 this gives 0.018, and by the eight p-value tests of Level 12 it gives 0.016 **[calc]**. These are exactly the values the project reports for most of its findings. They mean "all ten runs went the same way", not "the effect is large". Print the raw difference and its interval next to every p-value. State openly that the correction works inside each experiment, not across all 31 hypotheses, and keep the 9 failed predictions visible. A warning from driving research supports new worlds per run: two memory methods both beat no memory in only 1 of 10 resampled memory pools ([2610.27714](https://arxiv.org/abs/2610.27714v1)) **[S]**.

## Open sixteen papers before writing related work

Related work can fail this paper quickly, because several rivals appeared in 2026. The order below puts first the papers that could remove a claim.

| Read to protect | Papers |
|---|---|
| The forgetting claim | [TraceRetain](https://arxiv.org/html/2606.29178), [TokenWorth](https://arxiv.org/abs/2610.26453), [seven-factor model](https://arxiv.org/abs/2606.12945), [Young 2018](https://arxiv.org/abs/1806.00540), [Kim 2023](https://ojs.aaai.org/index.php/AAAI/article/download/25075/24847) |
| The trust-versus-testing claim | [2601.05504](https://arxiv.org/abs/2601.05504), [SuperLocalMemory](https://arxiv.org/abs/2603.02240), [DynaTrust](https://arxiv.org/html/2603.15661v1), [MiniRep](https://arxiv.org/abs/2609.39297) |
| The fallback claim | [TrustFlow](https://neurips.cc/virtual/2026/poster/149919), [Jain and Grossmann](https://arxiv.org/abs/2510.08779), [Asmar and Kochenderfer](https://arxiv.org/abs/2511.12378) |
| The hybrid claim | [PRECEPT](https://arxiv.org/abs/2603.09641), [RPMS](https://arxiv.org/abs/2603.17831), [MIRA](https://arxiv.org/abs/2602.17930v1) |
| The NPC story | [*Talk of the Town*](https://ojs.aaai.org/index.php/AIIDE/article/view/12825) |

Also cite, after opening the PDFs that carry [S]: H2O, Intrinsic Fear, the robot-swarm study, the two mapping studies, Generative Agents and ExpeL. Two more belong on the list. [ACAN](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092450/) learns attention over the memories of game-like characters **[P]**. [Peer Learning](https://ojs.aaai.org/index.php/AAAI/article/view/29061) learns trust in peers from the results of their advice **[S]**. An earlier maze study also deserves a sentence, because replacing the least recently updated memory *worked* there ([Yalnizyan-Carson and Richards 2022](https://doi.org/10.3389/fncom.2022.757244)) **[P]**. In that study a memory is refreshed on every visit. Here, rare dangers are old memories, and that difference explains the opposite result. DynaTrust likewise reports that trust *does* work against sleepers **[S]**, so the paper has to explain why its own setting differs.

**Four numbers are easy to quote wrongly.** The SuperLocalMemory trust gap of 0.90 belongs to a constant poisoner; its sleeper gap is 0.653 ([v1](https://arxiv.org/html/2603.02240v1)) **[S]**. TraceRetain's Precision@5 appears as both 16.6% and 3.8% ([listing](https://lacuna.tiptreesystems.com/work/selective-memory-retention-for-long-horizon-llm-agents/wrk_e24ad3ceda6e6ecbf9d6c3c017edd147)) **[2nd]**. AgentPoison's attack success is about 80% in one version ([project page](https://billchan226.github.io/AgentPoison)) and at least 88% in another ([NeurIPS](https://neurips.cc/virtual/2024/poster/94715)) **[S]**. PRECEPT recovers well after its world changes, but in its logistics task the final lead over ExpeL is not significant, p = 0.76 ([repository](https://github.com/arash-shahmansoori/precept-framework)) **[R]**.

## Aim for IEEE CoG on 1 March 2027

As of 24 December 2026 there are 67 days until the CoG deadline **[calc]**. All dates and rules below are **[S]**: open each official page before planning around it.

| Venue | Date | Length | Fit |
|---|---|---|---|
| **[IEEE CoG 2027](https://cog2027.u-aizu.ac.jp/)** | Full papers 1 March; short papers 15 May | 2026 rule: [8 pages with references](https://groups.google.com/g/proceduralcontent/c/AP_rC-fmxpA); 2027 limit not found | **Best**: games audience |
| [RLJ / RLC 2027](https://groups.google.com/g/rl-list/c/-c8jjWsJNh0) | Rolling; accepted by 1 May to present | [8 recommended, 12 maximum](https://rlj.org/authors-guide) | Good for modest, well-supported claims |
| [TMLR](https://jmlr.org/tmlr/acceptance-criteria.html) | Rolling | Any | Good if results are mostly negative; novelty not required |
| [ALA workshop](https://ala2027.github.io/) | 24 January; answer 26 February | Up to 6 pages for work in progress | Optional practice |
| [AIIDE 2027](http://aiide.org/) | Paper deadline not announced | 2026: over 9 pages risked [desk rejection](https://groups.google.com/g/proceduralcontent/c/ySgy2ubH9jQ) | Backup; home of *Talk of the Town* |

**CoG first, with RLJ or TMLR as the fallback, is our recommendation.** ALA looks attractive as early feedback, but its answer arrives three days before the CoG deadline, too late to reshape the paper. Use it only if a six-page memory paper costs little time and the workshop allows later publication. We could not confirm that rule, or any venue's rule on double submission. If the second environment is not ready by mid-February, a four-page CoG short paper on forgetting alone (15 May) is better than a rushed full paper.

**The 17-page draft must become one story in 8 pages.** We suggest: "An NPC with a small memory should not forget by age; it should recall by similarity, forget by surprise or attention, and weigh gossip by trust." Forgetting gets the main figure. Liars get one table. The hybrid gets a section only if the real models have been measured. Levels 1 to 10 move to the supplement.

**Two formal points can sink the paper by themselves.** CoG reviews are double-blind and papers that reveal the author are rejected without review ([2026 call](https://cog2026.org/cfp)) **[S]**, but the draft prints a public repository link containing a user name. Use an anonymous copy, including for the pre-registration files. The use of AI also goes far beyond language editing here, since an assistant wrote code, stand-in answers, analyses and text. IEEE's general policy asks for AI-generated content to be disclosed in the acknowledgments ([survey quoting it](https://arxiv.org/pdf/2408.09678)) **[S]**. Save prompts, model names and versions now, and make sure the student author can explain and defend every number alone.

## Conclusion

The most valuable thing this project owns is a fair scoreboard, not a new memory formula. Deaths, paired runs, written-down predictions and visible failures let it say which published ideas help an agent survive. That is a smaller claim than "human-like NPC memory", but it is one that rivals with more advanced methods have not made, as far as we could find. It also changes how to treat bad news: if a one-line rule such as "never drop a death" matches learned attention, that is a stronger and more useful result for game makers, not a defeat.

The running experiment can add something even if the hybrid gains nothing. We found no side-by-side test of open models on simple yes/no questions about object properties, and no good measurement of whether a model can name the cause of a failure from a *single* example. Published error rates for exactly those two steps, from three open models, would be useful to others and would show honestly how far the "good reader" assumption is from reality.

*Limits of this report: it rests on four sets of notes, not on a systematic review. Statements about the project come only from its README, evidence map and the Level 11 and 12 papers; its code and the other level papers were not checked. We did not search for prior work on one further finding, that letting the LLM read the most attended memories beats random ones by 7.2 points, so its novelty is unknown.*
