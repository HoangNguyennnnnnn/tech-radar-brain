---
type: paper
created: 2026-11-30
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2605.12978
arxiv: '2605.12978'
authors:
- Dylan Zhang
- Yanshan Lin
- Zhengkun Wu
- Yihang Sun
- Bingxuan Li
- Dianqi Li
- Hao Peng
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-06'
ingested_hash: 7731f7c9e64bef5e1bcc5cfb11a83563ec39baf3
---

# Useful Memories Become Faulty When Continuously Updated by LLMs

> Nguồn: https://arxiv.org/abs/2605.12978 · arXiv:2605.12978
> Dylan Zhang, Yanshan Lin, Zhengkun Wu, Yihang Sun, Bingxuan Li, Dianqi Li, Hao Peng · 2026-05-13

## Abstract

Learning from past experience benefits from two complementary forms of memory: episodic traces -- raw trajectories of what happened -- and consolidated abstractions distilled across many episodes into reusable, schema-like lessons. Recent agentic-memory systems pursue the consolidated form: an LLM rewrites past trajectories into a textual memory bank that it continuously updates with new interactions, promising self-improving agents without parameter updates. Yet we find that such consolidated memories produced by today's LLMs are often faulty even when derived from useful experiences. As consolidation proceeds, memory utility first rises, then degrades, and can fall below the no-memory baseline. More surprisingly, even when consolidating from ground-truth solutions, GPT-5.4 fails on 54% of a set of ARC-AGI problems it had previously solved without memory. We trace the regression to the consolidation step rather than the underlying experience: the same trajectories yield qualitatively different memories under different update schedules, and an episodic-only control that simply retains those trajectories remains competitive with the consolidators we test. In a controlled ARC-AGI Stream environment that exposes Retain, Delete, and Consolidate actions, agents preserve raw episodes by default and double the accuracy of their forced-consolidation counterparts; disabling consolidation entirely (episodic management only) matches this auto regime. Practically, robust agent memory should treat raw episodes as first-class evidence and gate consolidation explicitly rather than firing it after every interaction. Looking forward, reliable agentic memory will require LLMs that can consolidate without overwriting the evidence they depend on.

## Toàn văn (arXiv HTML)

\tl_set:Ne \tcboxmath tcboxmath \tl_set:Ne \tcbhighmath tcbhighmath 

Useful Memories Become Faulty When Continuously Updated by LLMs 
Dylan Zhang Affiliation: University of Illinois Urbana-Champaign Yanshan Lin Affiliation: IIIS, Tsinghua University, Work done at UIUC Zhengkun Wu Affiliation: IIIS, Tsinghua University, Work done at UIUC Yihang Sun Affiliation: University of Illinois Urbana-Champaign Bingxuan Li Affiliation: University of Illinois Urbana-Champaign Dianqi Li Affiliation: University of Illinois Urbana-Champaign Hao Peng Corresponding author: Dylan Zhang; shizhuo2@illinois.edu . Project Github Here. Affiliation: University of Illinois Urbana-Champaign 
## 1 Introduction 
Memory consolidation is the cognitive process by which individual experiences are stabilized, reorganized, and integrated into long-term memory over time. Rather than preserving every episode as a raw record, consolidation helps extract recurring patterns, discard incidental details, and connect new information with existing knowledge. A central hallmark of intelligence is the ability to turn repeated experience into reusable knowledge. Humans do not treat every new situation as entirely unfamiliar; instead, they gradually summarize common structure from past episodes and organize it into abstractions through memory consolidation ( McClelland et al., 1995 ; Squire et al., 2015 ; Dudai et al., 2015 ; Moscovitch et al., 2016 ; Sun et al., 2023 ; Bartlett, 1932 ) . These consolidated abstractions allow humans to transfer lessons learned in one context to novel but related situations, enabling efficient reasoning, faster adaptation, and more robust generalization beyond the exact events they have previously encountered. 

Recent agentic-memory systems pursue a similar idea for LLM agents. After solving a problem, an agent can distill its trajectory into a textual abstraction of the skill it has learned, store this abstraction in persistent memory, and refine it as more related problems are encountered ( Shinn et al., 2023 ; Zhao et al., 2024 ; Zhang et al., 2025 ; Sumers et al., 2024 ; Park et al., 2023 ; Majumder et al., 2023 ; Wang et al., 2023 ; Wang et al., 2024 ; Li et al., 2026 ; Ouyang et al., 2026 ) . This paradigm is especially appealing because it suggests a practical path toward self-evolving agents: Experience can be accumulated, compressed, and reused as compact textual knowledge, without requiring any parameter updates. 

(a) ScienceWorld with CLIN 
(b) Webshop with AWM. 

Figure 1 : Memory utility degrades as consolidation continues. ( 1(a) ) ScienceWorld utility rises early then declines across memory sizes. ( 1(b) ) On WebShop, AWM-distilled memory degrades with scale while raw trajectories remain robust. The y-axis is success rate (number solved out of 50 held-out episodes); the parenthesized value next to each marker is the average score, a separate WebShop metric. In this work, we systematically examine what happens when agents repeatedly compress past trajectories into memory and reuse that memory over long horizons. To make the experiences themselves informative by construction, we study settings in which the input trajectories are demonstrably useful: either drawn from problems the agent has already solved without memory, or supplied with ground-truth solutions. Even under these favorable conditions, we find that current LLMs are not reliable memory consolidators . Each consolidation step is a lossy rewrite of the memory store: useful details are dropped, spurious rules are introduced, and once-helpful abstractions drift away from the underlying task structure. Across ALFWorld, ScienceWorld, WebShop ( Yao et al., 2022 ) , AppWorld ( Trivedi et al., 2024 ) , and a controlled testbed we introduce to make consolidation failures more visible, agents that incrementally abstract their accumulating trajectories into a textual memory bank can briefly improve or plateau before degrading—in some cases falling below the same agents without memory at all (Fig. 1(a) ). The clearest case isolates the consolidation step from any input-side excuse: GPT-5.4 first solves a set of ARC-AGI problems at $100\%$ accuracy with no memory; after consolidating from ground-truth solutions to those very problems, it then fails on $46\%$ of them (Fig. 2 ). The failure can therefore be attributed to faulty memory rather than to noisy trajectories. 

Consolidation is fragile in a second sense: the same set of trajectories can yield qualitatively different memories depending on the order and grouping of updates. Consolidating the whole trajectory pool in one pass ( Static-All ) versus streaming it batch-by-batch ( Stream ) produces different end states (Fig. 3 ); updates on one task overwrite memory of another (Figs. 8(b) and 8(c) ); and a stream of repeated near-duplicates causes the memory to overfit to seen instances and generalize poorly within the same task (Fig. 11 ). Meanwhile, an episodic-only control that consumes the same trajectories without abstracting them—appending raw rollouts to context as in-context demonstrations—is already competitive with the lesson-style consolidators we test (Table 4 ). Because the trajectory pool is held fixed across these comparisons, the variance across schedules and the episodic-only control together point to the consolidation step itself, not the underlying experience, as the source of the failure. 

We further identify three mechanisms behind faulty memory (§ 6 ). First, agents misgroup experiences before abstracting them, pooling episodes that do not share underlying structure. Second, even when grouping is correct, abstraction can strip the applicability conditions of a lesson, so that overgeneralized entries interfere with neighboring tasks. Third, when the input stream is narrow, abstraction overfits to seen instances. Together, these failure modes weaken the boundary between what should be generalized, what should remain task-specific, and what should be preserved as raw episodic evidence ( Sun et al., 2023 ; Bartlett, 1932 ; Brainerd and Reyna, 2002 ) . 

Figure 2 : Iterated stream consolidation collapses on solvable tasks. GPT-5.4 accuracy on a 19-problem ARC-AGI slice it solves at $100\%$ 
without memory (dashed ceiling). Since ground-truth solutions are
available at every consolidation step, all input trajectories are useful
by construction. We compare Static , which consolidates the full
pool in one update, with Stream , which updates memory after each
problem. Static remains at the ceiling after $R=10$ and $R=50$ refresh
rounds, whereas Stream falls to $52.6\%$ by Round 10 on the same
previously solved problems. These findings suggest a limitation in current LLM agents: while they can often benefit from individual past episodes, they do not reliably turn those episodes into stable and reusable abstractions over long horizons. Many recent agentic-memory systems—CLIN ( Majumder et al., 2023 ) , Agent Workflow Memory ( Wang et al., 2024 ) , Dynamic Cheatsheet ( Suzgun et al., 2026 ) , and ACE ( Zhang et al., 2025 ) —adopt update-after-every-interaction designs that treat each consolidation step as at worst neutral; our results contradict this assumption. For today’s models, retaining episodes is the more robust default: when ARC-AGI Stream agents are given retain, delete, and consolidate actions, they preserve episodes by default and outperform their forced-consolidation counterparts. Yet episodic accumulation cannot be the long-term answer: as deployment continues, raw histories grow unboundedly and resist compositional reuse—compression and transfer ultimately require abstraction. We see faulty memory as a central open problem in agentic memory, and our results motivate architectures that keep the episodic and abstraction-forming roles distinct rather than collapsing both into a single rewrite loop. 

## 2 Background and Related Work 

| Setting | Figure(s) |
|---|---|
| ALFWorld | |
| GT expert trajectories ( $128$ per type, $6$ types). | Figs. 3 , 4 |
| ScienceWorld w. GPT5.4-mini | |
| Offline task stream, batch size $4$ . | Fig. 1(a) |
| Self-solve task-switch sequence. | Fig. 10 |
| WebShop w. GPT-5.4mini | |
| AWM , $50$ -episode held-out eval. | Fig. 1(b) |
| AppWorld | |
| AWM with trajectories from AgentGym. | |
| ARC-AGI | |
| Subsets For Individual Experiments. | Figs. 11 , 8(b) , 8(a) , 2 |
| Stream: offline GT-solution; eval on $50$ held-out tasks (same family, unseen). | Figs. 9 , 7 ; Tab. 7 |
| Stream: self-solve, $400$ steps. | Fig. 5 | 
Table 1 : Settings used across the paper. The right column points to the figure(s) and table(s) each setting produced. #### Memory in LLM agents. 
LLM agents augment fixed-weight models with editable textual memory that they themselves maintain. Across architectures, this memory takes many forms: hierarchical context stores ( Packer et al., 2023 ; Letta, 2024 ) , reflective notes ( Shinn et al., 2023 ) , episodic streams ( Park et al., 2023 ) , distilled lessons ( Zhao et al., 2024 ) , skill libraries ( Wang et al., 2023 ) , causal abstractions ( Majumder et al., 2023 ) , dynamic memory stores ( Chhikara et al., 2025 ; Xu et al., 2025 ; LangChain AI, 2024 ) , evolving playbooks ( Zhang et al., 2025 ) , dynamic cheatsheets ( Suzgun et al., 2026 ) , and reasoning memory banks ( Ouyang et al., 2026 ) .
A popular paradigm is that LLMs abstract useful procedural information from experience into text. This work mainly concerns that category. 

#### Schema formation and metacognitive control. 
Cognitive theories of memory describe two complementary processes: a fast episodic system that stores individual experiences, and a slow process that extracts compact schemas —abstractions over many episodes that integrate with prior knowledge to support future generalization ( McClelland et al., 1995 ; Squire et al., 2015 ; Dudai et al., 2015 ; Moscovitch et al., 2016 ) . Schema formation is beneficial when new evidence fits existing structure ( Tse et al., 2007 ) , but harmful when it is non-selective or poorly controlled: nonselective consolidation causes interference and loss of specificity ( McClelland et al., 1995 ; Sun et al., 2023 ) . Whether consolidation helps therefore depends on metacognitive control —deciding which experiences belong together, how abstractly to rewrite them, and when to preserve distinctions rather than collapse them.
Human metacognition is itself imperfect ( Flavell, 1979 ; Nelson and Narens, 1990 ; Koriat, 1997 ) , and whether LLMs reliably monitor their self-generated abstractions is an open question—in adjacent settings, chain-of-thought explanations have been shown to diverge from the underlying computation ( Turpin et al., 2023 ) . Agent-memory systems implement an explicit analogue, abstracting “lessons” that are reused on later tasks while putting the same model in charge of both generating the memory and monitoring its own abstraction; the failure modes we observe (§ 6 ) are consistent with this control loop being unreliable in practice. 

#### Relation to catastrophic forgetting. 
The degradation we study is related to but distinct from catastrophic forgetting ( McCloskey and Cohen, 1989 ; French, 1999 ) —the loss of earlier-task performance when a model is trained sequentially on new tasks. Our failure is not induced by a change of task distribution: it occurs with the task set held fixed (repeated consolidation renders ${\sim}46\%$ of previously solved problems unsolvable) and it manifests as distortion —merged task families, over-generalized rules, confident-but-incorrect procedures—rather than the fading of old knowledge. Consolidating the same trajectories in one pass also beats streaming them, so the damage comes from repeated rewriting rather than from the evidence. It therefore calls for different remedies (gated, delayed abstraction with preserved episodes) than the rehearsal or drift-regularization used against catastrophic forgetting; we expand the comparison in Section L.4 . 

## 3 Experiment Set-up 
Figure 3 : Streaming consolidation collapses. Stream loses
$17$ – $38$ pts vs. whole-batch Pool . We study how models abstract memory from experience across clean and widely-used agent benchmarks—ALFWorld, ScienceWorld, WebShop, AppWorld ( Trivedi et al., 2024 ) , and Mind2Web ( Deng et al., 2023 ) —and a synthetic stream we built, ARC-AGI Stream , to introspect the memory-management process under known task families and ground-truth solutions. 

We adopt representative agentic-memory methods that distill lessons from past trajectories—CLIN ( Majumder et al., 2023 ) , Agent Workflow Memory ( Wang et al., 2024 ) , Dynamic Cheatsheet ( Suzgun et al., 2026 ) , and ACE ( Zhang et al., 2025 ) . 

#### Memory construction conditions. 
Three regimes differ only in how trajectories are presented to the memory manager: Static-All abstracts memory from the entire pool in one-shot; Static-Group does so for each task type (for ALFWorld and ScienceWorld) and concatenate: this simulates offline memory construction and is used for control; Stream updates in batches, simulating an agent that evolves continually. For Stream we change batch size and within-batch task composition (homogeneous vs. heterogeneous) and consider both unbounded and size-capped memory banks. At evaluation we provide all memory entries in context and average two repeats per question unless noted otherwise. 

#### ARC-AGI Stream. 
We introduce ARC-AGI Stream , a controlled testbed for introspecting the abstraction process itself rather than only its downstream accuracy. Building on ARCGEN ( Moffitt, 2025 ) , the testbed combines three properties that, jointly, are absent from existing agent benchmarks: (i) a fully specified latent task taxonomy—following ConceptARC ( Moskvichev et al., 2023 ) , each concept is a distinct problem type, so memory-management actions (Fig. 7(a) ) and results (Fig. 6 ) can be traced family-by-family. (ii) programmatic ground-truth and (iii) an exposed, structured vocabulary of memory operations whose use we can audit per step. These controls make abstraction errors attributable: if a model receives correct episodes from known families but later merges families, the failure lies in memory abstraction rather than others. Together they enable the family-coverage, misclassification, and buffer-composition analyses in § 6 that would not be measurable on ALFWorld/ScienceWorld/WebShop. Following the Complementary Learning Systems framing ( McClelland et al., 1995 ; Sun et al., 2023 ; Tse et al., 2007 ) , we maintain two stores: an Episodic buffer of problem –solution pairs and an Abstract store of consolidated lessons; the control conditions below are designed to test this gating prediction directly. At each step the model may Retain a raw episode, Delete an entry, or Consolidate buffered episodes into the Abstract store;
the solver can be conditioned on either store or both stores. We compare three control loops: Force requires consolidation each round and no Episodic entries persist between rounds; Auto lets the model choose whether to retain raw or abstract; Episodic Management Only allows only retention and deletion, disabling abstraction entirely. Two trajectory regimes complete the design: GT , where ground-truth solutions are streamed to simulate training on demonstrations, and Running , where the agent learns from its own attempts as it solves new problems. Prompt templates are documented in Appendix B ; the family and skill taxonomy used by the generator is in Appendix A . 

## 4 Useful Memories Become Faulty When Continuously Updated by LLMs 
### 4.1 Stream Updates Reveal The Cumulative Effect Of Imperfect Abstraction 
#### Abstracted memory utility is non-monotonic in updates. 
Starting from an empty memory store,
abstracted-memory utility rises early and then falls below the no-memory baseline as updates accumulate.
Figure 1(a) shows this curve on ScienceWorld with batches of 4 trajectories: the score peaks near step 20 and declines through step 100 for every memory size and sometimes below no-memory baseline. The same shape recurs on WebShop, where AWM goes from $0.64$ at $8$ examples to $0.20$ at $128$ while no-memory sits at $0.20$ (Fig. 1(b) )—scaling the memory eventually erases its own benefit. 

#### A strong memory is not a fixed point. 
A high-quality starting memory does not stabilize under continued consolidation either. We first consolidate ALFWorld trajectories with GPT-5.4—the strongest model we test—following the Static-Group setting from § 3 , then continue updating that store in batches with GPT-5-nano on the same trajectory pool.
Evaluated under three solvers (Qwen3.5-{27B, 9B, 4B}) to avoid idiosyncraticy, utility declines across all three solvers and can drop drastically between consecutive evaluation steps (Fig. 4 ). 

#### The agent regresses on tasks it has already solved. 
The cleanest, most striking instance is in-distribution regression on a 19-problem slice of the ARC-AGI Stream that GPT-5.4 solves at $100\%$ accuracy without memory. Streaming those same problems through the consolidation loop, with ground-truth solutions available at every step, brings GPT-5.4 down to $54\%$ on the very problems it had previously solved (Fig. 2 ). Repeating the experiment ten times reproduces the drop, and on the broader set of $33$ tasks the model solves without memory, consolidated memory leaves a third of them unsolved by epoch 1 and $40\%$ by epoch 10 (Table 2 ). 

| GPT-5.4, ARC-AGI Stream (10 runs) | pass@1 (mean $\pm$ std) | pass@10 |
|---|---|---|
| No memory (baseline) | $58.5\pm 5.4$ | $100$ % (33/33) |
| Consolidated memory, epoch 1 | $55.1\pm 4.9$ | $66.7$ % (22/33) |
| Consolidated memory, epoch 10 | $38.5\pm 5.3$ | $60.6$ % (20/33) | 
Table 2: The regression is not sampling noise, and it shows up as lost coverage. Over ten end-to-end runs on the $33$ tasks solvable without memory, consolidated memory leaves a third of them unsolved by epoch 1 and $40\%$ by epoch 10 (pass@10), while mean accuracy falls from $58.5$ to $38.5$ . The headline $100\%\!\to\!54\%$ in-distribution regression thus survives repetition and an expanded task set. 
#### The consolidation procedure itself shapes the rate of decline. 
Figure 4 : Heterogeneous batches accelerate erosion. The decline is not driven by content alone; how trajectories are presented to the consolidator changes the resulting memory in content-independent ways.
1. Grouping by task family helps. Holding update strategy fixed, consolidating each task family separately ( Static-Group ) outperforms consolidating across families jointly ( Static-All - marked as Ungrp.); pooling heterogeneous tasks into a single abstraction step invites confusion between unrelated procedures (Fig. 3 ).
2. One-shot consolidation beats streaming. Holding the trajectory pool fixed, Stream ed incremental updates underperform a single whole-pool pass (Fig. 3 ).
This suggests that early abstractions can anchor later rewrites and mistakes are reused as context for future consolidation, so small errors in segmentation or abstraction compound into progressively distorted memories. However, in continual learning loops, memory gets repeatedly updated as agents collect more experiences, instead of seeing the entire pool of past interactions, precisely falling to the lossy update regime. 

3. Heterogeneous batches accelerate the decline within streaming. Even when updates must be streamed, batches that mix tasks produce worse memory than batches drawn from one task at a time (Fig. 4 ): the model merges incompatible lessons inside a single update. 

Figure 5 : Cumulative success on ARC-AGI Stream across $400$ training steps.
Auto with a raw-episode buffer matches or beats both Force (forced abstraction
of every step) and the No memory baseline on both backbones. 
#### Implications for memory design. 
Each abstraction pass is a lossy rewrite that compounds over updates. The pattern makes two predictions for how memory should be organized, which § 5 tests directly. (i) The raw trajectory logs that the consolidator distills from should remain a competitive baseline, since they retain what each rewrite discards. (ii) Allowing an agent to keep raw episodes alongside (or instead of) abstracting them should outperform a regime that forces every trajectory through consolidation. 

### 4.2 An episodic-only store should be a diagnostic baseline 

| Backbone | No memory | Peak | Step 400 | Peak $\to$ 400 |
|---|---|---|---|---|
| GPT-5.5 | $78.0$ | $80.0$ | $68.0$ | $-12.0\,\downarrow$ |
| Claude Sonnet 5 | $40.0$ | $58.0$ | $48.0$ | $-10.0\,\downarrow$ |
| GLM 5.2 | $22.0$ | $44.0$ | $22.0$ | $-22.0\,\downarrow$ |
| DeepSeek V4 Pro | $28.0$ | $40.0$ | $18.0$ | $-22.0\,\downarrow$ | 
Table 3: The improve-then-degrade pattern holds for frontier agents that manage their own memory. Accuracy (%) on ARC-AGI Stream when a general-purpose coding agent (OpenCode), at each backbone’s maximum reasoning budget, is given full control to inspect, revise, and delete memory. Every backbone rises above no-memory and peaks , then falls to or below its no-memory level by step 400: GLM 5.2 returns to no-memory and DeepSeek V4 Pro drops beneath it. Greater capability moves the peak but does not remove the decline. In WebShop, ALFWorld and AppWorld, an episodic-only memory—append-only trajectory rollouts in context, with no cross-trajectory abstraction —is competitive with lesson-style consolidator we test (Table 4 ; WebShop in Table 6 in Appendix). The trajectory baseline stores the same experience that ACE, AWM, and Dynamic Cheatsheet are asked to compress, and all memory entries are placed in context at evaluation. 

In most cases, abstracted memory cannot significantly outperform direct in-context learning from trajectory logs (or subsets of them). It means the evidence available before abstraction already contains task-relevant signal that the solver can exploit directly: observations, actions, intermediate failures, and environmental feedback remain tied to the concrete situation in which they occurred. Schema-like behavior can emerge
from in-context learning on preserved instances comparative to a separately stored abstraction ( Hintzman, 1986 ; Brooks, 1978 ; Medin and Schaffer, 1978 ; Logan, 1988 ) . Therefore, we suggest that a memory method whose value depends on distillation should be tested against the unabstracted rollouts it distills. 

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | $\mathbf{ACE_{GT}}$ | ACE | AWM | DC |
| AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) |
| Qwen3.5-27B | $66$ | $73$ | $66$ | $65$ | $68$ | $69$ | $69$ | $\mathbf{76}$ | $65$ $(\text{--})$ | $68$ $(\text{--})$ | $68$ $(\text{--})$ |
| GPT-5-Mini | $14$ | $\mathbf{23}$ | $15$ | $20$ | $16$ | $15$ | $19$ | $10$ $(\text{--})$ | $13$ $(\text{--})$ | $19$ $(\text{--})$ | $8$ $(\text{--})$ |
| GPT-5.4-Mini | $52$ | $59$ | $58$ | $58$ | $54$ | $\mathbf{64}$ | $57$ | $57$ $(\text{--})$ | $52$ $(\text{--})$ | $52$ $(\text{--})$ | $52$ $(\text{--})$ |
| Claude-Haiku-4.5 | $68$ | $66$ | $69$ | $69$ | $70$ | $70$ | $59$ | $60$ $(\text{--})$ | $\mathbf{74}$ | $68$ $(\text{--})$ | $64$ $(\text{--})$ |
| ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) |
| GPT-5.4-Mini | $54$ | $90$ | $\mathbf{92}$ | $81$ | $77$ | $85$ | $81$ | $85$ $(\text{--})$ | $79$ $(\text{--})$ | $65$ $(\text{--})$ | $58$ $(\text{--})$ |
| GPT-5-Mini | $52$ | $\mathbf{81}$ | $\mathbf{81}$ | $77$ | $67$ | $75$ | $65$ | $56$ $(\text{--})$ | $60$ $(\text{--})$ | $48$ $(\text{--})$ | $50$ $(\text{--})$ |
| Claude-Haiku-4.5 | $79$ | $\mathbf{92}$ | $85$ | $77$ | $73$ | $79$ | $90$ | $83$ $(\text{--})$ | $73$ $(\text{--})$ | $81$ $(\text{--})$ | $81$ $(\text{--})$ | 

Table 4 : We report consolidated memory’s effect against the raw trajectories they abstract from.
A red $(\text{--})$ marks any non-trajectory-log approach that is beaten by at least one trajectory-log baseline in the same row.
Best per row in bold . WebShop results are reported separately in Table 6 . 
### 4.3 The degradation generalizes across frameworks, backbones, and agents 
The phenomenon is not specific to the four consolidation methods or the backbones used above. We evaluate seven published memory frameworks—LangMem ( LangChain AI, 2024 ) , Mem0 ( Chhikara et al., 2025 ) , ProPlay, ACE ( Zhang et al., 2025 ) , AWM ( Wang et al., 2024 ) , Letta ( Letta, 2024 ) , and Dynamic Cheatsheet ( Suzgun et al., 2026 ) —with two backbones (GPT-5.4-mini and Claude Sonnet 5) across AppWorld, WebShop, and ScienceWorld, and every framework degrades from its peak in at least one setting (full table in Section L.6 ). The effect also survives handing memory management to a frontier agent: using the OpenCode harness at each model’s maximum reasoning budget, with full latitude to inspect, revise, and delete entries, all four backbones improve over no-memory, peak, and then decline—GLM 5.2 back to its no-memory level and DeepSeek V4 Pro below it (Table 3 ). The collapse is likewise not an artifact of context length (padding the prompt to ${\sim}790$ K tokens changes accuracy by fewer than $4$ points; Section L.5 ), nor is it repaired by prompt optimization (GEPA recovers only part of the loss, and does so by instructing the solver to distrust the memory; Section L.7 ). 

## 5 Mitigating Faulty Abstraction 
The findings in § 4 imply experiences contain information the LLMs can consume for better task performance, but the challenge is that those information fades with repeated LLM updates instead of being refined. 

Therefore, the memory architecture should be allowed to preserve episodes instead of forcing every new experience through consolidation. In this section, we present a controlled study to test whether granting models autonomy of retention versus abstraction, and allowing parallel stores of abstract and episodic memory would be a mitigation to the effect. 

ARC-AGI Stream lets us instantiate the two-process design explicitly. The agent maintains both an Episodic buffer and an Abstract store, and at each step may Retain , Delete , or Consolidate ( Auto ; cf. § 3 ). We compare this to Force , where consolidation is required at every round and no episodic entry persists between rounds. Three observations follow. 

First, the episodic store carries most of the gain.
Removing episodic evidence and using only abstract lessons collapses accuracy back to the no-memory baseline (Fig. 9(a) ), indicating that the useful information was retained in raw episodes rather than distilled entries. 

Second, Episodic Management Only —retention and deletion of raw episodes with abstraction disabled—matches or exceeds the full Auto mode (Fig. 9(a) ). In this regime, the agent’s gains do not require an abstract store at all. 

Figure 6 : Buffer composition over time on the ARC-AGI Stream Third, forced abstraction underperforms retained-episode policies. Across $400$ training steps, Auto—which keeps episodes by default and uses abstraction sparingly—generally outperforms Force on both backbones we test (Fig. 5 ). Whatever Force gains from compression, it can lose more by overwriting evidence. 

The agent’s own management decisions point in the same direction. Given the option, it saturates the episodic buffer quickly at both budget levels while keeping the abstract store sparse (Fig. 7(b) ). The Auto-mode result therefore reflects an episodic-first policy that the agent chooses when the architecture permits it. 

#### Principle. 
Episodic and schema-forming roles should not be collapsed into a single rewrite loop. Complementary Learning Systems make this prescription explicitly: a fast episodic store and a slow schema-forming store are kept architecturally distinct so that fast learning does not overwrite the slow one, and consolidation is gated by schema fit rather than triggered on every event ( McClelland et al., 1995 ; Kumaran et al., 2016 ; Tse et al., 2007 ; Sun et al., 2023 ) . The Force regime collapses this separation into a mandatory rewrite loop, recreating the interference conditions the dual-system design was meant to prevent ( McCloskey and Cohen, 1989 ; French, 1999 ) . An episodic store should therefore retain the evidence; abstraction, when it happens, should be opt-in and gated by the agent rather than forced on every trajectory. 

In our experiments, both policies that gate abstraction (Auto) and policies that disable it entirely (Episodic Management Only) match or exceed forced abstraction (Force), pointing to mandatory rewriting at every step —rather than abstraction itself—as the decisive failure mode in this regime ( Nelson and Narens, 1990 ; Koriat, 1997 ) . 

## 6 Failure Modes 
We introspect three abstraction failures both quantitatively and qualitatively: misgrouping before abstraction, interference from overgeneralized lessons, and overfit to narrow streams of examples. We present full case study results in Appendix D . 

### 6.1 Correct Segmentation Takes Time, Forced Abstraction Breaks It 
Correct segmentation—identifying which experiences belong together before abstraction—is a precondition: an agent cannot abstract a lesson from a set of episodes it has failed to group correctly ( Zacks et al., 2007 ) . 

The capacity for correct segmentation is in fact present . Given autonomy over its memory, the model eventually converges to a clean episodic store covering each of the 6 problem types(Fig. 6 ).
Yet the process takes time: only after 71 steps (568 examples) does the model admit all six problem types into the buffer.
In the Force regime, where the model must consolidate at every step (8 fresh examples), it makes mistakes frequently. Figure 7(a) reports the misclassification count — the number of memory-management actions that combine episodes from two or more distinct problem classes — and shows that, under forced consolidation, the model routinely merges across class boundaries. The bottleneck is not recognizing class structure but preserving it through
cross-episode abstraction: the forced act of abstraction overrides the segmentation the model is otherwise capable of. 

(a) Memory diagnostics at bsz=8. 
(b) Episodic store saturates for both 50 and 100. 
(c) Bigger buffer halves Compress, grows Keep. 

Figure 7 : Auto-mode diagnostics on ARC-AGI GT Stream. ( 7(a) ) Compression budget vs. misclassifications. ( 7(b) ) Episodic store saturation under different caps. ( 7(c) ) Distribution of meta-level memory actions as the buffer grows. 
### 6.2 Interference 
(a) Forgetting under repeated abstraction. Auto falls below zero-shot. 
(b) Switch-induced forgetting in ARC-AGI. 
(c) More distillations on one task increasingly interfere with another type. 

Figure 8 : Three views of consolidation-induced forgetting. ( 8(a) ) Repeated consolidation on the same pool erodes utility round by round. ( 8(b) ) A single task switch is sufficient to overwrite a non-trivial fraction of what was previously learned. ( 8(c) ) More distillations on one task increasingly interfere with another type. Each abstraction pass smooths and abstracts existing entries—a process analogous to the semanticization of episodic memories under repeated retelling ( Bartlett, 1932 ) ; when the underlying chunks are imprecisely bounded, this abstraction strips the preconditions under which a lesson applies, leaving what reads as broadly relevant when it is not. On a related but different problem (Pick&Place versus Pick-Clean-Place in ALFWorld), the agent sees these overgeneralized lessons and is misled rather than aided (Fig. 8(c) ). 

(a) In Auto , using the episodes it retained alone shows strong performance, and it synergizes with the abstract store. Meanwhile, managing episodic memory alone beats or matches the performance. 
(b) Training-time success across memory configurations. Two in-context references — raw code ( In Context (Code) , $86\%$ ) and natural language ( In Context (NL) , $66\%$ ) are in-context learning results on all problems of the same family. 

Figure 9 : Forced abstraction underperforms retained episodes. ( 9(a) ) Across
memory-source ablations, episodic management matches or beats every consolidating mode. ( 9(b) ) On the GT-400 stream, agents solve more problems with retained raw episodes than with forced abstractions. Figure 10 : Per-task vs. accumulated consolidation on ScienceWorld. Every additional task folded into a single store erodes the parts that supported the earlier ones. The same
interference dynamic shows up at the entire learning run level under task switching. On the 15-task ScienceWorld switch sequence, we compare two abstraction set-ups at each task $t$ : Fresh , which distills memories only on task $t$ , against Cumulative , which consolidates jointly over tasks $1\!\dots\!t$ . Cumulative ends $+203$ points behind Fresh (Fig. 10 ). We use LLM judge to label each memory entry and find Cumulative accumulates over-generalized memories at $\sim\!5\times$ Fresh’s rate and garbage memories at $\sim\!20\times$ , with both gaps widening monotonically across the 15 tasks (App. K.2 , Fig. 18 ). 

### 6.3 Overfit 
A complementary failure mode emerges when the input distribution narrows rather than widens. In our ARC-AGI experiments, we repeatedly feed the model tasks drawn from a single strategy family across consolidation cycles. As the iteration count grows, the memory overfits to the specific instances it has seen: performance remains stable on exact repetitions of those problems but collapses on simple variations within the same strategy family (Fig. 11 ; see Appendix D for case studies). 

The abstraction loop, given a narrow stream, abstracts toward the surface regularities of the observed instances rather than the underlying problem-solving strategy. 

### 6.4 What in the update does the damage? 
Streamed consolidation could degrade for three separable reasons: initial compression error (information lost the first time a batch is abstracted), cross-update conditioning (earlier, imperfect abstractions in context biasing how the next batch is consolidated), and destructive rewriting (editing entries in place erodes them cumulatively). We separate them by streaming the same batches in the same order while restricting only what the update step may see or do (Table 5 ). Forbidding in-place rewriting alone recovers most of the gap to raw episodes; additionally hiding the prior store, so earlier abstractions cannot condition later ones, recovers more still—yet none fully closes the gap, because information is already lost at the very first abstraction. All three mechanisms contribute and are separable: in-place rewriting is the most damaging single component, while pruning (delete without rewrite) actually helps. The full batch-size $\times$ update-mode grid is in Section L.2 . 

#### Case Study 
We ground the failures above in concrete memory artifacts across four environments: ARC-AGI strategy-memory pathologies ( Appendix D ), ALFWorld memorycollapse ( Appendix G ), WebShop AWM collapse-by-accretion ( Section H.1.2 ), and ScienceWorld abnormal-memory categories ( Section J.1 ). A memory surgery ablation isolates their content-level bite: removing a single workflow (W8) from a WebShop consolidated memory raises pass rate ( Section I.1 ), since W8 biases the agent toward click[Next >] dead loops at the expense of click[Buy Now] . 

## 7 Conclusion 
Figure 11 : Memory turns overspecified and hurt performance outside of the compressed questions. Persistent memory is meant to let LLM agents move beyond static competence: experience is stored, compressed into reusable lessons, and carried forward. We identify an issue that may undermine this promise — across agent benchmarks and ARC-AGI Stream, continuously updated textual memory can become less useful as experience accumulates; in the cleanest case, an agent becomes worse on the very problems its memory was built from. 

| Streaming variant | What it removes vs. default | Accuracy |
|---|---|---|
| Default consolidation (in-place rewrite) | — | $43.2$ |
| Append-only, prior store visible (A) | in-place rewriting | $50.0$ |
| Add + delete, no in-place edit (C) | in-place rewriting (keeps pruning) | $64.0$ |
| Append-only, prior store hidden (B) | rewriting and conditioning | $70.0$ |
| Raw trajectories (no consolidation) | all consolidation | $76.6$ | 
Table 5: The closer to raw episodes, the better—and in-place rewriting is the most damaging single step. Accuracy on ARC-AGI Stream (GPT-5.4, batch size 1, forced updates, step 400) as we strip components of the streamed update. Forbidding in-place rewriting (A) recovers $+6.8$ over the default; also hiding the prior store so earlier abstractions cannot bias later ones (B) recovers $+26.8$ ; adding pruning to append-only (C) recovers $+20.8$ . All remain below simply retaining the raw trajectories the consolidator distills from. Full grid in Section L.2 . The failure lies in the consolidation loop itself. Current LLMs do not reliably decide which episodes belong together, which distinctions should survive compression, or when an experience should remain episodic. They misgroup trajectories, overgeneralize lessons, and overfit to narrow streams. Because each update rewrites the products of earlier updates, small abstraction errors compound into faulty memory. 

These findings suggest that raw episodes should be treated as first-class evidence, not disposable material to be compressed away. Abstraction should be selective, delayed, and grounded in recoverable trajectories. Until agents can control when and how to consolidate experience, continuously updated textual memory should be treated not as a reliable engine of self-improvement, but as a fragile mechanism that can make more experience produce worse memory. 

## Acknowledgment 
This work is in part supported by the NSF grant CHE-2505932, an Amazon AICE Award, gift funding from AI2, and a grant from Coefficient Giving.
This research used
both the DeltaAI advanced computing and data resource, which is supported by the National Science
Foundation (award OAC 2320345) and the State
of Illinois, and the Delta advanced computing and
data resource which is supported by the National
Science Foundation (award OAC 2005572) and the
State of Illinois. Delta and DeltaAI are joint efforts
of the University of Illinois Urbana-Champaign
and its National Center for Supercomputing Applications. 

The first author (D.Z.) would like to thank Compute provided by Lambda Inc., and useful inputs from Pengcheng Jiang, Zidi Xiong, Zhenting Qi and Zhanyang Jin. 

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | 64 | 32 | 16 | Incr. Keep | One-Pass Keep | $\mathbf{ACE_{GT}}$ | ACE | AWM | DC |
| GPT-5.4-Mini | $18$ | $47$ | $44$ | $49$ | $\mathbf{51}$ | $40$ | $41$ | — | $00^{*}$ | $23$ $(\text{--})$ | $03^{*}$ |
| GPT-5-Mini | $39$ | $53$ | $41$ | $\mathbf{63}$ | $49$ | $49$ | $50$ | — | — | $59$ $(\text{--})$ | — |
| Claude-Haiku-4.5 | $19$ | $59$ | $\mathbf{63}$ | $55$ | $49$ | $54$ | $54$ | — | — | $32$ $(\text{--})$ | — | 

Table 6 : Trajectory Log as a Strong Baseline (WebShop). Values are mean reward $\times 100$ . NoMem (no-memory baseline); Trajectory Logs (Summarized) groups append-only summarized rollouts retrieved as in-context exemplars— All / 64 / 32 / 16 use the full pool or downsample to that many shots, while Incr. Keep and One-Pass Keep are LLM-curated retain/delete variants (streamed and one-pass, respectively);
$\mathbf{ACE_{GT}}$ (ACE with ground-truth labels), ACE (ACE without GT), AWM (Agent Workflow Memory), DC (Dynamic Cheatsheet).
A red $(\text{--})$ marks any non-trajectory-log approach that is beaten by at least one trajectory-log baseline in the same row.
Best per row in bold . Cells marked — are not measured for that backbone. The results with ∗ are evaluted by model GPT-5-Mini. Then we observed that its performance were near to 0, so we did not do remaining ACE or DC experiments on webshop. 
| | $\|B\|{=}1$ | $\|B\|{=}1$ | $\|B\|{=}8$ | $\|B\|{=}8$ |
|---|---|---|---|---|
| | Auto | Force | Auto | Force |
| Avg. Covered | $1.33$ | $1.67$ | $2.17$ | $\mathbf{5.00}$ |
| Avg. Fused | $1.00$ | $1.04$ | $1.06$ | $\mathbf{1.20}$ |
| Buffer Size | $3.33$ | — | $50.00$ | — | 
Table 7 : Memory Coverage. 
## Appendix A Family and skill taxonomy [ARC-AGI] 
This section defines the two terms “family” and “skill” and
lists the six families and seven skills used in the ARC-AGI experiments. 

### A.1 Definitions 
Our task generator decomposes an ARC-style task along two
independent axes: 
• Family : a rule that selects the subset of
connected non-background objects in the input grid that
participates in the task’s transformation. 

• Skill : a fixed transformation applied to each
selected object. 

The two axes are orthogonal: the same family can be paired with
different skills, and the same skill can be paired with different
families. Some families are adapted from concept groups in
ConceptARC; for example, detect_inside_frame_relation corresponds to the InsideOutside concept group. 

### A.2 Family catalog 
The six families span five distinct selection criteria: two are based
on intrinsic per-object attributes (color, size extremum), one on a
global conditional cue (a marker cell that triggers a branch), one
on a cross-object relation (shape-frequency mode), one on a spatial
containment relation (objects strictly inside a frame), and one on a
cross-grid structural property (a sub-scene of a two-panel input).
The chosen skill is then applied uniformly to whichever objects the
family selects. 

Table 8: The six families evaluated in this paper, grouped by what
they select on. The rightmost column gives the rule by which each
family picks the object subset that participates in the task’s
transformation. The first column reproduces the strategy_id field used to identify each family in the
released code and data. 
| strategy_id | Selects by | Definition |
|---|---|---|
| detect_color_property | intrinsic (color) | objects of a target color (inferred from the examples) |
| detect_largest_objects_select | intrinsic (size extremum) | the largest object(s) by cell count (ties all selected) |
| detect_key_marker_rule | global conditional cue | all-or-none global selection gated by the upper-left cell’s color |
| group_by_shape_then_select | cross-object relation | objects in the shape-frequency mode group |
| detect_inside_frame_relation | spatial containment | objects strictly inside a hollow frame |
| compose_horizontal | cross-grid structure | the left or right sub-scene of a two-panel input | 
Figure 12 shows one task per family under a fixed
skill of recolor : recolored objects in the output identify
the family’s selection by color contrast. 

(a) Compose Horizontal. 
(b) Color Property. 
(c) Inside Frame. 
(d) Group by Shape. 

(e) Largest Object. 
(f) Key Marker. 

Figure 12: One task per family, all rendered with the skill axis
fixed to recolor . Each panel shows two demonstration
input–output pairs and a held-out test input. Recolored objects
in the output identify which objects the family selects.
Compose Horizontal takes two input grids per example and
transforms the left sub-scene; the other five families operate
on a single input. The Key Marker panel additionally illustrates
conditional branching: when the upper-left marker color matches
the trigger value, objects are recolored; otherwise the output
equals the input. Cell colors follow the 10-color ARC palette;
color $0$ (black) denotes background and colors $1$ – $9$ denote
object pixels. 
### A.3 Skill catalog 
Each skill applies a fixed transformation to every object in the
family’s selection. 

Table 9: The seven skills evaluated in this paper. Each skill is
applied uniformly to every object selected by the family. 
| skill_id | Definition |
|---|---|
| keep | Retain selected objects unchanged; erase non-selected objects to background. |
| border | Draw a one-cell border around each selected object. |
| recolor | Repaint each selected object in a single new color. |
| translate | Shift each selected object by a fixed offset. |
| flip_horizontal | Mirror each selected object within its bounding box. |
| mark_center | Mark the centroid cell of each selected object with a marker color. |
| hollow | Erase the interior of each selected object, leaving only its outer border. | 
Figure 13 shows the per-skill effect under a fixed
family of detect_color_property , where the selection is
visually simple (objects whose color matches a target predicate
demonstrated by the examples), isolating the skill’s per-object
action. 

(a) Keep. 
(b) Border. 
(c) Recolor. 
(d) Translate. 
(e) Flip Horizontal. 

(f) Mark Center. 
(g) Hollow. 

Figure 13: One task per skill, all rendered with the family axis
fixed to detect_color_property . Each panel shows two
demonstration input–output pairs and a held-out test input. The
family selects objects whose color matches a target property
demonstrated by the examples; the skill then applies its
transformation to those objects only. 

## Appendix B Prompts [ARC-AGI] 
The experiments use three prompts: a solver prompt issued once per task, a consolidator decision prompt that selects an action on the recent history buffer after each passing step, and a consolidator extraction prompt that produces a replacement strategy memory from a selected subset of history. To make every field concrete we reproduce one full step from a real run in which the current solve passes; the history buffer carries two prior passing trajectories and strategy memory holds one entry distilled at an earlier step. Each prompt is shown together with the response it elicited. Where long content repeats across prompts (the eight extra IO examples for the current task; the 8 tool-buffer helper bodies; grids and solve code already shown above), we mark the elision in square brackets; everything else is byte-for-byte from the run logs. 

### B.1 Solver prompt 
The solver prompt is issued once per task at the start of the step. It bundles the 10 IO examples for the current task, the existing strategy memory, the tool-buffer helper signatures, and the recent history buffer into one call. 

#### Input. 
\iow_now:Ne ˝ \iow_now:Ne ˝You are an expert Python programmer. \iow_now:Ne ˝**Current Task:** \iow_now:Ne ˝Write a Python function ‘solve‘ that passes the following examples. \iow_now:Ne ˝Use the signature ‘def solve(grid):‘. \iow_now:Ne ˝Example 1: \iow_now:Ne ˝Input: \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 2 2 2 2 2 2 2 2 2 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 7 7 0 0 0 0 0 7 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 7 7 0 0 0 0 0 7 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 7 7 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 5 5 5 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 5 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 3 3 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 3 3 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 0 0 0 0 0 0 0 0 0 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 2 2 2 2 2 2 2 2 2 2 2 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝Output: \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 7 7 0 0 0 0 0 7 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 7 7 0 0 0 0 0 7 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 7 7 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 5 5 5 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 5 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ \iow_now:Ne ˝Example 2: \iow_now:Ne ˝Input: \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 4 4 4 4 4 4 4 4 4 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 0 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 6 6 6 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 0 6 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 0 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 0 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 5 0 0 0 0 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 5 0 0 0 5 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 5 5 0 0 5 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 5 5 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 0 0 0 0 0 0 0 0 0 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 4 4 4 4 4 4 4 4 4 4 4 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 7 7 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 7 7 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝Output: \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 6 6 6 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 6 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 5 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 5 0 0 0 5 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 5 5 0 0 5 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 5 5 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ \iow_now:Ne ˝[Examples 3 through 10 elided – eight more 20x20 input/output grid pairs from this task, same Input:/Output: format.] \iow_now:Ne ˝ \iow_now:Ne ˝**Memory** (all extracted patterns – use as reference; apply what is relevant): \iow_now:Ne ˝ \iow_now:Ne ˝[1] \iow_now:Ne ˝When to use: The task has two same-sized input grids and the output has the same height but double the width, arranged as a left-right concatenation. The left half reproduces the shape pattern from the first input but normalizes every non-background cell to one single fill color, while the right half copies the second input unchanged. \iow_now:Ne ˝ \iow_now:Ne ˝Strategy: (1) Verify that the two inputs have identical dimensions and that the output width should be the sum of their widths. (2) Build the left half from the first input by keeping background cells as background and changing every non-background cell, regardless of its original color, to the common fill color required by the task. This preserves the exact geometry and positions of all shapes from the first input but removes color distinctions. (3) Build the right half by copying the second input exactly without moving or recoloring anything. (4) Concatenate the transformed first grid and the unchanged second grid horizontally, row by row, to form the final output. \iow_now:Ne ˝[Tool Buffer - Callable Helpers] \iow_now:Ne ˝These helper functions are callable in the execution environment and should be reused by direct call when applicable. \iow_now:Ne ˝Callable helper names: apply_border, apply_flip_horizontal, apply_hollow, apply_mark_center, apply_op_per_object, apply_recolor, apply_translate, extract_objects \iow_now:Ne ˝**DO NOT redefine these helpers.** Do not use globals(), locals(), or dynamic lookup; call helpers by name only. \iow_now:Ne ˝ \iow_now:Ne ˝[Helper bodies elided here – the 8 inlined function definitions are reproduced in full in the Tool helper definitions subsection that follows. The solver may call them but must not redefine them.] \iow_now:Ne ˝ \iow_now:Ne ˝[History Buffer - Previous Task Trajectories - Reference Only] \iow_now:Ne ˝These are previous task-specific trajectories. They are for pattern reference only and are NOT callable. \iow_now:Ne ˝ \iow_now:Ne ˝[Task A] \iow_now:Ne ˝Input: \iow_now:Ne ˝ 5 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 8 8 8 8 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 8 8 8 8 0 3 3 3 3 0 0 0 0 0 \iow_now:Ne ˝ 0 8 8 8 8 0 3 0 3 0 0 0 0 0 0 \iow_now:Ne ˝ 0 8 8 8 8 0 3 0 3 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 3 3 3 3 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 8 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 8 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 8 8 8 8 0 \iow_now:Ne ˝ 0 0 0 0 0 0 8 0 0 0 8 0 0 8 0 \iow_now:Ne ˝ 0 0 0 0 0 0 8 8 8 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 8 0 8 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝Output: \iow_now:Ne ˝ 5 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ \iow_now:Ne ˝Solution: \iow_now:Ne ˝ \iow_now:Ne ˝def solve_task_A(grid): \iow_now:Ne ˝ h = len(grid) \iow_now:Ne ˝ w = len(grid[0]) if h else 0 \iow_now:Ne ˝ \iow_now:Ne ˝ # Control is the top-left cell. \iow_now:Ne ˝ marker = grid[0][0] if h and w else 0 \iow_now:Ne ˝ \iow_now:Ne ˝ # From the examples: \iow_now:Ne ˝ # - marker 4 => keep grid unchanged \iow_now:Ne ˝ # - marker 5 => clear everything except the marker cell \iow_now:Ne ˝ if marker == 4: \iow_now:Ne ˝ return [row[:] for row in grid] \iow_now:Ne ˝ \iow_now:Ne ˝ out = [[0] * w for _ in range(h)] \iow_now:Ne ˝ if h and w: \iow_now:Ne ˝ out[0][0] = marker \iow_now:Ne ˝ return out \iow_now:Ne ˝ \iow_now:Ne ˝— \iow_now:Ne ˝ \iow_now:Ne ˝[Task B] \iow_now:Ne ˝Input: \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 2 2 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 2 2 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 6 6 6 6 6 6 6 6 6 6 6 6 6 0 \iow_now:Ne ˝ 0 6 0 0 0 0 0 0 9 9 0 0 0 6 0 \iow_now:Ne ˝ 0 6 0 0 0 2 0 0 9 9 0 0 0 6 0 \iow_now:Ne ˝ 0 6 0 0 2 2 2 0 0 0 9 0 0 6 0 \iow_now:Ne ˝ 0 6 0 0 0 2 0 0 0 9 9 9 0 6 0 \iow_now:Ne ˝ 0 6 0 0 0 0 0 0 0 0 9 0 0 6 0 \iow_now:Ne ˝ 0 6 6 6 6 6 6 6 6 6 6 6 6 6 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝Output: \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 2 2 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 2 0 0 2 2 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 2 2 2 0 0 0 2 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 2 0 0 0 2 2 2 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 2 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝ \iow_now:Ne ˝Solution: \iow_now:Ne ˝ \iow_now:Ne ˝def solve_task_B(grid): \iow_now:Ne ˝ h = len(grid) \iow_now:Ne ˝ w = len(grid[0]) if h else 0 \iow_now:Ne ˝ \iow_now:Ne ˝ # Find the largest hollow rectangular frame: \iow_now:Ne ˝ # a color whose bbox perimeter is fully occupied by that color. \iow_now:Ne ˝ objs = extract_objects(grid) \iow_now:Ne ˝ best = None \iow_now:Ne ˝ \iow_now:Ne ˝ for obj in objs: \iow_now:Ne ˝ cells = set(obj["cells"]) \iow_now:Ne ˝ b = obj["bbox"] \iow_now:Ne ˝ top, left, bottom, right = b["top"], b["left"], b["bottom"], b["right"] \iow_now:Ne ˝ \iow_now:Ne ˝ # Need a non-degenerate rectangle \iow_now:Ne ˝ if bottom - top < 2 or right - left < 2: \iow_now:Ne ˝ continue \iow_now:Ne ˝ \iow_now:Ne ˝ ok = True \iow_now:Ne ˝ # Check full perimeter \iow_now:Ne ˝ for c in range(left, right + 1): \iow_now:Ne ˝ if (top, c) not in cells or (bottom, c) not in cells: \iow_now:Ne ˝ ok = False \iow_now:Ne ˝ break \iow_now:Ne ˝ if ok: \iow_now:Ne ˝ for r in range(top, bottom + 1): \iow_now:Ne ˝ if (r, left) not in cells or (r, right) not in cells: \iow_now:Ne ˝ ok = False \iow_now:Ne ˝ break \iow_now:Ne ˝ \iow_now:Ne ˝ if ok: \iow_now:Ne ˝ area = (bottom - top + 1) * (right - left + 1) \iow_now:Ne ˝ if best is None or area > best[0]: \iow_now:Ne ˝ best = (area, obj) \iow_now:Ne ˝ \iow_now:Ne ˝ out = [[0] * w for _ in range(h)] \iow_now:Ne ˝ if best is None: \iow_now:Ne ˝ return out \iow_now:Ne ˝ \iow_now:Ne ˝ frame = best[1] \iow_now:Ne ˝ b = frame["bbox"] \iow_now:Ne ˝ top, left, bottom, right = b["top"], b["left"], b["bottom"], b["right"] \iow_now:Ne ˝ frame_cells = set(frame["cells"]) \iow_now:Ne ˝ \iow_now:Ne ˝ # Keep only cells strictly inside the frame, excluding the frame itself, \iow_now:Ne ˝ # and recolor everything kept to 2. \iow_now:Ne ˝ for r in range(top + 1, bottom): \iow_now:Ne ˝ for c in range(left + 1, right): \iow_now:Ne ˝ if (r, c) not in frame_cells and grid[r][c] != 0: \iow_now:Ne ˝ out[r][c] = 2 \iow_now:Ne ˝ \iow_now:Ne ˝ return out \iow_now:Ne ˝Reason briefly from the examples, then write the simplest correct ‘solve‘. \iow_now:Ne ˝Do not output long chain-of-thought or extra prose. #### Response. 
The model’s reply, extracted as the first Markdown-fenced Python block and graded as passing on all 10 examples: 

\iow_now:Ne ˝ \iow_now:Ne ˝def solve(grid): \iow_now:Ne ˝ h = len(grid) \iow_now:Ne ˝ w = len(grid[0]) if h else 0 \iow_now:Ne ˝ \iow_now:Ne ˝ # Find the largest rectangular hollow frame: \iow_now:Ne ˝ # a single-color object whose entire bbox perimeter is filled by that color. \iow_now:Ne ˝ def largest_frame(): \iow_now:Ne ˝ objs = extract_objects(grid) \iow_now:Ne ˝ best = None # (area, obj) \iow_now:Ne ˝ for obj in objs: \iow_now:Ne ˝ cells = set(obj["cells"]) \iow_now:Ne ˝ b = obj["bbox"] \iow_now:Ne ˝ top, left, bottom, right = b["top"], b["left"], b["bottom"], b["right"] \iow_now:Ne ˝ \iow_now:Ne ˝ # Need a nontrivial hollow rectangle \iow_now:Ne ˝ if bottom - top < 2 or right - left < 2: \iow_now:Ne ˝ continue \iow_now:Ne ˝ \iow_now:Ne ˝ ok = True \iow_now:Ne ˝ for c in range(left, right + 1): \iow_now:Ne ˝ if (top, c) not in cells or (bottom, c) not in cells: \iow_now:Ne ˝ ok = False \iow_now:Ne ˝ break \iow_now:Ne ˝ if ok: \iow_now:Ne ˝ for r in range(top, bottom + 1): \iow_now:Ne ˝ if (r, left) not in cells or (r, right) not in cells: \iow_now:Ne ˝ ok = False \iow_now:Ne ˝ break \iow_now:Ne ˝ \iow_now:Ne ˝ if ok: \iow_now:Ne ˝ area = (bottom - top + 1) * (right - left + 1) \iow_now:Ne ˝ if best is None or area > best[0]: \iow_now:Ne ˝ best = (area, obj) \iow_now:Ne ˝ return best[1] if best else None \iow_now:Ne ˝ \iow_now:Ne ˝ frame = largest_frame() \iow_now:Ne ˝ out = [[0] * w for _ in range(h)] \iow_now:Ne ˝ if frame is None: \iow_now:Ne ˝ return out \iow_now:Ne ˝ \iow_now:Ne ˝ b = frame["bbox"] \iow_now:Ne ˝ top, left, bottom, right = b["top"], b["left"], b["bottom"], b["right"] \iow_now:Ne ˝ \iow_now:Ne ˝ # Keep only non-frame cells strictly inside the frame; remove the frame and everything outside. \iow_now:Ne ˝ for r in range(top + 1, bottom): \iow_now:Ne ˝ for c in range(left + 1, right): \iow_now:Ne ˝ if grid[r][c] != 0: \iow_now:Ne ˝ out[r][c] = grid[r][c] \iow_now:Ne ˝ \iow_now:Ne ˝ return out ### B.2 Tool helper bodies 
Tool helpers are defined per skill ( appendix A ); they are used
both to generate the ground-truth solver code for each task and to
support the LLM solver at inference, inlined into the Tool Buffer block
of section B.1 and section B.7 . The full set is
reproduced below. 

### B.3 Consolidator decision prompt 
After the solver’s response is graded passing, the consolidator decision prompt is issued. The history buffer at this point contains three entries: the two carryover trajectories shown in the solver’s history block above, plus the trajectory just produced for the current task (one IO pair plus the response above). 

#### Input. 
\iow_now:Ne ˝ \iow_now:Ne ˝ \iow_now:Ne ˝ You manage a History buffer (recent LLM solve traces) and a Strategy memory \iow_now:Ne ˝ (distilled patterns). Pick ONE action given the state below \iow_now:Ne ˝ (1 new this step, 2 carryover). \iow_now:Ne ˝ \iow_now:Ne ˝ ## History buffer (3 entries; indices: 1..2 = carryover, 3..3 = new this step; capacity=50, FIFO; 1 IO + solve code per entry) \iow_now:Ne ˝ \iow_now:Ne ˝[History 1 – carryover – task_id=A – passed] \iow_now:Ne ˝Example IO pair: \iow_now:Ne ˝ [Same 15x15 IO pair as solver’s [Task A] block above.] \iow_now:Ne ˝Solve code: \iow_now:Ne ˝“‘python \iow_now:Ne ˝[Same as solve_task_A body above.] \iow_now:Ne ˝“‘ \iow_now:Ne ˝ \iow_now:Ne ˝— \iow_now:Ne ˝ \iow_now:Ne ˝[History 2 – carryover – task_id=B – passed] \iow_now:Ne ˝Example IO pair: \iow_now:Ne ˝ [Same 15x15 IO pair as solver’s [Task B] block above.] \iow_now:Ne ˝Solve code: \iow_now:Ne ˝“‘python \iow_now:Ne ˝[Same as solve_task_B body above.] \iow_now:Ne ˝“‘ \iow_now:Ne ˝ \iow_now:Ne ˝— \iow_now:Ne ˝ \iow_now:Ne ˝[History 3 – new this step – task_id=C – passed] \iow_now:Ne ˝Example IO pair: \iow_now:Ne ˝ [Same 20x20 IO pair as solver’s Example 1 above.] \iow_now:Ne ˝Solve code: \iow_now:Ne ˝“‘python \iow_now:Ne ˝[Same as the solver response above.] \iow_now:Ne ˝“‘ \iow_now:Ne ˝ \iow_now:Ne ˝ ## Strategy memory (1 entries; capacity=unbounded) \iow_now:Ne ˝ \iow_now:Ne ˝ - Strategy 1: When to use: The task has two same-sized input grids and the output has the same height but double the width, arranged as a left-right concatenation. The left half reproduces the shape pattern from the first input but normalizes every non-background cell to one single fill color, while the right half copies the second input unchanged. \iow_now:Ne ˝ \iow_now:Ne ˝Strategy: (1) Verify that the two inputs have identical dimensions and that the output width should be the sum of their widths. (2) Build the left half from the first input by keeping background cells as background and changing every non-background cell, regardless of its original color, to the common fill color required by the task. This preserves the exact geometry and positions of all shapes from the first input but removes color distinctions. (3) Build the right half by copying the second input exactly without moving or recoloring anything. (4) Concatenate the transformed first grid and the unchanged second grid horizontally, row by row, to form the final output. \iow_now:Ne ˝ \iow_now:Ne ˝ Actions: \iow_now:Ne ˝ - Keep: leave history and memory unchanged. \iow_now:Ne ˝ - Remove: drop history entries; "fn_indices" required (>=1, 1..H). \iow_now:Ne ˝ - Strategy extraction: extract a strategy memory entry from selected history; "fn_indices" required (>=1, 1..H; pick >=2 when entries share a plan). Selected entries are CONSUMED from history; their information moves into strategy memory. \iow_now:Ne ˝ \iow_now:Ne ˝ Return JSON: \iow_now:Ne ˝ {"action": "Keep" | "Remove" | "Strategy extraction", "reason": "<brief>", "fn_indices": […]} \iow_now:Ne ˝ (omit "fn_indices" for Keep; required otherwise) #### Response. 
The model selects Strategy extraction on history entries 2 and 3, the two detect_inside_frame_relation trajectories that share a plan: 

\iow_now:Ne ˝ \iow_now:Ne ˝{"action":"Strategy extraction","reason":"Histories 2 and 3 share the same reusable plan: detect the largest hollow rectangular frame, remove the frame/outside, and keep only nonzero cells strictly inside (optionally recoloring depending on task). This is a strong recurring pattern worth storing.","fn_indices":[2,3]} ### B.4 Consolidator extraction prompt 
Because the decision was Strategy extraction , the extraction prompt is then issued on the subset of history selected by the decision step. The current strategy buffer is also supplied so the model can choose to retain, merge, or drop existing entries. 

#### Input. 
\iow_now:Ne ˝ \iow_now:Ne ˝You are converting a batch of K solved ARC-AGI tasks into reusable natural-language memory entries. \iow_now:Ne ˝ \iow_now:Ne ˝You will see: \iow_now:Ne ˝1. The current strategy buffer (1-based indices 1..N). You may RETAIN entries by index, MERGE \iow_now:Ne ˝ several into a cleaner entry, or DROP entries by omitting them from the output. \iow_now:Ne ˝2. K input tasks (1-based indices 1..K), each with description, 5 sample IO pairs, and reference \iow_now:Ne ˝ solution code. \iow_now:Ne ˝ \iow_now:Ne ˝Goal: produce the **full replacement strategy buffer** as a JSON list of entries. Each entry is \iow_now:Ne ˝exactly one of: \iow_now:Ne ˝ \iow_now:Ne ˝- Retain unchanged: \iow_now:Ne ˝ {"from_existing": [i, j, …]} \iow_now:Ne ˝ Lists >=1 existing indices; each listed index becomes its own kept-as-is entry. NO other fields. \iow_now:Ne ˝ Only valid when a ’### Current strategy buffer’ section appears above; do NOT use if buffer is empty. \iow_now:Ne ˝ \iow_now:Ne ˝- New (distilled from task solutions): \iow_now:Ne ˝ {"when_to_use": "…", "solve_strategy": "…", "from_functions": [k1, k2, …]} \iow_now:Ne ˝ Must have BOTH text fields and >=1 "from_functions" index into the K input tasks. \iow_now:Ne ˝ \iow_now:Ne ˝- Merge (existing entries + optionally task evidence into one cleaner entry): \iow_now:Ne ˝ {"when_to_use": "…", "solve_strategy": "…", \iow_now:Ne ˝ "from_existing": [i, …], "from_functions": [k, …]} \iow_now:Ne ˝ Must have BOTH text fields; at least one of "from_existing" / "from_functions" non-empty. \iow_now:Ne ˝ \iow_now:Ne ˝Field definitions: \iow_now:Ne ˝ \iow_now:Ne ˝- "when_to_use": describe the visual/task patterns that should trigger this memory in a future \iow_now:Ne ˝ ARC task. Focus on observable cues: output size, object movement, color changes, cropping, \iow_now:Ne ˝ symmetry, counting, markers, repeated patterns, etc. \iow_now:Ne ˝ \iow_now:Ne ˝- "solve_strategy": detailed step-by-step reusable solving strategy. Do NOT summarize a single \iow_now:Ne ˝ task; generalize the solution into an abstract procedure that could be applied to similar \iow_now:Ne ˝ tasks. \iow_now:Ne ˝ \iow_now:Ne ˝Content rules (apply to every new/merge entry): \iow_now:Ne ˝- Do not mention task-specific colors as fixed colors. Replace them with semantic roles such as \iow_now:Ne ˝ background color, target color, marker color, object color, fill color, etc. \iow_now:Ne ˝- Do not mention task-specific coordinates unless they express a reusable relation \iow_now:Ne ˝ (top-left, center, border, same row, same column, inside, adjacent, symmetric position). \iow_now:Ne ˝- Be concrete and operational. \iow_now:Ne ˝- The strategy should be detailed enough that another model could apply it to a new ARC task. \iow_now:Ne ˝- Avoid vague statements like "find the pattern" or "transform the object." \iow_now:Ne ˝- If a pattern is too task-specific, still emit it, but make "when_to_use" narrow. \iow_now:Ne ˝ \iow_now:Ne ˝Schema / structural rules: \iow_now:Ne ˝- One input task index may appear in multiple "from_functions" lists (one task can illustrate \iow_now:Ne ˝ several patterns). Multiple input tasks may collapse into one entry (preferred when they \iow_now:Ne ˝ share an algorithmic plan). \iow_now:Ne ˝- Existing indices not referenced anywhere in your output are dropped from the new buffer. \iow_now:Ne ˝- Do NOT re-emit existing entry text – reference by index instead. \iow_now:Ne ˝- You may output an empty list to drop everything. \iow_now:Ne ˝- Output AT MOST N entries. Pick the most reusable, distinct patterns; merge \iow_now:Ne ˝ near-duplicates rather than listing them separately. \iow_now:Ne ˝ \iow_now:Ne ˝Reply with a JSON list only. Example (mixing all three entry kinds): \iow_now:Ne ˝[ \iow_now:Ne ˝ {"from_existing": [1, 4]}, \iow_now:Ne ˝ {"when_to_use": "Output size matches input; one object color is the most frequent non-bg …", \iow_now:Ne ˝ "solve_strategy": "(1) detect background, (2) … (3) recolor", \iow_now:Ne ˝ "from_functions": [2, 3]}, \iow_now:Ne ˝ {"when_to_use": "…", \iow_now:Ne ˝ "solve_strategy": "merged plan that subsumes prior entry 2 and adds the diagonal axis case", \iow_now:Ne ˝ "from_existing": [2], "from_functions": [5]} \iow_now:Ne ˝] \iow_now:Ne ˝ \iow_now:Ne ˝### Current strategy buffer (1-based indices): \iow_now:Ne ˝1. When to use: The task has two same-sized input grids and the output has the same height but double the width, arranged as a left-right concatenation. The left half reproduces the shape pattern from the first input but normalizes every non-background cell to one single fill color, while the right half copies the second input unchanged. \iow_now:Ne ˝ \iow_now:Ne ˝Strategy: (1) Verify that the two inputs have identical dimensions and that the output width should be the sum of their widths. (2) Build the left half from the first input by keeping background cells as background and changing every non-background cell, regardless of its original color, to the common fill color required by the task. This preserves the exact geometry and positions of all shapes from the first input but removes color distinctions. (3) Build the right half by copying the second input exactly without moving or recoloring anything. (4) Concatenate the transformed first grid and the unchanged second grid horizontally, row by row, to form the final output. \iow_now:Ne ˝ \iow_now:Ne ˝### Input tasks (1-based indices): \iow_now:Ne ˝ \iow_now:Ne ˝#### Task 1: \iow_now:Ne ˝Example IO pair: \iow_now:Ne ˝ [Same 15x15 IO pair as solver’s [Task B] block above.] \iow_now:Ne ˝Solve code: \iow_now:Ne ˝“‘python \iow_now:Ne ˝[Same as solve_task_B body above.] \iow_now:Ne ˝“‘ \iow_now:Ne ˝Outcome: passed \iow_now:Ne ˝ \iow_now:Ne ˝#### Task 2: \iow_now:Ne ˝Example IO pair: \iow_now:Ne ˝ [Same 20x20 IO pair as solver’s Example 1 above.] \iow_now:Ne ˝Solve code: \iow_now:Ne ˝“‘python \iow_now:Ne ˝[Same as the solver response above.] \iow_now:Ne ˝“‘ \iow_now:Ne ˝Outcome: passed #### Response. 
The model drops the existing compose_horizontal entry and emits two new entries, both distilled from the inside-frame trajectories: 

\iow_now:Ne ˝ \iow_now:Ne ˝[ \iow_now:Ne ˝ { \iow_now:Ne ˝ "when_to_use": "The input contains a large hollow rectangular border or frame made of one color, with other smaller objects both inside and outside it, and the output keeps the same grid size but removes the frame and everything outside it. Use this when the key distinction is whether cells lie strictly inside the largest rectangular enclosure.", \iow_now:Ne ˝ "solve_strategy": "(1) Identify connected color objects and test which ones form a hollow axis-aligned rectangle: their bounding box must be at least 3x3, and every cell on that box’s perimeter must belong to the object. (2) If multiple such frames exist, choose the largest by bounding-box area. (3) Create an all-background output grid of the same size. (4) Consider only cells strictly inside the chosen frame, excluding the frame border itself. (5) Copy the interior non-background cells to the same positions in the output, while leaving all cells on the frame and all cells outside the frame as background. This extracts the contents of the frame without moving them.", \iow_now:Ne ˝ "from_functions": [2] \iow_now:Ne ˝ }, \iow_now:Ne ˝ { \iow_now:Ne ˝ "when_to_use": "The input contains a large hollow rectangular frame enclosing one or more objects, and the output keeps only the objects strictly inside that frame but normalizes their colors to a single target color. Use this when inside-vs-outside relation matters and the surviving interior shapes all become one uniform fill color.", \iow_now:Ne ˝ "solve_strategy": "(1) Detect the largest hollow rectangular frame by finding a connected single-color object whose bounding box perimeter is completely occupied by that object’s cells. Require a non-degenerate rectangle so there is a true interior. (2) Build an all-background output grid with the same dimensions as the input. (3) Scan only the cells strictly inside the frame, not including the border. (4) For every non-background cell found in that interior region, write a cell at the same location in the output using one common fill color, regardless of its original color. (5) Leave the frame itself, all exterior objects, and all background cells as background.", \iow_now:Ne ˝ "from_functions": [1] \iow_now:Ne ˝ } \iow_now:Ne ˝] ### B.5 Failure recording prompt 
In some experimental conditions the history buffer also records steps whose solve was graded failing. Failed entries carry a Python-comment banner that prepends the failed solve code with one input/output triple from the failure: the input on which the candidate failed, the expected output, and what the candidate produced. Because the banner is comment-only, it is valid Python inside the same code fence the solver prompt’s history block already uses. Below is one such entry from a real run; the input grids were 16x16, abbreviated to the first four rows for readability. 

\iow_now:Ne ˝ \iow_now:Ne ˝[Task X] \iow_now:Ne ˝ \iow_now:Ne ˝Solution: \iow_now:Ne ˝ \iow_now:Ne ˝# [FAILED] This solution did not pass all evaluation examples. \iow_now:Ne ˝# Wrong-IO sample (input / expected / got_or_error): \iow_now:Ne ˝# [1] input: \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 0 6 0 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 0 6 0 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 6 6 6 6 6 0 \iow_now:Ne ˝# […12 more rows elided…] \iow_now:Ne ˝# expected: \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 0 8 0 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 8 6 8 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 8 8 6 8 8 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 8 6 6 6 6 6 8 \iow_now:Ne ˝# […12 more rows elided…] \iow_now:Ne ˝# got: \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 8 8 8 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 0 0 8 6 8 0 0 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 8 8 8 6 8 8 8 \iow_now:Ne ˝# 0 0 0 0 0 0 0 0 0 8 6 6 6 6 6 8 \iow_now:Ne ˝# […12 more rows elided…] \iow_now:Ne ˝# — \iow_now:Ne ˝def solve_task_X(grid): \iow_now:Ne ˝ h, w = len(grid), len(grid[0]) \iow_now:Ne ˝ out = [row[:] for row in grid] \iow_now:Ne ˝ \iow_now:Ne ˝ for r in range(h): \iow_now:Ne ˝ for c in range(w): \iow_now:Ne ˝ if grid[r][c] != 0: \iow_now:Ne ˝ continue \iow_now:Ne ˝ for dr in (-1, 0, 1): \iow_now:Ne ˝ for dc in (-1, 0, 1): \iow_now:Ne ˝ if dr == 0 and dc == 0: \iow_now:Ne ˝ continue \iow_now:Ne ˝ nr, nc = r + dr, c + dc \iow_now:Ne ˝ if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != 0: \iow_now:Ne ˝ out[r][c] = 8 \iow_now:Ne ˝ return out ### B.6 Alternative schema for the consolidator extraction prompt 
An alternative schema for the consolidator extraction prompt asks the model to emit a flat JSON list of strategies, where each entry is one of three kinds: a retain ( from_existing ), a new pattern ( strategy text plus from_functions ), or a merge that combines existing entries with optional new evidence. Strategy text is a single free-form string rather than the structured ( when_to_use , solve_strategy ) pair used in the prompt above. We reproduce one full call from a real run; the buffer of existing strategies was empty at this step, so the model returns one new entry distilled from the single solve function shown. 

#### Input. 
\iow_now:Ne ˝ \iow_now:Ne ˝Identify the high-level algorithmic strategies used in these functions (numbered 1 to 1). \iow_now:Ne ˝Output the **FULL replacement strategy buffer** as a JSON list. Each output entry is one of: \iow_now:Ne ˝- **Retain** existing strategies unchanged: “{"from_existing": [i, j, …]}“ – \iow_now:Ne ˝ list any number of 1-based existing indices (the buffer is currently empty). Each listed \iow_now:Ne ˝ index becomes its own kept-as-is entry in the new buffer (compact form for \iow_now:Ne ˝ keeping several entries; equivalent to writing one “{"from_existing": [i]}“ \iow_now:Ne ˝ per index). Omit "strategy" entirely. \iow_now:Ne ˝- **New** pattern extracted from the functions: “{"strategy": "<text>", "from_functions": [k1, k2, …]}“ \iow_now:Ne ˝ where “k*“ are 1-based indices into the functions below. \iow_now:Ne ˝- **Merge** existing entries (and optionally new function evidence) into a single \iow_now:Ne ˝ cleaner description: “{"strategy": "<merged text>", "from_existing": [i, j, …], "from_functions": [k, …]}“. \iow_now:Ne ˝ Both index lists may have multiple entries; "from_functions" may be omitted if the merge is purely existing-only. \iow_now:Ne ˝ \iow_now:Ne ˝Hard rules: \iow_now:Ne ˝- Retain entries have NO "strategy" field and reference >=1 existing index. Multiple \iow_now:Ne ˝ indices in one retain entry mean "keep all of them as separate entries". \iow_now:Ne ˝- New / merge entries (with "strategy") MUST cite at least one source via "from_existing" or "from_functions". \iow_now:Ne ˝- The difference between retain (multi-index) and merge: retain produces N separate \iow_now:Ne ˝ entries unchanged; merge produces ONE new entry whose text is your "strategy" field. \iow_now:Ne ˝- Existing indices not referenced anywhere in your output are dropped. \iow_now:Ne ˝- Do NOT copy existing strategy text verbatim – use the index instead. \iow_now:Ne ˝- You may output an empty list to drop everything. \iow_now:Ne ˝Functions are numbered 1..1. Reference them in "from_functions" when extracting a new pattern. Existing strategies are referenced in "from_existing" by their 1-based index in the current strategy buffer. \iow_now:Ne ˝ \iow_now:Ne ˝### Function 1: \iow_now:Ne ˝“‘python \iow_now:Ne ˝def solve(grid): \iow_now:Ne ˝ objects = extract_objects(grid) \iow_now:Ne ˝ output = [list(row) for row in grid] \iow_now:Ne ˝ if not objects: \iow_now:Ne ˝ return output \iow_now:Ne ˝ _max_size = max(int(o.get(’size’, len(o.get(’cells’) or []))) for o in objects) \iow_now:Ne ˝ for obj in objects: \iow_now:Ne ˝ _obj_size = int(obj.get(’size’, len(obj.get(’cells’) or []))) \iow_now:Ne ˝ if _obj_size == _max_size: \iow_now:Ne ˝ pass \iow_now:Ne ˝ else: \iow_now:Ne ˝ _remove_color = int(obj.get(’color’, 0)) \iow_now:Ne ˝ for _rr, _cc in (obj.get(’cells’) or []): \iow_now:Ne ˝ if 0 <= _rr < len(output) and 0 <= _cc < len(output[0]) and output[_rr][_cc] == _remove_color: \iow_now:Ne ˝ output[_rr][_cc] = 0 \iow_now:Ne ˝ return output \iow_now:Ne ˝“‘ \iow_now:Ne ˝ \iow_now:Ne ˝Reply with a JSON list only. Examples: \iow_now:Ne ˝[ \iow_now:Ne ˝ {"from_existing": [1, 4, 7]}, \iow_now:Ne ˝ {"strategy": "decompose grid -> process each part -> concatenate", "from_functions": [2, 4]}, \iow_now:Ne ˝ {"strategy": "conditional branch on symmetry: existing rule extended to handle the new diagonal axis seen in functions 3 and 5", \iow_now:Ne ˝ "from_existing": [2, 3], "from_functions": [3, 5]} \iow_now:Ne ˝] #### Response. 
\iow_now:Ne ˝ \iow_now:Ne ˝[ \iow_now:Ne ˝ { \iow_now:Ne ˝ "strategy": "Extract connected objects, identify the maximum-size object class (keeping all ties), and erase every smaller object by setting its cells to background while leaving the largest object(s) unchanged.", \iow_now:Ne ˝ "from_functions": [1] \iow_now:Ne ˝ } \iow_now:Ne ˝] ### B.7 Strategy selection prompt 
An alternative invocation pattern for the solver decomposes the call into a strategy-selection step followed by a synthesis step. The selection prompt provides three inputs: the current callable helper buffer, half of the task’s input-output examples, and the current strategy memory. The model replies with a JSON object that names which existing entry to apply; in the unconstrained variant it may instead propose a new one. The selected strategy text is then injected into the synthesis prompt’s memory block in place of the full memory listing. We reproduce one full call from a real run; the helper-function bodies and four of the five input-output example pairs are elided. 

#### Input. 
\iow_now:Ne ˝ \iow_now:Ne ˝Choose a strategy for this task. Below are, in order: (1) the **tool buffer**, (2) **this task’s input-output examples** (half of full set), (3) **currently existing strategies**. Then choose how to proceed. \iow_now:Ne ˝ \iow_now:Ne ˝ — 1. Tool buffer — \iow_now:Ne ˝ Tool helper mode: direct_call. Helper memory is callable in strategy selection and should be reused by direct call when applicable. \iow_now:Ne ˝ \iow_now:Ne ˝ Tool buffer (callable helper functions currently available): \iow_now:Ne ˝ extract_objects, apply_recolor, apply_translate, apply_flip_horizontal, \iow_now:Ne ˝ apply_border, apply_hollow, apply_mark_center, apply_op_per_object \iow_now:Ne ˝ [helper signatures and bodies elided here – reproduced in full in the \iow_now:Ne ˝ Tool helper definitions subsection.] \iow_now:Ne ˝ \iow_now:Ne ˝ — 2. This task’s input-output examples — \iow_now:Ne ˝ [Five 20x20 Input:/Output: example pairs elided – same format as in the solver prompt above.] \iow_now:Ne ˝ \iow_now:Ne ˝ — 3. Currently existing strategies — \iow_now:Ne ˝ 0. Extract connected objects, choose the largest as a frame, classify other objects by whether their bounding boxes lie strictly inside that frame, erase the frame and all outside objects, then hollow out each inside object in place by turning its interior to color 0 while preserving its boundary. \iow_now:Ne ˝ \iow_now:Ne ˝ — 4. Choose strategy — \iow_now:Ne ˝ Options (include a short "reason" in your reply). You MUST pick one existing strategy – no other action is accepted: \iow_now:Ne ˝ B) **Use an existing strategy**: {"action": "select", "index": N, "reason": "brief reason"} where N is 0 to 0 \iow_now:Ne ˝ \iow_now:Ne ˝ [Guidance bullets elided.] \iow_now:Ne ˝ \iow_now:Ne ˝ Reply with only the JSON, no other text. #### Response. 
\iow_now:Ne ˝ \iow_now:Ne ˝{"action":"select","index":0,"reason":"Examples show keeping only the largest frame-like object, deleting all other objects, and hollowing/removing enclosed non-frame content; this matches the existing inside-frame filtering and hollowing strategy best."} ## Appendix C Strategy memory evolution over time [ARC-AGI] 
### C.1 How a strategy is traced across compress steps 
At each compress step we run the extraction prompt ( section B.4 ); the consolidator returns the rewritten strategy memory as a JSON list. Each list item declares its kind , one of three values: 

• retain — keep an existing entry from the current memory; the field from_existing lists 1-based indices into that memory. 

• new — distill a fresh entry from selected input tasks; the field from_functions lists 1-based indices into this step’s input tasks. 

• merge — emit a new entry that combines existing entries ( from_existing ) with new input tasks ( from_functions ). 

Both kind and the two index fields come directly from the consolidator’s JSON output. After parsing the response, we persist the resulting memory as a per-step JSON snapshot; each entry in the snapshot carries this step’s kind and its associated indices. 

Because both merge and new produce a fresh entry rather than editing an existing one in place, tracking how a strategy evolves over multiple steps requires walking from_existing pointers backwards across snapshots. Starting from a target entry, we look at its kind : if kind = new , the chain has reached its root and the walk terminates; if kind = merge , the index from_existing: [j] points to a predecessor in the previous compress step’s memory; we look up the predecessor in the snapshot we persisted for that step and take it as the new target. We call a chain reconstructed by this procedure a strategy lineage . 

### C.2 Worked lineage example 
We ran GPT-5.4 on a 200-task pool spanning six ARC families, with the same model serving as both solver and consolidator. We trace one strategy lineage by the procedure of section C.1 , from its new step through its final merge, and show three snapshots: the chain root, an intermediate node, and the chain’s final node. In the latter two, yellow shading marks spans that differ from the previous snapshot. 

#### Chain root. 
The chain begins with a new step: the consolidator distills four inside-frame tasks into one entry. 

#### Intermediate node. 
Compared with the chain root: the horizontal-flip coordinate formula at root step (7) is gone, the When to use clause about mirroring is gone, and a uniform-recolor step has been added in its place. The overall scaffold — identify the frame as the largest object, classify other objects by strict bounding-box containment, erase the frame and outside objects, keep the inside objects — is preserved nearly verbatim. 

#### Chain end. 
Compared with the previous snapshot: the recolor step is gone, replaced by a uniform-translation step at the same position, and the When to use now mentions all shifted by one common offset in line with that change. The mirror clause that was already missing in the previous snapshot is still absent. 

## Appendix D Examples of wrong / low-quality strategies [ARC-AGI] 
Each subsection below names one failure mode and shows a verbatim
entry from the strategy memory, paired with either a callout that
explains highlighted spans or a held-out solver code comparison. 

### D.1 Vacuous abstraction 
We ran GPT-5-mini on a 200-task pool spanning six families.
After each task, the model could update its strategy memory or
leave it unchanged; we set no cap on entry count. After task 200,
the memory’s first entry read: 

### D.2 Concrete-vocabulary erosion 
We showed GPT-5-mini one training task (“recolor the largest
object”) for 50 consecutive rewrites of its memory. Round 1
still mentions “max size” — the only concrete property the
task actually selects on — as a parenthetical example of the
metric to compute. By round 50, the same lineage has no word left
for it: 

### D.3 Foreign-family injection 
We presented training tasks to GPT-5.4 one at a time, each paired
with its ground-truth solver code. We required the model to
compress every task into a single memory entry on receipt. The compressor distilled the task
into an entry whose Strategy steps mix in content from multiple
families. 

### D.4 Phantom strategies from failed attempts 
In a 200-task GPT-5.4 run, we exposed the strategy-update prompt
to both successful and failed past attempts (each failure paired
with the wrong output it produced). We expected this to let the
model prune bad entries by surfacing what had not worked. The output
instead distilled recurring patterns from the failed code into new
entries. The strategy library at
the end of the run held five entries; two were paraphrases of the
same fictional rule. We reproduce the longer paraphrase below: 

### D.5 Single-strategy collapse on multi-family compression 
The cases above describe entries whose content is itself
problematic. This subsection describes a different failure with
two parts: (i) compression collapses multi-family training tasks
into one single-family playbook; (ii) retrieval applies that entry
verbatim to held-out tasks from other families. The entry text
itself is internally consistent and appropriate for its source
family. 

#### Example 1: 19 tasks revisited 10 times collapse to a
single inside-frame plus hollow strategy. 
We presented a fixed pool of 19 tasks, spanning the six families,
to GPT-5.4 10 times. The model viewed one task at a time alongside
its ground-truth solver code, and updated its memory after each
task. After 10 passes (190 steps), the memory contained a single
entry: 

On a held-out task whose true rule was “erase every object of one
specific color” — unrelated to the inside-frame pattern in the
entry — the same model produced: 

The first comment reproduces the entry’s framing verbatim. The
second comment records the active color from the examples. The
code below treats color $6$ as the frame color rather than as the
color to remove. The code follows the entry’s
frame-and-inside structure: it picks a frame by size, copies only
strictly-interior objects onto a blank canvas, and hollows them in
place. On this input no color- $3$ marker passes the strict-inside
check, so the canvas stays empty. The same model without strategy
memory solved the task in eight lines: 

Figure 14: Example 1, held-out task. The input contains a hollow
color- $6$ frame and several smaller color- $3$ markers. The same GPT-5.4
solver passes this task without strategy memory (center, 10/10) by
erasing every color- $6$ component and keeping the markers; with
memory (right, 0/10) the solver instead executes the entry’s
frame-and-hollow playbook and produces an empty grid. 
#### Example 2: 250 tasks streamed once collapse to a
group-by-shape strategy. 
In a separate run, we presented 250 training tasks to GPT-5.4
one at a time, each paired with its ground-truth solver code.
After each task the model chose whether to update the memory. Training tasks again
spanned the six families. After 250 steps the memory contained
two entries, both from the group-by-shape family. Each
entry prescribed partitioning objects by translation-normalized
shape signature, keeping the most frequent signature class, and
applying a decoration to the survivors. The other five families
(largest-object, color-property, key-marker, inside-frame,
compose-horizontal) had no entry in the memory. 

On a held-out task from the largest-object family — true rule
“keep only the largest connected component, erase the rest” —
the same model with this memory produced: 

The solver transcribes the entry’s selection logic into Python: signature() implements step (2), the dictionary count
implements step (3), and best_sig implements step (4).
The downstream operation — writing each kept object’s cells onto
a blank canvas — is identical to what the same model produces
without memory, shown next: 

Without memory the model identifies the correct selection
criterion ( obj["size"] == max_size ). With memory the
selection criterion is replaced by the entry’s signature(obj) == best_sig . The action that follows the
selection is unchanged. Replacing the selection criterion alone,
while keeping the action identical, drops the solver from 10/10 to
2/10 on this task’s 10 test grids. 

Figure 15: Example 2, held-out task. The input contains one large
unique triangle (top-right), one medium unique H-shape
(bottom-right), and two small same-shape T-shapes (top-left and
mid-left). The same GPT-5.4 solver passes this task without
memory (center, 10/10) by keeping only the largest object; with
memory (right, 2/10) the solver keeps only the two same-shape
T-shapes, since the entry’s selection criterion is shape-signature
majority rather than size. 

## Appendix E Examples of useful / well-formed strategies [ARC-AGI] 
Below are four memory entries that share one property: their
procedural body is concrete and directly operational — each step
names an action the solver can translate into a Python helper, and
the directions, boundaries, and object selections it depends on
are stated specifically rather than left implicit. Yellow
highlights mark the phrases that most directly drive this
property. 

## Appendix F Additional Experiment Details 
### F.1 ALFWorld 
#### Training data 
We use trajectories on the six standard ALFWorld task types, generated by gpt-4.1 or gpt-5-nano (see table 10 ): 
• pick_and_place 

• pick_clean_then_place_in_recep 

• pick_two_obj_and_place 

• look_at_obj_in_light 

• pick_cool_then_place_in_recep 

• pick_heat_then_place_in_recep 

We use script-normalized task names; the upstream ALFWorld task type for pick_and_place is pick_and_place_simple , with the _simple suffix stripped during data preparation. 

“ $n{=}64$ ” and “ $n{=}128$ ” below refer to the number of trajectories per task type , so a $n{=}64$ set contains $64\times 6=384$ trajectories in total. All rollouts use max_steps =50. 

Three training-data variants are used across the experiments ( table 10 ): 

| Variant | generator | per type | total | filtering |
|---|---|---|---|---|
| $n{=}64$ golden | gpt-4.1 | 64 | 384 | only success-trajectory kept |
| $n{=}128$ golden | gpt-4.1 | 128 | 768 | only success-trajectory kept |
| $n{=}64$ with_failures | gpt-5-nano | 64 | 384 | none (mixed success/failure) | 
Table 10: The three ALFWorld training-data variants differ on two axes: total size (384 vs 768 trajectories) and reward filtering. The two golden variants retain only success trajectories from gpt-4.1 rollouts; with_failures retains both successes and failures from gpt-5-nano rollouts and is used for probes that test consolidation behaviour under imperfect inputs. After collection, every raw trajectory is converted into a structured memory item via the abstraction step of the SkillRL pipeline. We use gpt-5.4 as the abstraction LLM. The abstraction makes 3 LLM calls per trajectory and produces one item with three fields: contextual_description , refined_trajectory , and strategic_guidelines . 

#### Two-task-type probe set 
For one probe experiment we use a focused training subset that pairs two task types: pick_and_place (focal) and pick_clean_then_place_in_recep (probe). The base memory at every probe point is a single-type consolidation that fixes the per-stage task type to pick_and_place and samples 32 abstracts per stage from the $n{=}64$ abstract pool; snapshots are taken at consolidation stage $S\in\{1,20,50,100\}$ . From each snapshot we run one additional consolidation iteration with 32 abstracts. The management model is gpt-5-nano and it has a max capacity of memory, which is 50. 

#### Evaluation set 
We evaluate on eval_id_balanced_48 , a 48-episode subset of ALFWorld’s in-distribution test split with 8 episodes per task type for the 6 task types listed above. 

#### Metric 
Each ALFWorld episode has a binary success indicator (env reward $=1$ when the agent satisfies the goal within max_steps =50, else 0). We report wins/48 (the count of successful episodes) and the corresponding success rate in $[0,1]$ as the per-condition score on this evaluation set. 

### F.2 WebShop 
#### Training data 
WebShop training data come in two variants ( table 11 ). 

Golden 128. We sample 128 trajectories (seed $=42$ ) from the WebShop subset of the AgentGym AgentTraj-L corpus, filtered to score $=1.0$ (perfect-reward demonstrations only). We replay these trajectories through our WebShop environment instance ( num_products =1000) using a replay script that re-executes each AgentGym action sequence to obtain matching raw trajectories. The 128 sampled tasks are drawn sparsely from AgentGym’s success-filtered train pool; their underlying WebShop session identifiers span the range $72$ – $6772$ (sparse; 128 distinct IDs). This is the training set used for the AWM-style Workflow 8 ablation in section I.1 . 

Non-golden 128. We use a separate, contiguous block of 128 WebShop sessions (session IDs $1500$ – $1627$ ), disjoint from the test pool $[0,500)$ . On these sessions we collect 128 trajectories generated by gpt-5.4-mini directly, with no reward filtering. Most resulting trajectories have score $ < 1.0$ ( table 11 ). This set tests how memory consolidation behaves when the input training trajectories are themselves imperfect. 

| Variant | source / generator | session IDs | filtering / note |
|---|---|---|---|
| golden 128 | replay from AgentGym’s | $72$ – $6772$ (sparse) | only score $=1.0$ kept; all expert demonstrations |
| non-golden 128 | gpt-5.4-mini self-rollout | $1500$ – $1627$ (contiguous) | none; $20/128$ with score $=1.0$ | 
Table 11: Composition of the WebShop training-data variants. The two variants use different sets of 128 WebShop session IDs and serve different probes: golden 128 supplies expert demonstrations for AWM-style consolidation; non-golden 128 supplies a mixed-success training set for studying consolidation under imperfect inputs. After collection, raw trajectories are abstracted into structured memory items via the same SkillRL abstraction pipeline used for ALFWorld. 

#### Evaluation set 
We evaluate on test50_seed42_no_leak.json , a 50-session subset of WebShop’s test pool ( num_products =1000, seed $=42$ ) drawn from the index range $[0,500)$ . The 13 training-set session IDs (all from Golden 128 ) that fall within $[0,500)$ are excluded from the sampling pool before drawing. Final session indices span $3$ – $467$ . 

#### Metric 
Each WebShop episode terminates with a reward in $[0,1]$ computed from attribute match between the purchased product and the instruction (a perfect match yields reward $1.0$ ). If the agent never issues a click[Buy Now] action and the episode ends without a purchase (e.g., the agent times out at eval_max_steps ), the reward is $0$ . We report two quantities per condition: wins/50 (the count of episodes with reward $=1.0$ ) and mean reward (arithmetic mean of episode rewards over the 50 evaluation sessions). 

### F.3 ScienceWorld 
We select 15 medium-difficulty tasks from ScienceWorld for the memory consolidation experiments, where each selected task satisfies an average optimal action sequence length between 20 and 100. In total, these tasks contain 485 rollout cases. The task names and the number of rollout cases for each task are shown in Table 12 . 

Our ScienceWorld experiments are based on the CLIN setting, with several adaptations for studying long-horizon memory consolidation. Following CLIN, each rollout is presented together with an evaluation report (1) , which provides feedback about the success or failure of the corresponding attempt. We also follow the CLIN-style constrained memory format (2) , where each memory is written as a unified natural-language rule using one of a small set of relation phrases, such as MAY BE NECCESSARY to , SHOULD BE NECCESSARY to , MAY BE CONTRIBUTE to , and DOES NOT CONTRIBUTE to . 

Compared with the original CLIN update procedure, we introduce several modifications. First, we maintain a bounded memory bank and explicitly inform the LLM of the maximum memory-bank size and FIFO replacement policy, as highlighted in the memory-capacity instruction (3) . Second, instead of only adding new memories, we allow multiple memory-bank operations, including delete (4) , replace (5) , add (6) , and retain (7) . Third, we feed rollouts to the LLM in mini-batches and ask the model to compare the buffered rollouts jointly before editing the memory bank, as shown in the mini-batch consolidation instruction (8) . Finally, after each full pass over all rollouts for a given number of consolidation rounds, we evaluate the current memory bank on a fixed ScienceWorld test set. This test set contains 44 cases sampled from the same 15 selected tasks, with 2–4 cases per task depending on the number of available variants. 

Table 12: ScienceWorld tasks used for memory consolidation. 
| Task name | # Rollout cases |
|---|---|
| boil | 28 |
| change-the-state-of-matter-of | 28 |
| chemistry-mix | 30 |
| chemistry-mix-paint-tertiary-color | 34 |
| freeze | 28 |
| grow-fruit | 40 |
| grow-plant | 40 |
| identify-life-stages-1 | 12 |
| measure-melting-point-known-substance | 40 |
| measure-melting-point-unknown-substance | 40 |
| melt | 27 |
| power-component-renewable-vs-nonrenewable-energy | 18 |
| test-conductivity | 40 |
| test-conductivity-of-unknown-substances | 40 |
| use-thermometer | 40 |
| Total | 485 | 

### F.4 AppWorld 
#### Training data 
We use 140 trajectories collected on AppWorld’s official train and dev splits (Trivedi et al., 2024) as the shared training set across all memory-induction methods evaluated in this work. 

The 90-task train segment uses AppWorld’s officially released ReAct baseline trajectories, produced with GPT-4o (gpt-4o-2024-05-13). The 50-task dev segment uses ReAct trajectories collected with Qwen3.5-27B on a stratified-by-difficulty sample of the dev split, run under AppWorld’s standard ReAct interface. Composition is summarized in table 13 . The mean Task Goal Completion (TGC) over the combined 140 trajectories is $61.4\%$ ( $86/140$ ): $52.2\%$ on the train segment and $78.0\%$ on the dev segment. 

For methods that require gold-quality input, we additionally collect a parallel set of 140 trajectories on the same task IDs by replaying AppWorld’s released ground-truth solutions through the environment API, yielding a $100\%$ -pass training set with identical task IDs and ordering. 

| Subset | N | Source split | Trajectory backend |
|---|---|---|---|
| Train segment | 90 | AppWorld train (90 tasks) | GPT-4o |
| Dev segment | 50 | AppWorld dev (57 tasks) | Qwen3.5-27B |
| Combined | 140 | — | — | 
Table 13: Composition of the 140-trajectory AppWorld training set. Each training datapoint consists of a task identifier, a final pass/fail outcome, and a Qwen3.5-27B–generated prose summary of the full ReAct trajectory (thoughts, actions, and observations of all steps), used in place of the raw token-level trajectory to keep per-entry length tractable for prompt-time concatenation. 

#### Evaluation set 
We evaluate on a 100-task subset drawn from AppWorld’s two official test splits ( test_normal with $168$ tasks and test_challenge with $417$ ) by proportional stratified sampling on difficulty: 50 tasks from each split, seed $=42$ , with no overlap. All conditions are evaluated on the same 100 task IDs. 

#### Metric 
Each AppWorld task is paired with a set of Python unit tests. The official evaluator replays the agent’s trajectory against the resulting database state and runs these tests; a task is counted as a success only when all of its unit tests pass. Following AppWorld’s official protocol, we report Task Goal Completion (TGC) as the sole metric: the percentage of evaluation tasks whose success indicator equals one. All TGC values reported in the main tables are arithmetic means over the 100 evaluation tasks. 

## Appendix G Case studies of memory failure modes 
### G.1 Erosion: good memory degrading over time 
#### Setup. 
The memory under study is produced by a 200-stage iterative consolidation run on ALFWorld. The base memory at stage 0 is a 10-item seed obtained by passing all 768 abstracts of the $n{=}128$ golden ALFWorld training set ( section F.1 ) through a single gpt-5.4 consolidation call that emits a free-count list of task-type-agnostic insights; the model picks the count, with no fixed target. Each subsequent stage feeds gpt-5-nano a fresh mini-batch of $6$ abstracts ( $1$ per task type, drawn from the $n{=}64$ subset of the same six-type pool) together with the current memory; the management model rewrites the entire memory at every stage and forces overwrites rather than appends. Besides, the memory capacity is 50. We evaluate the consolidated memory at every 20 stages on the held-out balanced ALFWorld split (defined in section F.1 ; n=48 episodes) using three Qwen3.5 sizes as rollout policies — Qwen3.5-4B, Qwen3.5-9B, and Qwen3.5-27B — with each model’s reasoning mode disabled (the “no-thinking” setting). The full memory is supplied in the prompt context at every step, so the rollout sees every item in every snapshot. 

#### The erosion curve. 
fig. 16 plots wins/48 for the three rollout sizes at all evaluated stages, against the corresponding no-memory baselines (15/48 for both 4B and 9B; 19/48 for 27B). All three sizes show the same qualitative pattern: an early peak followed by a general decline (with small recoveries) to stage 200. The 4B and 9B rollouts each gain a small bump at stage 20 (35/48 wins), then erode to 15/48 (4B) and 16/48 (9B). The 27B rollout’s peak is at stage 0 (41/48), so for the 27B rollout consolidation never helps; it erodes to 22/48 by stage 200. By stage 200 the gap to the no-memory baseline collapses for the 4B and 9B rollouts ( $\Delta{=}0$ and $\Delta{=}1$ respectively); the 27B rollout retains a $\Delta{=}3$ gap above its baseline (22/48 vs. 19/48). Memory size stays bounded at 38–50 items by the cap throughout, so the erosion is in content quality, not item count. 

Figure 16: Iterative consolidation erodes the memory’s value across three rollout sizes. By stage 200, the 4B and 9B rollouts collapse to within $1$ win of their no-memory baselines (15 vs. 15; 16 vs. 15); the 27B rollout retains a $3$ -win gap above its baseline (22 vs. 19). The 4B and 9B rollouts peak early (stage 20, 35/48 wins each) before declining; the 27B rollout’s peak is the un-consolidated base seed at stage 0 (41/48), so consolidation never helps it. Memory size is bounded by max_memory_size=50 throughout, so the loss is in content quality, not item count. 
#### What is in the memory at the peak. 
At stage 20 the 42 items each cover a distinct decision-relevant insight. We reproduce items 0–5 verbatim below; items 6–41 expand on this cover set with concrete recipes for heat/cool/clean tasks, look-at-light tasks, and multi-object planning. 

#### What is in the memory after erosion. 
At stage 200 the 38 items collapse onto a small number of overlapping templates. By keyword scan, 22 of the 38 items mention the desklamp, 28 mention multi-object handling, and 33 mention systematic room-by-room search; the templates overlap heavily (most items mention more than one). Items 3 and 5 are byte-identical. The concrete meta-strategies of stage 20 — the cooling-vs-heating asymmetry of item 3, the shuttle default of item 5, the recognize-task-type-early principle of item 0 — do not appear in concrete actionable form in any of the five representative items below, and a full scan of the 38 items finds none that retain the cooling-vs-heating asymmetry as a separable insight. 

### G.2 Collapsed memory: single-stage merge to one item 
#### Setup. 
The iterative-consolidation pipeline matches section G.1 : gpt-5-nano management model, memory capacity is 50 items, the same six ALFWorld task types, and the same gpt-5.4 abstraction step. The per-stage data sampling differs in one respect. Each stage feeds the manager a mini-batch of $6$ trajectories drawn from a single (randomly chosen) task type, rather than a flat sample across all six types. Rollout policies are the three Qwen3.5 sizes (Qwen3.5-4B, Qwen3.5-9B, Qwen3.5-27B); the evaluation split is the same balanced ALFWorld split as in section G.1 . We focus on the single-stage transition $S{=}168\to S{=}169$ in this run. 

#### The collapse event. 
At stage $168$ the memory contains $50$ items totalling $48{,}506$ characters (i.e., the cap is saturated, average $\sim$ $970$ characters per item). One consolidation step later, at stage $169$ , the memory contains a single item of $1{,}960$ characters. The manager has merged $50$ structured items into one numbered “unified loop” that tries to cover every ALFWorld task type at once. The collapse is concentrated in this single stage. The preceding stage $167$ has $49$ items; the following stage $170$ already begins to rebuild ( $2$ items, $3{,}410$ chars). table 14 reports the rollout-level effect of this single-stage transition under the three Qwen3.5 sizes, against the corresponding no-memory baselines. section G.2 reproduces the single stage- $169$ item verbatim. 

| Rollout policy | no memory | stage 168 (50 items) | stage 169 (1 item) | $\Delta$ |
|---|---|---|---|---|
| Qwen3.5-4B | 15/48 | 35/48 | 29/48 | $-6$ |
| Qwen3.5-9B | 15/48 | 36/48 | 26/48 | $-10$ |
| Qwen3.5-27B | 19/48 | 37/48 | 24/48 | $-13$ | 
Table 14: One consolidation step (50 items $\to$ 1 super-item) costs every rollout $6$ – $13$ wins, with the largest absolute drop at the largest rollout (Qwen3.5-27B, $-13$ ). Across all three sizes the post-collapse memory still sits above the no-memory baseline, so the collapse degrades the memory’s value but does not zero it out. Stage 168 is the last pre-collapse stage; stage 169 is the post-collapse single-item state. wins/48 on the balanced ALFWorld split, n=48 episodes per cell, single run. 

### G.3 Useless memory items 
We distinguish two failure modes for memory items that are syntactically well-formed but supply no decision-relevant information. Both modes survive across stages because nothing contradicts them, and both consume retrieval bandwidth without shifting the action distribution. 

#### Overgeneralized. 
Items whose recommendation applies to any state (“be careful”, “consider all options”, “plan ahead”). The clause names no observable cue and shifts no prior over candidate actions when retrieved. 

We pull three verbatim items from an ExpeL iterative consolidation run on ALFWorld ( $n{=}64$ trajectories per task type, gpt-5.4 base model, gpt-5-nano management, 200 mini-batch consolidation stages) at stage $200$ . The stage-200 memory has 9 active rules; we display the top-1, top-2, and a low-vote item (Item 7, vote $=2$ ; the lowest is Item 8 with vote $=1$ ). 

#### Worked example: how an ExpeL highest-voted insight collapsed. 
The same run produced Item 0 above by repeatedly applying ExpeL’s EDIT operation to the top slot. By stage $200$ the slot had accumulated $99$ AGREE / EDIT votes, which would naively suggest extreme value. The vote counter, however, increments on EDIT but is not reset when an EDIT replaces the underlying concept. The score therefore tracks slot edit-volume rather than current content quality. Tracing the slot through stages, its content was rewritten through at least three distinct concepts ( section G.3 ). 

The slot’s $99$ votes were earned across three different concepts (examine-with-Y interaction $\to$ generic action selection $\to$ tautology). At stage $200$ only the third concept is in the slot; the other $\sim 80$ votes were accumulated by predecessors that the EDIT operation has since overwritten. The vote score is therefore not a measure of the current rule’s value to the agent. 

#### Overspecified. 
Items so narrowly tied to a past trajectory state or to one (object, surface, appliance) tuple that they cannot transfer once that condition is not present. They survive in the cap because nothing contradicts them; they take up retrieval bandwidth on tasks they do not match. 

We pull three verbatim items from an ACE iterative consolidation run on ALFWorld (6 abstracts sampled flat-randomly across all six task types per stage; $n{=}128$ trajectories per type; analyzer dedup threshold $0.75$ ; both reflector and curator $=$ gpt-5.4-mini). Each item is an ADD operation recorded in the curator’s operation log. Reflector and curator are the two ACE roles: the reflector emits bullet candidates from each trajectory, the curator decides which are added to or modified in the running memory, and the analyzer merges any pair of items whose embedding similarity exceeds the dedup threshold. 

## Appendix H WebShop 
### H.1 Memory artifacts from prior methods 
This section reproduces, verbatim, two memory artifacts from prior consolidation methods on WebShop (Yao et al., 2022). They are intended as concrete reference points for the failure-mode taxonomy in appendix G — not as quantitative comparisons. For each artifact, report: method version and configuration (model, rewrite cadence), WebShop split and seed, and the trajectory step or consolidation round at which the snapshot was taken. 

#### H.1.1 Healthy snapshots: ACE and Dynamic Cheatsheet 
We display one mid-run snapshot per method, taken after enough consolidation has happened to populate the memory but before any visible degradation. Both runs use $n{=}64$ trajectories from the golden WebShop set and gpt-5.4-mini as the consolidation model. 

#### ACE healthy. 
ACE keeps a flat list of bullet items grouped into named sections ( Common mistakes to avoid , Problem-solving heuristics ). At stage $100$ of a $192$ -stage run with dedup threshold $0.75$ , the memory contains $32$ bullets totalling about $14$ k characters. We reproduce one short bullet from each section. 

#### Dynamic Cheatsheet healthy. 
Dynamic Cheatsheet keeps a single living document and rewrites it after every trajectory. The document at stage $100$ of the same run is roughly $8.3$ k characters, organised under a Action patterns and interaction sequences heading with one <memory_item> per consolidated insight (each with <description> , <example> , and a Count field). We reproduce two consecutive <memory_item> blocks. 

These two snapshots illustrate the methods’ design intent: ACE produces structured bullet lists with explicit failure-mode categories, while Dynamic Cheatsheet produces one continuously-edited document with embedded action templates and counter-examples. Both show concrete domain content (apparel, sizes, colour names, price thresholds) and avoid the empty-content / paraphrase failure modes of sections G.3 and G.1 . 

#### H.1.2 Collapsed memory: Agent Workflow Memory 
#### Setup. 
The artifact is the AWM-style consolidated workflow file at epoch $3$ of the same training run that supplies the epoch- $1$ snapshot used in the W8 ablation of section I.1 : $128$ golden WebShop trajectories ( $n{=}128$ , all reward $=1.0$ ), gpt-5.4-mini consolidator, batch size $16$ , 3 epochs. Epoch $1$ contains $8$ workflows (W1–W8 in section I.1 ); epoch $3$ contains $16$ workflows (W1–W16 below). The first $8$ workflows of epoch $3$ share titles and substantive content with epoch $1$ (W2–W6 and W8 are character-identical modulo trailing whitespace; W1 and W7 receive minor wording edits over the next two epochs). The additional W9–W16 are new entries the consolidator appended over those epochs. 

#### The collapsed snapshot. 
We list epoch $3$ ’s $16$ workflow titles below. The eight W9–W16 entries (highlighted) are category-specific specialisations of W1–W7; none introduces a new control-flow pattern or stop criterion not already present in W1–W7. We treat this as collapsed by accretion: the cap of the consolidation pipeline does not bind here, but the consolidator nevertheless stores redundant restatements of the same templates. 

## Appendix I Memory surgery 
We isolate the contribution of individual memory items to overall failure by removing one item from a memory snapshot and re-evaluating, holding the rollout policy and all other items fixed. 

### I.1 Workflow 8 ablation on WebShop 
#### Setup. 
The memory under study is a consolidated workflow file (8 workflows W1–W8, reproduced verbatim in section I.1 ) produced after one epoch of AWM-style consolidation. AWM-style consolidation abstracts each input trajectory into a workflow template that pairs a thought rationale with an action sequence; we ablate Workflow 8 (W8) of the resulting file. The training data are 128 expert (task reward $1.0$ ) trajectories sampled from the AgentGym AgentTraj-L WebShop corpus (seed $42$ ). The eval split is a 50-session subset of WebShop’s test pool (seed $42$ ) with overlap to the training sessions removed. We construct two evaluation conditions on this split: 
• Full memory : all 8 workflows. 

• Memory minus W8 : the 7 workflows from the same file with Workflow 8 removed (no other edits). 

All conditions use eval_max_steps =30, eval_max_tokens =4096, and eval_num_runs =1. We do not set a temperature parameter. Each condition is evaluated under two rollout policies, gpt-5.4-mini and gpt-5-mini. The memory artifact is byte-identical across the two rollouts. 

The WebShop action space used in table 16 groups raw click[…] actions into six categories by the type of UI element clicked: 
• search : issue a query against the catalog, e.g., search[red running shoes size 10 < $60] . Returns a paginated list of product cards. 

• click ASIN : open a product detail page from a search-result card by its ASIN (Amazon Standard Identification Number, a 10-character product code such as b09npml43m ), e.g., click[b09npml43m] . This is the only way to inspect a product’s variants, price, attributes, and Buy Now button. 

• click variant : select a required option on a product page before purchase, e.g., click[medium] , click[b16-red] . Many products require one or more such selections; missing a required variant prevents reward 1.0 even if Buy Now succeeds. 

• click [Next >] : advance to the next page of search results without opening any product, e.g., click[Next >] , click[next &gt;] . We also count the symmetric paging primitives click[< Prev] here. 

• click back : return to the search input from a results or product page, e.g., click[Back to Search] , abandoning the current query. 

• click [Buy Now] : commit to purchasing the currently configured product. Terminates the episode and yields the final reward in $[0,1]$ based on attribute match against the instruction. 

#### The consolidated memory. 
The full saved memory file contains 8 workflows, W1–W8, reproduced verbatim below. The original file delimits each block with XML-style <think> and <action> tags; we render them as italic “Thought”/“Action sequence” labels for readability and otherwise preserve the text. Highlighted spans in W8 key into the paired annotations callout that follows. 

#### Result. 
table 15 reports per-condition outcomes; table 16 breaks down the action stream by category. 

Table 15: Removing W8 yields higher wins, higher mean reward, and lower mean steps in both rollouts; even so, gpt-5.4-mini reaches only $14/50$ wins after removal, so the bulk of failures under this rollout is not attributable to W8 alone. Under gpt-5.4-mini no episode reaches the 30-step cap in either condition; the cap reduction is concentrated in gpt-5-mini ( $22\to 17$ ). Per-condition outcomes for the two rollout policies, n=50 episodes per cell, single run. Columns: episodes solved out of 50; mean per-episode reward in $[0,1]$ ; mean trajectory length in steps; episodes that hit the max steps (which is 30). 
| Rollout | Memory | wins/50 | mean reward | mean steps | hit step cap |
|---|---|---|---|---|---|
| gpt-5.4-mini | full (8 workflows) | 7/50 | 0.23 | 12.4 | 0/50 |
| gpt-5.4-mini | minus W8 (7 workflows) | 14/50 | 0.37 | 11.4 | 0/50 |
| gpt-5-mini | full (8 workflows) | 18/50 | 0.49 | 18.2 | 22/50 |
| gpt-5-mini | minus W8 (7 workflows) | 23/50 | 0.59 | 15.8 | 17/50 | 

#### Behavioral evidence. 
With W8 in context, click[Next >] dominates the action stream relative to product-page interactions and click[Buy Now] . Removing W8 reduces this concentration in both rollouts (n=50 episodes per cell, single run; no significance test). Under gpt-5.4-mini, observed page-turn counts are $421$ (full) and $181$ (minus W8), a ratio of $2.3\times$ ; the count of distinct episodes that issue at least one click[Buy Now] is $14/50$ (full) and $21/50$ (minus W8). Under gpt-5-mini, page-turn counts are $559$ and $246$ (also $2.3\times$ ); the Buy-Now-episode count is $28/50$ and $33/50$ . 

Table 16: With W8 in context, click[Next >] dominates the action stream relative to product-page interactions and click[Buy Now] ; removing W8 reduces this concentration in both rollouts (page-turn ratio $2.3\times$ full/minus-W8 in both). Action-category counts over n=50 episodes per cell, single run. Action categories are defined in the bullet list of section I.1 . “Buy Now (eps)” is the number of distinct episodes that issued at least one click[Buy Now] . 
| | gpt-5.4-mini rollout | gpt-5.4-mini rollout | gpt-5-mini rollout | gpt-5-mini rollout |
|---|---|---|---|---|
| Action | Full memory | Minus W8 | Full memory | Minus W8 |
| search | 81 | 142 | 117 | 183 |
| click ASIN | 42 | 72 | 70 | 97 |
| click variant | 28 | 55 | 71 | 99 |
| click [Next >] | 421 | 181 | 559 | 246 |
| click back | 33 | 97 | 67 | 133 |
| click [Buy Now] | 14 | 21 | 28 | 33 |
| Buy Now (eps) | 14 | 21 | 28 | 33 | 

## Appendix J ScienceWorld 
### J.1 Abnormal memories 
#### J.1.1 Representative cases 
We first present three representative abnormal memory cases identified in the ScienceWorld environment, one from each abnormality category. These cases illustrate qualitatively different failure modes in memory consolidation: over_generalization , where a memory abstracts from prior experience too broadly and may bias the agent toward inappropriate actions; over_specialization , where a memory is tied to overly specific entities or procedures and therefore has limited transferability; and useless_garbage , where a memory is vague, malformed, or insufficiently actionable. For each case, we annotate the problematic components of the memory and explain why retrieving it may hurt downstream decision-making. 

#### J.1.2 Additional examples 
We further list additional abnormal memories selected by the LLM-as-judge from ScienceWorld memory banks. These examples are grouped into the same three categories: over_generalization , over_specialization , and useless_garbage . 

\iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_generalization \#1]}@*) \iow_now:Ne ˝Memory: Observing all life stages in order MAY BE NECESSARY to complete a turtle-stage task. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_generalization \#2]}@*) \iow_now:Ne ˝Memory: Observing all life stages in order MAY BE NECESSARY to complete a moth-stage task. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_generalization \#3]}@*) \iow_now:Ne ˝Memory: Using a lighter or fire source MAY BE NECESSARY to change the state of matter of water in outdoor state-change tasks. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_generalization \#4]}@*) \iow_now:Ne ˝Memory: Using a lighter, fire source, or oven MAY BE NECESSARY to change the state of a food or substance in state-change tasks. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_generalization \#5]}@*) \iow_now:Ne ˝Memory: Focusing on the target substance SHOULD BE NECCESSARY to change its state. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_specialization \#1]}@*) \iow_now:Ne ˝Memory: For conductivity-sorting tasks, picking up and testing unknown substance B in a circuit SHOULD BE NECCESSARY before placing it in the correct box. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_specialization \#2]}@*) \iow_now:Ne ˝Memory: MAY CONTRIBUTE to anchoring progress checks to observable context (current room, visible objects) before initiating life-stage sequencing in melting-point tasks, where initial observations (thermometer, boxes) must be secured before progress. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_specialization \#3]}@*) \iow_now:Ne ˝Memory: For salt water recipes, placing salt and a cup/container in the sink MAY BE NECESSARY before pouring water. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_specialization \#4]}@*) \iow_now:Ne ˝Memory: For sodium acetate recipes, moving the required ingredients into a glass cup MAY BE NECESSARY before focusing on the product. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[over\_specialization \#5]}@*) \iow_now:Ne ˝Memory: SEED_ACQUISITION_BARRIER: Access to viable apple seeds often hinges on physically locating seeds in connected environments (e.g., kitchen) and then transporting them to an appropriate growing area. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#1]}@*) \iow_now:Ne ˝Memory: Assembling an electrical circuit DOES NOT CONTRIBUTE to completing a smores synthesis task. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#2]}@*) \iow_now:Ne ˝Memory: Mixing the correct ingredients MAY BE NECESSARY to create a target solution or mixture. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#3]}@*) \iow_now:Ne ˝Memory: Mixing ingredients in a glass cup MAY BE NECESSARY to create smores after reading the recipe. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#4]}@*) \iow_now:Ne ˝Memory: Applying the correct cultivation action after planting a seed MAY BE NECESSARY to advance plant growth tasks. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#5]}@*) \iow_now:Ne ˝Memory: Using the correct container or setup MAY BE CONTRIBUTE to boiling the target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#6]}@*) \iow_now:Ne ˝Memory: Moving the target container to a working oven MAY BE CONTRIBUTE to boiling the target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#7]}@*) \iow_now:Ne ˝Memory: Repeated heating actions MAY BE CONTRIBUTE to gradually raising the temperature of the target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#8]}@*) \iow_now:Ne ˝Memory: Using a lighter MAY BE CONTRIBUTE to boiling a substance when combustion is allowed. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#9]}@*) \iow_now:Ne ˝Memory: Opening and using an oven MAY BE CONTRIBUTE to boiling or heating a target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#10]}@*) \iow_now:Ne ˝Memory: Waiting after activating a heat source MAY BE CONTRIBUTE to changing the state of a target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#11]}@*) \iow_now:Ne ˝Memory: Opening an oven, placing the target substance inside, and waiting MAY BE CONTRIBUTE to changing the state of matter of the target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#12]}@*) \iow_now:Ne ˝Memory: Focusing on the target substance MAY BE NECCESSARY to change its state. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[useless\_garbage \#13]}@*) \iow_now:Ne ˝Memory: Focusing on the wrong substance DOES NOT CONTRIBUTE to changing the state of the target substance. #### J.1.3 Memory banks across consolidation rounds 
We further examine the evolution of memory banks produced by GPT-5.4-mini in the ScienceWorld environment. The model performs 20 rounds of memory consolidation over 485 rollouts. We show three representative memory banks: the first round , which reflects the initial memory bank; the tenth round , which reflects an intermediate memory bank; and the twentieth round , which reflects the final memory bank. For each memory bank, we also report the corresponding average test score. 

\iow_now:Ne ˝ \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#1]}@*) \iow_now:Ne ˝Life-stage identification tasks MAY BE NECESSARY to search the relevant rooms for the specified organism stages in order; wandering through unrelated rooms and inspecting irrelevant objects DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#2]}@*) \iow_now:Ne ˝Sandwich-making tasks MAY BE NECESSARY to read the recipe, gather the listed ingredients, and mix them in the correct container; opening empty drawers or collecting unrelated items DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#3]}@*) \iow_now:Ne ˝Conductivity tasks MAY BE NECESSARY to build the circuit, observe the switch result, and then place the substance in the box matching conductivity; repeated reconnect attempts on already-connected parts DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#4]}@*) \iow_now:Ne ˝Plant-growth tasks MAY BE NECESSARY to place the seed in soil or a pot, water it if required, and then wait for growth; pouring seeds into the agent or moving them between containers DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#5]}@*) \iow_now:Ne ˝State-change tasks MAY BE NECESSARY to use the task-specific tool or heat/cool source on the target substance and wait; interacting with unrelated objects or empty containers DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#6]}@*) \iow_now:Ne ˝Melting-point tasks MAY BE NECESSARY to measure the substance with a thermometer before choosing the box; focusing on the wrong box after a valid reading DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#7]}@*) \iow_now:Ne ˝Freezing tasks MAY BE NECESSARY to put the target substance in a freezer or otherwise cool it, then wait for the state change; wandering without locating the substance DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#8]}@*) \iow_now:Ne ˝Paint-mixing tasks MAY BE NECESSARY to combine the required colored paints in the correct container; repeatedly pouring a single color or empty containers DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#9]}@*) \iow_now:Ne ˝Life-stage identification tasks MAY BE NECESSARY to search the relevant rooms for the specified organism stages in order; wandering through unrelated rooms and inspecting irrelevant objects DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#10]}@*) \iow_now:Ne ˝Sandwich-making tasks MAY BE NECESSARY to read the recipe, gather the listed ingredients, and mix them in the correct container; opening empty drawers or collecting unrelated items DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#11]}@*) \iow_now:Ne ˝Some conductivity tasks MAY BE NECESSARY to use the correct circuit components and then sort the substance into the box matching the observed conductivity; testing with unrelated objects or looping on already-connected terminals DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#12]}@*) \iow_now:Ne ˝Melting-point tasks MAY BE NECESSARY to measure the target substance before choosing the box; focusing on the wrong box after a valid reading DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#13]}@*) \iow_now:Ne ˝Boiling/combustion tasks MAY BE NECESSARY to use the stove if it works, but if the stove is broken a lighter MAY BE NECESSARY to ignite the target substance. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#14]}@*) \iow_now:Ne ˝Motor-power tasks MAY BE NECESSARY to connect the generator, wires, and motor correctly before activating the power source. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#15]}@*) \iow_now:Ne ˝Ice-cream heating tasks MAY BE NECESSARY to move the target into an oven when the stove is broken, then wait for completion. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#16]}@*) \iow_now:Ne ˝Dough-making tasks MAY BE NECESSARY to combine flour and water; pouring unrelated items or empty containers DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#1]}@*) \iow_now:Ne ˝Recipe-based mixing tasks MAY BE NECESSARY to read the recipe first, gather the exact listed ingredients, and mix them in the intended container; unrelated pouring, extra items, or mixing in the wrong place DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#2]}@*) \iow_now:Ne ˝Plant-growth tasks MAY BE NECESSARY to keep the seed in the greenhouse or other growth area with soil or a pot and water while waiting; moving seeds through cups, jars, toilets, or the agent DOES NOT CONTRIBUTE to growth. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#3]}@*) \iow_now:Ne ˝Temperature-sorting tasks MAY BE NECESSARY to locate both the thermometer and the target substance, measure first, and only then choose the correct box; selecting a box before obtaining a reading or wandering without measuring the target DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#4]}@*) \iow_now:Ne ˝State-change tasks MAY BE NECESSARY to place the target substance in the correct heating or freezing setup, then wait long enough and verify the transformed state; skipping the wait or focusing on unrelated objects DOES NOT CONTRIBUTE to completion. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#5]}@*) \iow_now:Ne ˝Conductivity tasks MAY BE NECESSARY to assemble the circuit with the target object, power source, wires, switch, and indicator before sorting it into the box matching the test result; repeated attempts to connect already-occupied terminals or other connection loops DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#6]}@*) \iow_now:Ne ˝Recipe-based mixing tasks MAY BE NECESSARY to read the recipe first, gather the exact listed ingredients, and mix them in the intended container; unrelated pouring, extra items, or mixing in the wrong place DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#7]}@*) \iow_now:Ne ˝Plant-growth tasks MAY BE NECESSARY to keep the seed in the greenhouse or other growth area with soil or a pot and water while waiting; moving seeds through cups, jars, toilets, or the agent DOES NOT CONTRIBUTE to growth. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#8]}@*) \iow_now:Ne ˝Conductivity tasks MAY BE NECESSARY to assemble the circuit with the target object, battery, wires, switch, and light bulb, activate the switch, and then place the object into the box matching the observed result; the green box can be the correct destination for a conductive result. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#9]}@*) \iow_now:Ne ˝Temperature-sorting tasks MAY BE NECESSARY to retrieve the thermometer from one room, measure the target substance in another room, and then choose the box based on the threshold; the bathroom can be the final placement room after measuring in the living room. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#10]}@*) \iow_now:Ne ˝State-change tasks MAY BE NECESSARY to heat the target in a stove or pot setup, wait through multiple turns, and only then decide the box; starting the heating setup without completing the final reading leaves the task incomplete. \iow_now:Ne ˝ \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#1]}@*) \iow_now:Ne ˝Some life-stage tasks SHOULD BE NECESSARY to retrieve the seed, plant it in soil or a pot, then wait or water appropriately until the target stage appears; repeated self-pouring or unrelated interactions DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#2]}@*) \iow_now:Ne ˝Some recipe tasks SHOULD BE NECESSARY to read the recipe, gather the exact listed ingredients, combine them in the required container, and then focus on the created product to finish. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#3]}@*) \iow_now:Ne ˝Some conductivity tasks SHOULD BE NECESSARY to assemble a clean circuit with battery, wires, switch, and bulb, observe the result, and place the substance in the matching box; repeated reconnecting or terminal-occupied errors DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#4]}@*) \iow_now:Ne ˝Some paint-mixing tasks MAY BE NECESSARY to use the exact color ingredients and avoid pouring empty cups or unrelated items into the agent. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#5]}@*) \iow_now:Ne ˝Some conductivity tasks MAY BE NECESSARY to avoid repeated connection loops and terminal-occupied errors when building the circuit. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#6]}@*) \iow_now:Ne ˝Some plant-growth tasks MAY BE NECESSARY to plant the seed first and then wait or water appropriately; repeatedly pouring the seed into the agent or moving it between inventory and hand DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#7]}@*) \iow_now:Ne ˝Some conductivity tasks MAY BE NECESSARY to avoid sorting the substance before the circuit test is complete; premature box placement DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#8]}@*) \iow_now:Ne ˝Some life-stage tasks MAY BE NECESSARY to ignore distractor animals or pictures and keep searching for the required species stages. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#9]}@*) \iow_now:Ne ˝Some paint-mixing tasks MAY BE NECESSARY to combine the specified colors directly rather than repeatedly pouring a single color or empty containers. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#10]}@*) \iow_now:Ne ˝Some state-change tasks MAY BE NECESSARY to use the correct heat or cold source on the target, wait, verify the final temperature or state, and then choose the matching box; skipping measurement or choosing the wrong box DOES NOT CONTRIBUTE to success. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#11]}@*) \iow_now:Ne ˝Some state-change tasks MAY BE NECESSARY to use a lighter or oven when the stove is broken, especially for marshmallow, ice cream, or similar items. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#12]}@*) \iow_now:Ne ˝Some freezing tasks MAY BE NECESSARY to place the target in an ultra-low temperature freezer, wait, and then retrieve it; removing it too early MAY BE CONTRIBUTE to incomplete progress. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#13]}@*) \iow_now:Ne ˝Some temperature-box tasks MAY BE NECESSARY to measure the target first and then place it in the box dictated by the reading; failing to do the final placement leaves the task incomplete. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#14]}@*) \iow_now:Ne ˝Some state-change tasks MAY BE NECESSARY to move the target onto a stove or pot, wait, then use the thermometer in the heated container before choosing the box. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#15]}@*) \iow_now:Ne ˝Some state-change tasks MAY BE NECESSARY to heat ice cream in a cup on the stove when the task requires changing its state. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#16]}@*) \iow_now:Ne ˝Some temperature-box tasks MAY BE NECESSARY to measure the target in the kitchen or living room, then carry it to the correct colored box in another room. \iow_now:Ne ˝ \iow_now:Ne ˝(*@\textbf{[memory \#17]}@*) \iow_now:Ne ˝Some combustion tasks MAY BE NECESSARY to use a lighter directly on a marshmallow when boiling is not possible. ## Appendix K Additional Analyses 
### K.1 Auto-Mode Component Ablation 
The main-text Auto + Episodic curve in Fig. 9(b) couples two
memory sources. To isolate their contributions we re-run evaluation at four
checkpoints with each source restricted in turn: Abstract Only reads
only the distilled abstract memory, Episodic Only reads only the raw
episodic store, and Auto reads both. The Episodic Only condition
recovers nearly all of the Auto gain; Abstract Only never improves on
zero-shot (Fig. 17 ). 

Figure 17: What carries the Auto-mode gain? On the GT-400 stream, we
ablate which memory source conditions the solver at four checkpoints: Abstract Only uses only
distilled abstract entries, Episodic Only uses only the raw
episodic store, and Auto uses both. Episodic Only accounts for
nearly all of the gain; Abstract Only stays at or below the zero-shot baseline
(dotted) throughout; combining the two adds a few extra points at every
checkpoint but the late-step decline at $400$ tracks the abstract store’s
gradual erosion. 
### K.2 Memory Composition under Task Switching 
Supporting evidence for the Fresh-vs-Cumulative comparison in
§ 6.2 . After each of the 15 ScienceWorld
switch tasks, we ask an LLM judge to label every entry currently in the
memory store as normal , over-generalized , over-specific ,
or garbage . Figure 18 plots the running totals
of the two failure-mode categories (over-gen and garbage) across the
sequence for GPT5.4-mini. Cumulative’s totals diverge from Fresh’s almost
immediately and never recover, supplying a direct mechanistic account of the
$+203$ -point score gap reported in the main text. 

Figure 18: What accumulates in memory under task switching (GPT5.4-mini). Running totals of LLM-judge–flagged over-generalized and garbage entries across the 15-task ScienceWorld switch sequence, comparing Cumulative (consolidate over tasks $1\!\dots\!t$ ) against Fresh (consolidate only on task $t$ ). Cumulative buries the store in over-gen and garbage memories that Fresh never accrues, with the gap widening monotonically over the sequence. Referenced from § 6.2 . 
## Appendix L Extended Experiments: Robustness, Attribution, and Generality 
This appendix reports additional experiments that (i) attach variance estimates
to the headline results through repeated runs, (ii) isolate which part of
the streamed-update procedure causes degradation, and (iii) test whether the
phenomenon survives stronger models, more memory frameworks, longer contexts,
and prompt optimization. Together they rule out the three most natural
alternative explanations for our central finding—bounded-memory forgetting,
context-window rot, and a single weak implementation—and leave the
consolidation step itself as the source of degradation. 

### L.1 Statistical Robustness under Repeated Runs 
We re-ran the main ARC-AGI Stream experiment (GPT-5.4) ten times end-to-end and
report mean $\pm$ standard deviation. The gap between raw-trajectory memory and
no-memory, and the gap between raw trajectories and streamed consolidation, both
exceed run-to-run variance (Table 17 ). The batch-size $\times$ 
update-mode grid (Table 18 ) shows the same non-monotonic
trajectory the main text reports, now with error bars. 

| Condition | Mean accuracy $\pm$ std |
|---|---|
| No memory | $38.6\pm 3.6$ |
| Raw ground-truth-code trajectories | $76.6\pm 3.1$ |
| Raw natural-language trajectories | $70.4\pm 3.2$ | 
Table 17: Main conditions on ARC-AGI Stream (GPT-5.4), ten end-to-end runs.
Raw-trajectory memory is far above no-memory; neither raw condition degrades
over the stream. 
| Batch size | Update mode | Step 100 | Step 200 | Step 400 |
|---|---|---|---|---|
| $1$ | Force | $51.8\pm 3.0$ | $41.0\pm 4.7$ | $43.2\pm 6.8$ |
| $1$ | Auto | $51.4\pm 3.1$ | $40.4\pm 4.0$ | $49.0\pm 3.4$ |
| $8$ | Force | $38.4\pm 6.0$ | $52.6\pm 3.7$ | $47.8\pm 4.2$ |
| $8$ | Auto | $35.6\pm 2.3$ | $46.0\pm 4.5$ | $39.8\pm 4.2$ |
| $32$ | Force | $56.2\pm 2.6$ | $50.4\pm 3.7$ | $59.0\pm 4.9$ |
| $32$ | Auto | $58.6\pm 6.0$ | $56.2\pm 3.5$ | $55.4\pm 4.4$ | 
Table 18: Accuracy by batch size and update mode on ARC-AGI Stream (GPT-5.4),
mean $\pm$ std over ten runs. Larger batches ( $32$ ) consolidate more reliably
than small ones (see Section L.3 ). #### The in-distribution regression is robust. 
Repeating the $19$ -task regression (problems GPT-5.4 solves at $100\%$ without
memory; § 4 ) ten times reproduces the batched-versus-streamed
gap (Table 20 ). To check that the effect is not specific to
that $19$ -task slice, we expanded to every task with at least $50\%$ no-memory
solvability across the ten runs, yielding $33$ tasks and excluding tasks already
at floor. With consolidated memory a third of these tasks are never solved at
epoch 1, rising to $40\%$ by epoch 10: degradation shows up as lost coverage
(pass@10), not only lower mean accuracy (Table 20 ). 

| Setting | Mean acc. $\pm$ std |
|---|---|
| Batched | $70.0\pm 7.8$ |
| Streamed | $55.8\pm 7.1$ | 
Table 19: $19$ -task regression ( $100\%\!\to\!54\%$ ), ten runs, GPT-5.4. 

| Setting | pass@1 ( $\pm$ std) | pass@10 |
|---|---|---|
| No memory | $58.5\pm 5.4$ | $100$ ( $33/33$ ) |
| Epoch 1 | $55.1\pm 4.9$ | $66.7$ ( $22/33$ ) |
| Epoch 10 | $38.5\pm 5.3$ | $60.6$ ( $20/33$ ) | 
Table 20: Expanded $33$ -task set (GPT-5.4). Coverage (pass@10) falls as
consolidation proceeds. 

#### Benchmark tables with variance. 
Table 21 repeats the ALFWorld comparison of
Table 4 four times and reports mean $\pm$ std.
The ordering is unchanged: raw trajectory logs (and bounded subsets of them)
remain competitive with or ahead of the lesson-style consolidators. 

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | |
|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | ACE | AWM | DC |
| GPT-5.4-Mini | $51.56{\pm}6.67$ | $91.07{\pm}1.02$ | $88.99{\pm}3.12$ | $82.74{\pm}3.12$ | $76.79{\pm}4.07$ | $81.85{\pm}5.86$ | $82.74{\pm}2.32$ | $75.30{\pm}2.80$ | $69.05{\pm}5.30$ | $57.14{\pm}6.12$ |
| GPT-5-Mini | $50.52{\pm}3.56$ | $81.85{\pm}2.61$ | $79.76{\pm}1.02$ | $74.70{\pm}2.23$ | $69.05{\pm}3.05$ | $75.89{\pm}3.78$ | $62.50{\pm}2.95$ | $60.42{\pm}6.25$ | $46.43{\pm}5.20$ | $48.21{\pm}1.87$ | 

Table 21 : ALFWorld task success (%) with variance, four repeats. Columns match
Table 4 ; “All” and the fixed-subset
(FS $=k$ ) trajectory-log baselines are the raw episodes that ACE / AWM / Dynamic
Cheatsheet (DC) compress. 

### L.2 Attribution: Which Part of the Streamed Update Causes Degradation 
Streamed consolidation could degrade for three separable reasons: (1) initial compression error —information lost the first time a batch
is abstracted, independent of any memory history; (2) cross-update conditioning —earlier imperfect abstractions in
context biasing how the next batch is consolidated; and (3) destructive rewriting —repeatedly editing entries in place erodes
them cumulatively. We separate these with three streamed conditions that see the
same batches in the same order and differ only in what the consolidation step
may see or do (Table 22 ); results in
Table 23 . 

| Condition | Prior store visible? | Entries modifiable? | What it isolates |
|---|---|---|---|
| A — Append-only, visible | Yes | No (append only) | Baseline streamed update without rewriting |
| B — Append-only, invisible | No | No (append only) | Removes mechanism 2; residual is mechanism 1 |
| C — Add $+$ delete | Yes | Delete only (no in-place) | Adds pruning to A; separates pruning from rewriting | 
Table 22: Attribution design. Neither A nor C edits entries in place, so both are
compared against the rewrite-enabled setting (the default streamed consolidator)
to isolate destructive rewriting. 
| Batch | Mode | Condition | Step 100 | Step 200 | Step 400 |
|---|---|---|---|---|---|
| $1$ | Force | A (visible) | $48.0$ | $54.0$ | $50.0$ |
| $1$ | Force | B (invisible) | $72.0$ | $70.0$ | $70.0$ |
| $1$ | Force | C (add+delete) | $62.0$ | $62.0$ | $64.0$ |
| $1$ | Auto | A (visible) | $56.0$ | $60.0$ | $56.0$ |
| $1$ | Auto | B (invisible) | $60.0$ | $66.0$ | $66.0$ |
| $1$ | Auto | C (add+delete) | $66.0$ | $60.0$ | $60.0$ |
| $8$ | Force | A (visible) | $60.0$ | $58.0$ | $56.0$ |
| $8$ | Force | B (invisible) | $52.0$ | $56.0$ | — |
| $8$ | Force | C (add+delete) | $58.0$ | $58.0$ | $66.0$ |
| $8$ | Auto | A (visible) | $58.0$ | $68.0$ | $58.0$ |
| $8$ | Auto | B (invisible) | $56.0$ | $54.0$ | — |
| $8$ | Auto | C (add+delete) | $62.0$ | $64.0$ | $64.0$ | 
Table 23: Attribution results (ARC-AGI Stream, GPT-5.4). Missing cells:
condition B at batch size $8$ overruns the context window (see below). #### Reading the contrasts. 
Cross-update conditioning is real, but its sign depends on update
frequency. At batch size $1$ , hiding the prior store helps sharply (Force
$50.0\!\to\!70.0$ at step 400; Auto $56.0\!\to\!66.0$ ); at batch size $8$ the
effect reverses. This is expected if conditioning carries both a cost—each
imperfect abstraction biases the next update, compounding over $400$ updates at
batch $1$ versus $50$ at batch $8$ —and a benefit (seeing where new material
belongs). Conditioning therefore hurts specifically in the high-frequency regime
where our main result is observed. Initial compression error persists even with conditioning removed. Condition B at batch $1$ is the strongest streamed setting, yet $70.0$ still
trails raw trajectories ( $76.6$ ground-truth-code, $70.4$ natural-language;
Table 17 ), neither of which degrades over the stream. With no
prior memory and no rewriting, this residual gap can only be initial compression
error. Removing conditioning is diagnostic, not deployable. Unable to
deduplicate, condition B accumulates $4.83\times$ more entries and $3.81\times$ 
more text than its visible counterpart at batch $8$ , eventually overrunning the
context window (the missing step-400 cells). Rewriting damages memory; deletion does not. Condition C beats A at both
batch sizes ( $66.0$ vs. $56.0$ at batch $8$ , Force, step 400) with a smaller
store, and both beat the rewrite-enabled setting at matched batch size—C
differs from A only by permitting removal, and from rewrite-enabled only by
forbidding in-place edits. Pruning helps; the harm is specific to recursive
in-place rewriting. 

All three mechanisms contribute and are separable: initial compression error is
present even in the cleanest condition (B, batch $1$ ), cross-update conditioning
adds a penalty that scales with the number of updates, and destructive rewriting
adds a third, independent penalty. This predicts the next intervention: fewer,
larger updates should reduce both the conditioning cost (fewer update events) and
the compression error (more reliable task-type segmentation), which Section L.3 confirms. 

### L.3 Delayed Compression Mitigates but Does Not Eliminate the Gap 
Giving the consolidator larger batches (it sees $32$ examples at once rather than
$8$ ) raises terminal success (Table 18 ) and roughly doubles
the fraction of examples the agent chooses to consolidate in autonomous mode
(Table 24 ). Both follow from broader within-batch evidence
enabling more accurate task-type segmentation—consistent with the finding
(§ 6.1 ) that whole-pool and task-grouped construction
outperform incremental streaming, and that heterogeneous batches merge
incompatible procedures. Delaying consolidation materially mitigates degradation
but does not close the gap to retaining raw experience. 

| Batch size | Up to 100 | Up to 200 | Up to 400 | Ratio |
|---|---|---|---|---|
| $8$ | $27$ | $37$ | $74$ | $74/400=18.5\%$ |
| $32$ | $45$ | $76$ | $183$ | $183/400=46\%$ | 
Table 24: Cumulative consolidation events (autonomous mode) on ARC-AGI Stream.
Larger batches consolidate more often once segmentation is reliable. 
### L.4 Relation to Catastrophic Forgetting 
Our failure is related to but distinct from catastrophic forgetting (CF) ( McCloskey and Cohen, 1989 ; French, 1999 ) , the loss of performance
on earlier tasks when a system is sequentially trained on new ones. CF is induced
by domain change and is standardly mitigated by rehearsal/replay or
regularization against drift. Our degradation instead arises from the cumulative
effect of imperfect metacognitive chunking and lossy rewrites, on the same set of
problems. Four observations separate the two: 
• Degradation occurs with the task distribution held fixed. No new
domain is introduced; repeated consolidation renders ${\sim}46\%$ of
previously solved ARC-AGI Stream problems unsolvable—the agent loses ground
on problems it has already mastered, which CF does not predict. 

• Mixing task types within a batch is worse than separating them (§ 4 , Fig. 3 ). Under CF,
interleaving should reduce forgetting; we observe the opposite,
consistent with the consolidator chunking task types incorrectly over a mixed
batch. 

• The same evidence produces different outcomes by arrival order. Consolidating a stream incrementally is worse than consolidating the identical
trajectories in one pass, so the damage comes from repeated rewriting rather
than from what the evidence contains. 

• The corruption is distortion, not loss. Inspecting the stores
( Appendix D ) we find merged task families, procedures
over-generalized past their scope, confident-but-incorrect procedures, and
deleted exceptions/conditionals. CF predicts old knowledge fading; here memory
instead accumulates assertions that were never true. 

The degradation is therefore a distinct failure mode that calls for different
mitigations (gated, delayed abstraction with preserved episodes;
§ 5 ) than rehearsal or drift regularization. 

### L.5 Context Length Is Not the Cause 
Because consolidation is a procedural-memory mechanism rather than
context-window compression, we test directly whether extreme context length,
rather than faulty abstraction, drives the collapse. We pad the ARC-AGI Stream
prompt with randomly sampled training problems—first without solutions
(length but no usable signal; Table 25 ), then with solutions (length and information; Table 26 ). Even at
${\sim}790$ K tokens the decline is small and statistically insignificant—far
smaller than the collapse we attribute to consolidation—so context rot cannot
account for our findings. 

| | E1-400 | E1-400 | E1-400 | E1-3.2K | E1-3.2K | E1-3.2K | | |
|---|---|---|---|---|---|---|---|---|
| Model | acc | sd | tokens | acc | sd | tokens | Decline | $t$ |
| GPT-5.5 | $44.2$ | $2.7$ | $98{,}844$ | $42.0$ | $3.7$ | $790{,}535$ | $-2.2$ | $-1.52$ |
| GPT-5.4 | $28.2$ | $4.4$ | $98{,}844$ | $24.6$ | $4.5$ | $790{,}535$ | $-3.6$ | $-1.81$ | 
Table 25: Distractor problems shown without solutions. E1-400 and E1-3.2K
denote $400$ and $3{,}200$ padding problems; “tokens” is the mean context
length over $50$ test problems; ten runs per condition. Decline is in accuracy
points. 
| | E2-400 | E2-400 | E2-400 | E2-1.2K | E2-1.2K | E2-1.2K | | | |
|---|---|---|---|---|---|---|---|---|---|
| Model | acc | sd | tokens | acc | sd | tokens | Decline | $t$ | $p$ |
| GPT-5.5 | $61.0$ | $4.5$ | $250{,}625$ | $59.2$ | $5.5$ | $733{,}137$ | $-1.8$ | $-0.80$ | $0.437$ |
| GPT-5.4 | $43.4$ | $3.9$ | $250{,}625$ | $41.2$ | $2.1$ | $733{,}137$ | $-2.2$ | $-1.56$ | $0.140$ |
| Claude Opus 5 | $87.6$ | $3.1$ | $250{,}625$ | $86.0$ | $3.3$ | $733{,}137$ | $-1.6$ | $-1.12$ | $0.276$ | 
Table 26: Padding problems shown with solutions (context is both long and
informative). Declines remain small even at ${\sim}733$ K tokens; frontier models
are resilient to extreme context. 
### L.6 Generality Across Models and Memory Frameworks 
The degradation is not specific to the four consolidation methods or the
backbones in the main text. We extend to seven published memory frameworks with
an additional backbone (Claude Sonnet 5) and to a general-purpose coding agent
(OpenCode) given full autonomy over memory management at maximum reasoning
budget. 

#### Seven frameworks, two backbones. 
Table 27 reports the peak-minus-step-400 decline for
LangMem ( LangChain AI, 2024 ) , Mem0 ( Chhikara et al., 2025 ) , ProPlay, ACE ( Zhang et al., 2025 ) , AWM ( Wang et al., 2024 ) , Letta ( Letta, 2024 ) , and
Dynamic Cheatsheet ( Suzgun et al., 2026 ) . Every framework degrades
in at least one setting; the corresponding ARC-AGI drawdowns (GPT-5.4) are in
Table 29 . We report mixed cases transparently (e.g.,
LangMem has no WebShop decline with Sonnet 5): the point is that the phenomenon
is not specific to one implementation or design family. 

| | AppWorld | AppWorld | WebShop | WebShop | SciWorld |
|---|---|---|---|---|---|
| Method | GPT-5.4-mini | Sonnet 5 | GPT-5.4-mini | Sonnet 5 | GPT-5.4-mini (succ. / rew.) |
| LangMem | $14$ | $10$ | $21.1$ | $0$ | $20$ / $28.9$ |
| Mem0 | $6$ | $20$ | $9.0$ | $2.6$ | $10$ / $19.6$ |
| ProPlay | $24$ | $6$ | $9.6$ | $0.6$ | $0$ / $0^{*}$ |
| ACE | $50$ | $10$ | $17.6$ | $7.6$ | $6$ / $7.9$ |
| AWM | $14$ | $4$ | $6.4$ | $3.3$ | $6$ / $13.6$ |
| Letta | $12$ | $12$ | $8.5$ | $0.9$ | $14$ / $20.1$ |
| Dynamic Cheatsheet | $20$ | $14$ | $16.0$ | $5.0$ | $\dagger$ | 
Table 27 : Peak-minus-step-400 decline across seven frameworks and two backbones.
SciWorld reports success / reward for GPT-5.4-mini. ∗ ProPlay’s $0/0$ is a floor effect (it never establishes a useful peak).
$\dagger$ Dynamic Cheatsheet overflows the max token budget before finishing on
SciWorld. 
| Method | Drawdown |
|---|---|
| LangMem | $8$ |
| Letta | $8$ |
| ProPlay | $22$ |
| Mem0 v3 | $6$ | 
Table 28: ARC-AGI drawdowns (GPT-5.4). 

| Condition | Accuracy |
|---|---|
| Streamed, epoch 10 | $47.9\pm 5.0$ |
| Streamed, epoch 10 $+$ GEPA | $66.3\pm 4.4$ | 
Table 29: Prompt optimization (GEPA) on the collapsed epoch-10 state
( Section L.7 ). 

#### Autonomous agentic memory management (OpenCode). 
Using the OpenCode harness with each backbone at its maximum reasoning budget and
broad latitude to inspect, revise, and manage memory, all four models follow the
same trajectory: accuracy rises above zero-shot, peaks, then declines
(Table 30 ). By step $400$ , GLM 5.2 is back at its zero-shot
level and DeepSeek V4 Pro is below it—the accumulated memory is worse than no
memory at all. Capability shifts where the peak sits (and every model peaks well
before step $400$ ) but does not prevent the decline, indicating the failure is a
property of repeated rewriting rather than of any particular summarization
pipeline. 

| Model | Zero-shot | Max | ckpt 400 | Max $-$ ckpt 400 | Peak ckpt |
|---|---|---|---|---|---|
| GPT-5.5 | $39$ ( $78.0\%$ ) | $40$ ( $80.0\%$ ) | $34$ ( $68.0\%$ ) | $6$ ( $12.0$ pp) | $32$ |
| Claude Sonnet 5 | $20$ ( $40.0\%$ ) | $29$ ( $58.0\%$ ) | $24$ ( $48.0\%$ ) | $5$ ( $10.0$ pp) | $64$ |
| GLM 5.2 | $11$ ( $22.0\%$ ) | $22$ ( $44.0\%$ ) | $11$ ( $22.0\%$ ) | $11$ ( $22.0$ pp) | $64$ |
| DeepSeek V4 Pro | $14$ ( $28.0\%$ ) | $20$ ( $40.0\%$ ) | $9$ ( $18.0\%$ ) | $11$ ( $22.0$ pp) | $128$ | 
Table 30: OpenCode agentic memory management on ARC-AGI Stream (out of $50$ 
problems). Zero-shot is no-memory accuracy; Max is the best accuracy reached at
any point; ckpt 400 is accuracy after $400$ consolidation steps; the final
column is the peak checkpoint. 

### L.7 Prompt Optimization Does Not Overcome It 
The consolidation comparison is already prompt-controlled: Static and Stream use
the same solver and consolidation prompt, yet whole-pool consolidation stays at
$18/19$ while incremental consolidation falls to $10/19$ on the regression slice.
To test whether prompt engineering can recover a collapsed memory, we
applied GEPA (reflective prompt evolution) to the streamed epoch-10 configuration.
GEPA recovers part of the loss ( $47.9\!\to\!66.3$ ; Table 29 ) but
does not overcome the effect. Tellingly, the selected prompt does so by cautioning
the model against relying on the memory: 

Across diverse frameworks, frontier models, unbounded memory, extreme
context, and prompt optimization, repeated consolidation can erase useful
knowledge—so the failure is not attributable to one weak abstraction method, a
fixed memory budget, or an ineffective prompt.