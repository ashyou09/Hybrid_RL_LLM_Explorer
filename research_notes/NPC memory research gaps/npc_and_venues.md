# NPC memory, its link to human memory, and what venues and reviewers ask for (as of 24 December 2026)

**How to read the tags.** Direct fetching of arXiv, conference and publisher sites was blocked in this session, so *no web page could be opened*.
- **[abstract read]** = title, authors, journal, DOI and full abstract retrieved from PubMed. The full paper was not read.
- **[search summary only]** = taken from a search-engine summary of the page. Confirm on the page before printing a number, date or quote.
- **[own calculation]** = computed here. **[repo]** = read in our own repository.
- Nothing is tagged [read page], because nothing qualified. No bibliographic detail was filled in from memory.

## 1. What is published on memory for NPCs and game agents, and how is it evaluated?

### Takeaway
Two 2026 mapping studies give citable, quantified gaps: long-term memory appears in only 31% of 42 LLM-NPC papers, and explicit forgetting is an under-served cell among 113 game-memory works. But NPCs that forget, misremember, gossip and lie are **not new**: Ryan et al. (AIIDE 2015, *Talk of the Town*) built them, and our paper does not cite them. The honest gap is *measurement* (does forgetting or trust change deaths, tested statistically), not the idea.

### Cited Findings

**The two mapping studies (use these to state the gap)**
- Mian, Bradbury, Guéhéneuc, Petrillo, Politowski, *LLM-based NPCs in Video Games: A Systematic Mapping Study*. arXiv 2611.05427, also listed as early access in IEEE Transactions on Games. 377 records screened (ACM DL, IEEE Xplore, Scopus), 42 papers analysed — [arXiv](https://arxiv.org/abs/2611.05427), [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11704098/) [search summary only]
- Same study, share of the 42 papers: short-term memory 60%, world-state grounding 69%, **long-term memory 31%, reflection 38%, retrieval-augmented generation 14%** — [arXiv](https://arxiv.org/abs/2611.05427) [search summary only]
- Same study: the most noticeable gap is the absence of a unified benchmark for NPC believability — [arXiv](https://arxiv.org/pdf/2611.05427) [search summary only]
- Same study: most reviewed architectures do not let NPCs track other NPCs' states or dialogue; a further search summary says **only two** reviewed architectures have NPCs communicating with each other in a game-like context — [arXiv](https://arxiv.org/pdf/2611.05427) [search summary only]
- Santos, Julia, Nascimento, *Memory Architectures for Game Agents: A Systematic Mapping Study Bridging Classical and LLM Paradigms*, SBGames 2026. 113 works coded on temporal horizon, representation, lifecycle operations, grounding target and agent role. **Empty cells: crowd-agent memory and explicit forgetting.** Classical and LLM traditions rarely cite each other. Six open problems, the first being benchmarks — [SBGames](https://sol.sbc.org.br/index.php/sbgames/article/view/45411), [data on Zenodo](https://zenodo.org/records/19796779) [search summary only]. Sources conflict on the span: abstract 1972–2025, Zenodo 2000–2026.
- A third mapping study covers *emotional* memory in LLM NPCs: 54 included studies in the latest replication package, 29 in an earlier version — [Zenodo](https://zenodo.org/records/24999815) [search summary only]

**Closest prior art on NPCs that forget, gossip and lie (must cite)**
- Ryan, Summerville, Mateas, Wardrip-Fruin, *Toward Characters Who Observe, Tell, Misremember, and Lie*, AIIDE proceedings 11(3), 56–62, 2015, doi 10.1609/aiide.v11i3.12825. NPCs observe and form knowledge, pass it on, misremember and forget it, and lie — [AAAI](https://ojs.aaai.org/index.php/AIIDE/article/view/12825) [search summary only]. Other papers cite it as the *Experimental AI in Games* (EXAG) workshop at AIIDE.
- Ryan & Mateas, *Simulating Character Knowledge Phenomena in Talk of the Town*, Game AI Pro 3, ch. 37, 2017. Characters may hold false beliefs for reasons other than lies; the authors describe the system as among the first to support character memory fallibility — [chapter PDF](https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter37_Simulating_Character_Knowledge_Phenomena_in_Talk_of_the_Town.pdf) [search summary only]

**LLM characters with long-term memory**
- Park et al., *Generative Agents*, UIST 2023: retrieval by recency, importance and relevance. 100 online evaluators ranked interview answers for believability; TrueSkill μ: full 29.89, no reflection 26.88, no reflection or planning 25.64, crowdworker 22.95, no memory/reflection/planning 21.21 — [arXiv](https://arxiv.org/pdf/2304.03442), [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3586183.3606763) [search summary only]. The outcome is *believability*, not whether memory improved decisions.
- Same paper, stated limitation: a relatively short timescale and a baseline crowdworker condition — [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3586183.3606763) [search summary only]
- Landwehr, Varis Doggett, Weber, *Memories for Virtual AI Characters*, INLG 2023: memory creation, retrieval and a forgetting model that modifies Ebbinghaus's curve. Evaluated with a GPT-4 fact-checking pipeline — [ACL Anthology](https://aclanthology.org/2023.inlg-main.17/) [search summary only]
- *LARP: Language-Agent Role Play for Open-World Games*: power-law decay of memories from retrieval count and elapsed time — [arXiv 2312.17653](https://arxiv.org/pdf/2312.17653) [search summary only]
- Xu, *Long-Lived Characters, Local Inference: Incremental Memory Maintenance for Game NPCs*, arXiv 2609.18935: replaces outdated NPC memories in the cache of a local model. A secondary write-up reports 3.48 s for eight updates against an estimated 81.64 s for full rebuilds, at about 11,900 tokens. The author says population-level latency still needs measuring — [arXiv](https://arxiv.org/abs/2609.18935), [write-up](https://playablefrontier.com/en/articles/give-npcs-the-current-record-before-they-act/) [search summary only]

**Benchmarks of memory in game-like settings**
- *MineNPC-Task* (Doss, Xu, Rao, Wilson, Kumaravel), arXiv 2601.05215: 44 player-authored Minecraft tasks with machine-checkable validators; logs memory reads and writes. Participants asked for stronger memory persistence — [arXiv](https://arxiv.org/abs/2601.05215) [search summary only]
- *MemGround*, arXiv 2604.14158: three tiers (surface state, temporal associative, reasoning-based) in gamified scenarios — [alphaXiv](https://www.alphaxiv.org/abs/2604.14158) [search summary only]
- *EMemBench*, arXiv 2601.16690: argues that existing benchmarks mostly test question answering over a given history, not memory used interactively — [arXiv](https://arxiv.org/pdf/2601.16690) [search summary only]. This supports our outcome measure (deaths, exam success).

**Problems reported with LLM NPCs**
- *Latency:* response times span 2.6 to 15 seconds in the mapped papers; authors who reported 7, 10 and 15 s per turn called them manageable, but the review sees a clash with real-time genres — [arXiv 2611.05427](https://arxiv.org/html/2611.05427v1) [search summary only]
- *Latency:* a VR interrogation game with GPT-4 Turbo and 18 participants had an average cycle latency of 7 s, growing with conversational context — [arXiv 2507.10469](https://arxiv.org/abs/2507.10469v1) [search summary only]
- *Cost:* the review names cost at player scale as a barrier but says **no reviewed paper quantifies it**; its own figure is an estimate from public API prices — [arXiv 2611.05427](https://arxiv.org/pdf/2611.05427) [search summary only]
- *Six barriers to adoption:* latency, quality-assurance breakdown, cost at player scale, multiplayer synchronisation, content-rating compliance, localisation — [arXiv 2611.05427](https://arxiv.org/html/2611.05427v1) [search summary only]
- *Hallucination:* the review calls for work measuring how hallucination rate changes with model size, i.e. it is discussed more than measured — [arXiv 2611.05427](https://arxiv.org/pdf/2611.05427) [search summary only]. One Werewolf-game study observed characters linked to real public figures — [arXiv 2506.00160](https://arxiv.org/pdf/2506.00160) [search summary only]
- *Security:* players in one cited study jailbroke NPCs and shared the exploits — [arXiv 2611.05427](https://arxiv.org/html/2611.05427v1); see also *Tricking LLM-Based NPCs into Spilling Secrets* — [arXiv 2508.19288](https://arxiv.org/pdf/2508.19288) [search summary only]
- *Player benefit is not automatic:* in a 130-player study, LLM NPCs raised cognitive load (p < .001) and perceived autonomy, lowered usability and trust, and did not significantly improve overall experience — [arXiv 2604.10107](https://arxiv.org/abs/2604.10107) [search summary only]. Design descriptions conflict (randomised between-subjects vs quasi-experimental with two classes).
- *Player benefit is not automatic:* a 10-player within-subjects study found no reliable experiential difference between tightly and loosely constrained GPT-4o NPC prompts — [arXiv 2510.25820](https://arxiv.org/html/2510.25820v1) [search summary only]

**Commercial systems**
- inZOI "Smart Zoi" (KRAFTON): NVIDIA describes an on-device 0.5B-parameter Mistral NeMo Minitron model — [NVIDIA](https://www.nvidia.com/en-gb/geforce/news/nvidia-ace-naraka-bladepoint-inzoi-launch-this-month) [search summary only]; about 1 GB of video memory — [PC Gamer](https://www.pcgamer.com/hardware/graphics-cards/with-nvidia-ace-taking-up-1-gb-of-vram-in-inzoi-team-green-will-need-to-up-its-memory-game-if-ai-npcs-take-off-in-pc-gaming/) [search summary only]
- A fan wiki lists a full Smart Zoi memory system for "significant and traumatic events" as *upcoming* — [inZOI Wiki](https://thegameswiki.com/inzoi/wiki/smart-zoi) [search summary only; weak source]

### Inferences
- **Defensible gap sentence:** "NPC memory is usually judged by believability or dialogue quality. Long-term memory appears in 31% of recent LLM-NPC papers, explicit forgetting is under-served, and NPC-to-NPC communication is rare. We measure what forgetting, source trust and language rules are worth in deaths avoided."
- **Do not claim** to be first with NPCs that forget, misremember, gossip or lie. *Talk of the Town* did this in 2015. What we add: learning from the NPC's own deaths, learned weights, and controlled comparisons with paired tests. I did not verify that those works lack such tests; read both before writing the sentence.
- **Relevant selling points:** short memories (16 slots) and rules built once from one memory speak to the latency and cost barriers. This stays an argument until we *measure* tokens, calls and milliseconds per NPC.
- The word "NPC" sets player expectations. We have no players and no game, so "NPC-like agent in a testbed" is safer outside the introduction.

### Gaps
- No IEEE CoG, FDG or AIIDE 2024–2026 paper devoted to NPC *memory* surfaced in search. That is absence in my searches, not proof of absence. Search IEEE Xplore, ACM DL and the AAAI library by hand.
- Generative Agents' cost and hallucination statements could not be retrieved; quote them only after opening the paper.
- MineNPC-Task participant counts and failure rates were not retrieved.
- No controlled player study of *NPC memory specifically* was found.

## 2. What does human memory research say about the terms we use?

### Takeaway
Each term has solid support, and each has a published complication. Surprise helps memory, but so does strong expectation (a U shape); forgetting follows need, though the curve is usually better fitted by a power function than an exponential; merging supports generalisation but blurs single events; and people do **not** reliably discount bad sources. Say "inspired by" and list the mismatches.

### Cited Findings

**Surprise / prediction error**
- *Supports.* Rouhani, Norman, Niv (2018), *Dissociable effects of surprising rewards on learning and memory*, JEP: LMC 44(9), 1430–1443. Recognition was better for items with larger absolute reward prediction errors; the effects on memory and on learning likely have distinct mechanisms — [doi 10.1037/xlm0000518](https://doi.org/10.1037/xlm0000518) [abstract read]
- *Supports.* Rouhani & Niv (2021), *Signed and unsigned reward prediction errors dynamically enhance learning and memory*, eLife 10. Both kinds enhance memory — [doi 10.7554/eLife.61077](https://doi.org/10.7554/eLife.61077) [abstract read]
- *Supports, one-shot case.* Greve, Cooper, Kaula, Anderson, Henson (2017), *Does prediction error drive one-shot declarative learning?*, J. Memory and Language 94, 149–165. Prediction-error hypotheses supported in all experiments — [doi 10.1016/j.jml.2016.11.001](https://doi.org/10.1016/j.jml.2016.11.001) [abstract read]
- ***Complicates.*** Quent, Greve, Henson (2022), *Shape of U*, Psychological Science 33(12), 2084–2097. Preregistered, four experiments, 137 adults: memory was better for highly expected **and** highly unexpected locations than for neutral ones — [doi 10.1177/09567976221109134](https://doi.org/10.1177/09567976221109134) [abstract read]
- ***Complicates.*** van Kesteren, Ruiter, Fernández, Henson (2012), *How schema and novelty augment memory formation*, Trends in Neurosciences 35(4), 211–219. Schema-congruent information is *usually* better remembered; novel information *sometimes* is — [doi 10.1016/j.tins.2012.02.001](https://doi.org/10.1016/j.tins.2012.02.001) [abstract read]
- ***Contradicts a simple reading.*** Sinclair & Barense (2018), *Surprise and destabilize*, Learning & Memory 25(8), 369–381. Surprise at *reminding* made old memories open to interference and produced more false memories (Studies 1–3: N = 48, 408, 24) — [doi 10.1101/lm.046912.117](https://doi.org/10.1101/lm.046912.117) [abstract read]

**Learning from danger**
- Nairne, Thompson, Pandeirada (2007), *Adaptive memory: survival processing enhances retention*, JEP: LMC 33(2), 263–273. Words rated for survival relevance were remembered best in four experiments — [doi 10.1037/0278-7393.33.2.263](https://doi.org/10.1037/0278-7393.33.2.263) [abstract read]
- Olsson & Phelps (2007), *Social learning of fear*, Nature Neuroscience 10(9), 1095–1102. Fear is acquired by direct experience, observation or *instruction*, which is less risky. Best single citation for "learning a danger from someone else" — [doi 10.1038/nn1968](https://doi.org/10.1038/nn1968) [abstract read]

**Forgetting curves**
- Murre & Dros (2015), *Replication and Analysis of Ebbinghaus' Forgetting Curve*, PLoS ONE 10(7), e0120644. Successful replication with **one subject**; the curve is not completely smooth and probably jumps upward at 24 hours — [doi 10.1371/journal.pone.0120644](https://doi.org/10.1371/journal.pone.0120644) [abstract read]
- Wixted & Ebbesen (1991), *On the form of forgetting*, Psychological Science 2, 409–415. A power function described forgetting better than five alternatives, including exponential — [journal page](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1991.tb00175.x/) [search summary only]. Critics argue that averaging can create the power law; a 1997 follow-up by the same authors disputes this — [Springer](https://link.springer.com/article/10.3758/BF03211316) [search summary only]

**Adaptive forgetting / rational analysis**
- Anderson & Schooler (1991), *Reflections of the Environment in Memory*, Psychological Science 2, 396–408, doi 10.1111/j.1467-9280.1991.tb00174.x. Memory availability tracks the frequency, recency and pattern of past exposure, and memory has its form because it is adapted to these regularities — [journal page](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1991.tb00174.x/) [search summary only]
- Richards & Frankland (2017), *The Persistence and Transience of Memory*, Neuron 94(6), 1071–1084. Forgetting adds flexibility by weakening outdated information and prevents overfitting; the goal of memory is to optimise decisions. **Best fit for our argument** — [doi 10.1016/j.neuron.2017.04.037](https://doi.org/10.1016/j.neuron.2017.04.037) [abstract read]
- Stevens, Marewski, Schooler, Gilby (2016), *Reflections of the social environment in chimpanzee memory*, Royal Society Open Science 3(8), 160293. Over 19 years of data, past contact frequency predicted future contact linearly and recency by a power function — [doi 10.1098/rsos.160293](https://doi.org/10.1098/rsos.160293) [abstract read]

**Gist and merging of repeated events**
- Reyna & Brainerd (1998), *Fuzzy-trace theory and false memory: new frontiers*, J. Experimental Child Psychology 71(2), 194–209. Gist and verbatim traces have contrasting properties — [doi 10.1006/jecp.1998.2472](https://doi.org/10.1006/jecp.1998.2472) [abstract read]
- Brainerd & Reyna (2001), *Fuzzy-trace theory: dual processes in memory, reasoning, and cognitive neuroscience*, Advances in Child Development and Behavior 28, 41–100. Verbatim and gist traces are stored **in parallel**; gist often suffices for reasoning — [doi 10.1016/s0065-2407(02)80062-3](https://doi.org/10.1016/s0065-2407(02)80062-3) [abstract read]
- Woiwod, Fitzgerald, Sheahan, Price, Connolly (2019), *A meta-analysis of differences in children's reports of single and repeated events*, Law and Human Behavior 43(1), 99–116. 31 experiments, 3,099 children: repeated events were recalled less accurately per instance, but with fewer never-experienced details; repeated-event children were more suggestible overall — [doi 10.1037/lhb0000312](https://doi.org/10.1037/lhb0000312) [abstract read]
- McClelland, McNaughton, O'Reilly (1995), *Why there are complementary learning systems…*, Psychological Review 102(3), 419–457. A fast store for episodes and slow learning of structure. Useful analogy for memory vs. rules — [doi 10.1037/0033-295X.102.3.419](https://doi.org/10.1037/0033-295X.102.3.419) [abstract read]

**Source monitoring and trust in testimony**
- Johnson, Hashtroudi, Lindsay (1993), *Source monitoring*, Psychological Bulletin 114(1), 3–28. Source is *attributed* from qualities of the experience and is subject to error — [doi 10.1037/0033-2909.114.1.3](https://doi.org/10.1037/0033-2909.114.1.3) [abstract read]
- Koenig & Harris (2005), *Preschoolers mistrust ignorant and inaccurate speakers*, Child Development 76(6), 1261–1277. N = 119; four-year-olds, not three-year-olds, preferred previously accurate informants — [doi 10.1111/j.1467-8624.2005.00849.x](https://doi.org/10.1111/j.1467-8624.2005.00849.x) [abstract read]
- Harris & Corriveau (2011), *Young children's selective trust in informants*, Phil. Trans. R. Soc. B 366(1567), 1179–1187. Children track each informant's history, but also favour people who belong to the consensus and follow group norms — [doi 10.1098/rstb.2010.0321](https://doi.org/10.1098/rstb.2010.0321) [abstract read]
- Sperber, Clément, Heintz, Mascaro, Mercier, Origgi, Wilson (2010), *Epistemic Vigilance*, Mind & Language 25(4), 359–393, doi 10.1111/j.1468-0017.2010.01394.x. Humans have mechanisms to guard against misinformation from others — [UCL copy](https://discovery-pp.ucl.ac.uk/1331363/1/Wilson_Epistemic%20Vigilance%20revised%20final.pdf) [search summary only]
- Behrens, Hunt, Woolrich, Rushworth (2008), *Associative learning of social value*, Nature 456, 245–249. Social information is learned with the same associative processes as reward, in parallel streams combined at decision. Closest support for learning trust from outcomes — [doi 10.1038/nature07538](https://doi.org/10.1038/nature07538) [abstract read]
- ***Contradicts.*** Doll, Jacobs, Sanfey, Frank (2009), *Instructional control of reinforcement learning*, Brain Research 1299, 74–94. False instructions drove choices **despite experience to the contrary**; the best model has a confirmation bias. This is the opposite of our trust rule — [doi 10.1016/j.brainres.2009.07.007](https://doi.org/10.1016/j.brainres.2009.07.007) [abstract read]
- ***Contradicts.*** Fazio, Brashier, Payne, Marsh (2015), *Knowledge does not protect against illusory truth*, JEP: General 144(5), 993–1002. Repeated claims feel truer even when people know better — [doi 10.1037/xge0000098](https://doi.org/10.1037/xge0000098) [abstract read]. Review: Udry & Barber (2024), Current Opinion in Psychology 56, 101736 — [doi 10.1016/j.copsyc.2023.101736](https://doi.org/10.1016/j.copsyc.2023.101736) [abstract read]
- *Mixed: remembering cheaters.* Kroneisen (2018), Psychonomic Bulletin & Review 25(3), 1129–1137, found better source memory for *relevant* cheaters, but also for trustworthy people — [doi 10.3758/s13423-017-1345-1](https://doi.org/10.3758/s13423-017-1345-1). Kroneisen, Bott, Mayer (2021), QJEP 74(10), 1669–1685, found **no** cheater/cooperator difference — [doi 10.1177/17470218211007822](https://doi.org/10.1177/17470218211007822) [both abstracts read]

### Inferences
Ready-made table for the paper. The mismatch column is our reading, not a published claim.

| Our term | Supported by | Where humans differ from our NPC |
|---|---|---|
| Surprise keeps a memory | Rouhani 2018, 2021; Greve 2017 | Very *expected* events are also kept well (Quent 2022); surprise can corrupt old memories (Sinclair & Barense 2018) |
| Age lowers weight | Murre & Dros 2015; Wixted & Ebbesen 1991 | If our decay is exponential, state it and test a power function |
| Forget the least attended | Anderson & Schooler 1991; Richards & Frankland 2017 | Human forgetting has no fixed slot count |
| Merge repeats into a gist | Brainerd & Reyna 2001; McClelland 1995 | Humans keep gist *and* details in parallel; ours replaces the copies |
| Source tag on each memory | Johnson 1993 | Human source memory is inferred and fallible; ours is perfect |
| Trust from the sender's record | Koenig & Harris 2005; Behrens 2008 | People often keep following false advice (Doll 2009), and repetition raises belief (Fazio 2015) |

- **A stronger framing than "human-like":** our NPC is an *idealised* learner. It avoids two known human errors (confirmation bias for instructions, belief through repetition). That is testable: does a lie repeated by several senders raise belief in our model?
- Our surprise and trust rules are design choices consistent with this literature. With no human data, the paper's current sentence "We make no claim about human cognition" is right and should stay. [repo]

### Gaps
- Anderson & Schooler and Wixted & Ebbesen are not in PubMed; page ranges come from search listings of the journal pages.
- Full papers were not read, so effect sizes are missing.
- Ebbinghaus's original book was not checked; cite the 2015 replication instead.

## 3. Which venues fit, with 2027 deadlines, page limits and AI-writing policies?

### Takeaway
Best target: **IEEE CoG 2027, full paper due 1 March 2027 (8 pages in 2026)**. Earlier feedback: the **ALA workshop at AAMAS, 24 January 2027**. For a claims-over-novelty review: **RLJ** (rolling from 1 January; accepted by 1 May 2027 means presenting at RLC 2027) or **TMLR**. The AAMAS main track is closed. Our 17-page draft must be cut hard, and extensive AI use must be disclosed nearly everywhere.

### Cited Findings
Every row is [search summary only].

| Venue | 2027 status and dates | Length | AI-writing policy found |
|---|---|---|---|
| **IEEE CoG 2027**, Aizuwakamatsu, Japan, 2–5 Aug | Full papers **1 Mar 2027 AoE**, notification 3 May; short, competition and vision papers **15 May**; special-session proposals 5 Jan — [official site](https://cog2027.u-aizu.ac.jp/). Some trackers show 2 Mar, likely a time-zone conversion — [example](https://trybibby.com/conference-deadlines/ieee-cog-2027) | 2027 limit not found. 2026: full 8 pages *including* references and appendices — [2026 call](https://groups.google.com/g/proceduralcontent/c/AP_rC-fmxpA); short 4 pages; double-blind, non-anonymous papers desk rejected — [2026 call](https://cog2026.org/cfp) | No CoG-specific rule found. IEEE in general: disclose AI-generated content in the acknowledgments; disclosure also recommended for grammar editing — [survey quoting the policy](https://arxiv.org/pdf/2408.09678) |
| **FDG 2027**, Melbourne, 21–24 June | Metadata **4 Jan**, full papers **11 Jan 2027**; late-breaking work **8 Mar**, notified 12 Apr — [author page](http://fdg2027.org/authorinformation.html) | Full: up to 16 single-column pages without references, desk reject above 24; late-breaking: up to 6 pages without references — [author page](http://fdg2027.org/authorinformation.html) | No FDG rule found. ACM: AI-generated content must be fully disclosed; tools cannot be authors — [ACM policy as posted by RESPECT](https://respect.acm.org/2026/index.php/policies-on-generative-ai-llms-and-related-tools/) |
| **AIIDE 2027**, Calgary, 8–12 Nov | Place and dates announced — [aiide.org](http://aiide.org/). **Paper deadline not yet announced** as far as I could find. 2026: abstract 19 June, paper 26 June — [2026 call](https://sites.google.com/view/aiide2026/calls/call-for-papers) | 2026: over 9 pages considered for desk rejection — [2026 call copy](https://groups.google.com/g/proceduralcontent/c/ySgy2ubH9jQ) | Not found |
| **EXAG** (workshop at AIIDE) | 2027 call **not yet announced**; 2026 edition ran 9–10 Nov — [exag.org](https://www.exag.org/) | Not found; AAAI format, double-blind | Not found |
| **AAMAS 2027**, Hanoi, 3–7 May | Main track **closed** (papers were due 8 Oct 2026; decisions 21 Dec) — [call](https://warwick.ac.uk/fac/sci/dcs/aamas2027/calls/call-for-main-track/) | 8 pages, appendix inside the paper counts — [Q&A](https://warwick.ac.uk/fac/sci/dcs/aamas2027/guidelines-and-policies/qa/) | No AI authors; polishing text and coding experiments allowed; **if AI shaped hypotheses or methodology, give the prompt and tool version** — [instructions](https://warwick.ac.uk/fac/sci/dcs/aamas2027/guidelines-and-policies/instructions/) |
| **ALA 2027** (workshop at AAMAS), 3–4 May | **24 Jan 2027 AoE**, notified 26 Feb, camera-ready 15 Mar; one author must agree to review — [ALA](https://ala2027.github.io/) | Work-in-progress up to 6 pages; full-paper limit not retrieved | Not found |
| **RLJ / RLC 2027**, Providence (late July/early Aug) or Nyborg with EWRL (22–25 Aug) | No separate RLC call. Papers accepted by RLJ **by 1 May 2027** are presented — [announcement](https://groups.google.com/g/rl-list/c/-c8jjWsJNh0). Rolling; paused in December, reopens **1 Jan 2027** — [rlj.org](https://rlj.org/). Decision target 8 weeks — [RLC on X](https://x.com/RL_Conference?lang=en) | 8 pages recommended, 12 maximum main text; no limit after references — [authors guide](https://rlj.org/authors-guide) | Not found |
| **TMLR** | Rolling. Decision in about 9 weeks; longer above 12 pages of main text — [FAQ](https://jmlr.org/tmlr/faq.html). Submission quotas reported since 1 July (year not shown, presumably 2026) — [secondary](https://digg.com/tech/ph3q2ked) | Any length, justified by content — [author guide](https://jmlr.org/tmlr/author-guide.html) | A section "LLM use policy for authors" exists; **its text was not retrieved** — [policies](https://jmlr.org/tmlr/editorial-policies.html) |
| **CoLLAs 2027** | **Not yet announced.** 2026: abstract 10 Apr, paper 15 Apr, held in September in Bucharest — [2026 call](https://groups.google.com/g/rl-list/c/EeTR8_ZYh_0) | Not found | Not found |
| **ICLR 2027 workshops**, 29–30 Apr | Suggested deadline **1 Feb 2027**, notification by 26 Feb — [dates](https://iclr.cc/Conferences/2027/Dates). Found: *RL Environments and Graders for Long-Horizon Tasks* (memory in scope) — [RLE](https://rle-workshop.github.io/); *Agents in the Wild* (safety; persistent memory listed) — [site](https://agentwild-workshop.github.io/iclr2027/). No 2027 edition of the 2026 *MemAgents* workshop found | Per workshop | ICLR: mandatory AI-use section, outside the page limit — [policy](https://iclr.cc/Conferences/2027/AIPolicyForAuthors) |
| **ICML 2027**, Rio, 31 Jul–6 Aug | Main: abstract 14 Jan, paper 22 Jan. Workshops 5–6 Aug, chosen by 26 Feb, so **paper calls not yet out** — [dates](https://icml.cc/Conferences/2027/Dates) | Main: 8 pages per a third-party page — [guide](https://apjraise.org/blog/icml-2027) | AI Disclosure Statement mandatory for substantive use — [call](https://icml.cc/Conferences/2027/CallForPapers) |
| **NeurIPS 2027** (and workshops) | **Not yet announced**; trackers guess a May deadline — [tracker](https://researchtheta.com/conferences/neurips-2027/) | — | — |
| **IEEE Transactions on Games** | Journal, no deadline. It carries the NPC mapping study and special issues, e.g. *Responsible and Human-Centered AI in Games* — [special issue](https://transactions.games/special-issue/special-issue-on-responsible-and-human-centered-ai-in-games-from-autonomy-to-accountability) | Not checked | IEEE policy as above |

- TMLR's criteria: are the claims supported by accurate, convincing and clear evidence (the most important one), and would some of the audience be interested. Novelty is explicitly not required — [criteria](https://jmlr.org/tmlr/acceptance-criteria.html). Since 2026, clear communication is stated explicitly — [TMLR blog](https://blog.tmlr.org/2026/increasing-emphasis-on-clear-writing-in-acceptance-criteria/) [search summary only]
- RLJ's criteria: contributions clearly described, of interest to the RL community, and sufficiently supported. Reviewers are told not to argue that other claims would have been more interesting. Broad claims need broad evidence — [reviewers guide](https://rlj.org/reviewers-guide), [senior reviewers](https://rlj.org/reviewers-guide/senior-reviewers) [search summary only]
- A news item reports that a TMLR editor found authors unfamiliar with their own AI-written papers — [secondary](https://www.kucoin.com/news/flash/tmlr-editor-finds-authors-unfamiliar-with-their-own-ai-written-papers) [search summary only; weak source]

### Inferences
Fit by audience (judgement, not published fact):

| Rank | Venue | Why | Main obstacle |
|---|---|---|---|
| 1 | IEEE CoG full paper (1 Mar) | NPC story fits; about nine weeks to run a real LLM and a second environment | 8 pages all in; reviewers may ask "where is the game?" |
| 2 | ALA (24 Jan), then CoG or RLJ | Learning agents, trust and liars fit; fast feedback | Check archival status before resubmitting |
| 3 | RLJ, submitted by about late February | Rewards modest, well-supported claims; 8-week decisions meet 1 May | RL reviewers will question a fixed tabular body and one room |
| 4 | TMLR | Novelty not required; negative results acceptable | Every claim is checked; LLM claims need a real LLM |
| 5 | AIIDE 2027 | Home of *Talk of the Town* | Deadline unknown; likely summer |
| 6 | FDG late-breaking (8 Mar) | Short, games audience | Less archival weight; FDG full papers (11 Jan) come too soon |

- **Anonymity:** CoG is double-blind and the draft prints a public repository URL containing a username. [repo] Use an anonymised copy, including for the preregistration files.
- **Disclosure:** the draft already says that an AI assistant wrote code, hand-written "language-model" answers, analyses and the text. [repo] That goes beyond language editing. Keep prompts, model names and versions now; AAMAS and ICLR/ICML-type rules ask for this level of detail.
- **Double submission:** check each venue before having ALA, RLJ and CoG under review together. Rules were not retrieved.

### Gaps
- Not retrieved: CoG 2027 page limits and AI rule, ALA full-paper limit and AI rule, RLJ and TMLR author AI policies, FDG anonymity rule. All need one visit to the official page.
- A full list of ICLR 2027 workshops was not found.

## 4. What do checklists and reviewers of small-environment RL papers ask for?

### Takeaway
Our statistics are above the usual standard; ten runs is a published minimum for bootstrap intervals, not a comfortable number. The real risks are elsewhere: the "LLM" answers were written in advance by an assistant that knew the tiles and hypotheses, there is one room, and there is no comparison with a current memory system. Reviewers will treat the first as disqualifying for any claim about language models.

### Cited Findings

**Seeds and statistics**
- Agarwal et al., NeurIPS 2021: report interval estimates with stratified bootstrap intervals, robust aggregates such as IQM, performance profiles, and all runs. Percentile intervals are good for as few as **N = 10** runs for median and IQM; the slides say bootstrapping makes no sense with N ≤ 5; "folk wisdom" is 20 or 30 runs — [arXiv 2108.13264](https://arxiv.org/pdf/2108.13264), [slides](https://agarwl.github.io/rliable/assets/slides_mlc.pdf) [search summary only]
- Colas, Sigaud and Oudeyer (third name [unverified]), *How Many Random Seeds?*, arXiv 1806.08295: choose the number of seeds by a power analysis — [arXiv](https://arxiv.org/pdf/1806.08295) [search summary only]
- Patterson, Neumann, White, White, *Empirical Design in Reinforcement Learning*, JMLR 25(318), 1–63, 2024: covers hypothesis testing, comparing several agents, baselines, hyperparameters and experimenter bias. A draft recommends paired comparisons for sound conclusions with fewer runs — [JMLR](https://jmlr.org/papers/v25/23-0183.html), [draft](https://sites.ualberta.ca/~amw8/cookbook.pdf) [search summary only]
- A researcher's essay on RL reviews: in small or highly parallel tasks **20 or more seeds** is common; three seeds on one task is not enough; reviewers often simply ask for more — [Clare Lyle's blog](https://clarelyle.com/posts/2025-09-28-prove-not.html) [search summary only; opinion]
- Course notes: use separate seeds for tuning and for reporting, and the same tuning budget for every method — [MIT 6.7920](https://web.mit.edu/6.7920/www/lectures/lec_19.pdf) [search summary only]

**Checklists**
- NeurIPS: error bars, intervals or tests for the main claims, how they were computed and what varies; compute per run and in total, including failed experiments; LLM use declared when it is an important or non-standard part of the method — [checklist](https://neurips.cc/public/guides/PaperChecklist) [search summary only]. Ours is, so it must be declared.
- AAAI-27: a mandatory checklist visible to reviewers; promises to release code later do not count as evidence of reproducibility — [instructions](https://aaai.org/conference/aaai/aaai-27/submission-instructions/) [search summary only]
- AAMAS 2027 criteria: originality, significance, soundness, reproducibility, clarity, relevance, presentation, engagement with the state of the art; reviewers need not read supplements — [call](https://warwick.ac.uk/fac/sci/dcs/aamas2027/calls/call-for-main-track/) [search summary only]
- AIIDE 2026: papers whose length is incommensurate with their contribution are rejected; accepted authors are invited to submit an artifact — [2026 call](https://groups.google.com/g/proceduralcontent/c/ySgy2ubH9jQ) [search summary only]

**What our design can detect** [own calculation; simulated normal differences, exact paired sign-flip test, 10 runs, 4,000 repetitions]

| True effect (mean difference / SD of paired differences) | Power at α = 0.05 | Power at α = 0.05/8 (strictest Holm step, 8 tests) |
|---|---|---|
| 0.5 | 28% | 7% |
| 0.8 | 61% | 20% |
| 1.0 | 80% | 36% |
| 1.5 | 99% | 79% |
| 2.0 | about 100% | 97% |

- The smallest possible two-sided p with 10 paired runs is 2/2¹⁰ = 0.00195. Holm across more than 25 tests could therefore never reject at 0.05. The paper corrects *within each experiment*, not across all 31 hypotheses [repo]; say so openly, because corrected across all 31 (first threshold 0.0016) nothing could pass.

**State of our draft** [repo]
- 17 pages; 31 registered hypotheses, 22 hold.
- Limitations already state that the language-model answers were written in advance with knowledge of tiles and hypotheses and are "not evidence about any model", that Generative Agents is an adaptation and not a reproduction, and that recent learned-memory systems were not run.

### Inferences
Likely reviewer demands, by urgency (our synthesis, not a published list):

| # | Demand | What to do | Blocks acceptance? |
|---|---|---|---|
| 1 | A real language model | Run at least two real models, blind to categories, several samples per tile; report model, version, prompt, temperature, error rate, tokens, cost, latency. Otherwise drop "LLM" from title and abstract and call it a simulated rule reader | **Yes**, for any LLM claim |
| 2 | Second environment | Another MiniGrid layout with several rooms, or a text or Crafter-like world; keep hyperparameters fixed | Very likely, unless every claim is limited to this testbed |
| 3 | Real baselines | Nearest experience (have), equal weights (have), no memory, keep everything, first-in-first-out, random, a faithful Generative Agents scoring with LLM importance, one recent learned-memory system, and a belief-propagation baseline in the spirit of *Talk of the Town* | Likely |
| 4 | More runs | 20–30 bodies; cheap for tabular learning. State that ten runs detect only effects of about one SD | Likely request; easy |
| 5 | Ablations | Remove similarity, age, surprise, trust, merging and rules one at a time; vary slots (4–64), liar share (0–80%), change time; exponential vs power decay | Likely |
| 6 | Independence | Runs share worlds, tiles and descriptions, so intervals describe variation between training runs, not between worlds. Resample worlds too | Likely from careful reviewers |
| 7 | Preregistration detail | Link commit hashes and dates; separate confirmatory from exploratory; keep the 9 failures visible | Strength if clean |
| 8 | Is it an NPC? | Add a small player or observer study, or describe it as NPC-like agents | CoG, AIIDE, FDG |
| 9 | Human-memory claims | Use the mismatch table in section 2; keep "inspired by" | If "human-like" stays |
| 10 | Focus | One main claim (forgetting and trust under pressure) with one figure; move most of E1–E10 to a supplement | Needed for 8 pages |

- **Claims that survive today without a real LLM:** the memory experiment without a language model (forgetting policy under 16 slots, trust under liars). That is the safest core for an ALA or CoG paper.
- **Effect sizes:** give raw differences (deaths, points) with intervals next to every p-value. The draft itself notes that several significant effects are only 1–5 points. [repo]

### Gaps
- Exact seed numbers in Patterson et al. were not retrievable; do not cite the paper for a specific count.
- The RLJ "Supporting Claims" page and the AAAI-27 checklist text were not retrieved. Read both before submitting.
- No published venue rule was found that requires a second environment. That demand is inferred from RLJ's "broad claims need broad evidence".
