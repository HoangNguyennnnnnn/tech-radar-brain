---
type: paper
created: 2026-11-30
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2602.02007
arxiv: '2602.02007'
authors:
- Zhanghao Hu
- Qinglin Zhu
- Runcong Zhao
- Di Liang
- Hanqi Yan
- Yulan He
- Lin Gui
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-06'
ingested_hash: 6425b5b865515d71532549bb2e884f20372cbb5f
---

# Beyond RAG for Agent Memory: Retrieval by Decoupling and Aggregation

> Nguồn: https://arxiv.org/abs/2602.02007 · arXiv:2602.02007
> Zhanghao Hu, Qinglin Zhu, Runcong Zhao, Di Liang, Hanqi Yan, Yulan He, Lin Gui · 2026-02-02 · Project Address: this https URL Code Address: this https URL

## Abstract

Standard Retrieval Augmented Generation (RAG) is poorly matched to agent memory. Unlike large heterogeneous corpora, agent memory forms a bounded and coherent interaction stream in which many spans are highly correlated or near duplicates. As a result, flat top-$k$ similarity retrieval often returns redundant context, while summary-centric hierarchies can blur the subtle details that distinguish one candidate from another. We argue that agent memory should follow the principle of decoupling before aggregation: the system should first isolate reusable facts, updates, and distinguishing details from similar histories, and only then organise them for efficient retrieval. Based on this principle, we propose xMemory, which constructs a revisable hierarchical memory structure from original messages to segments, memory components, and groups. xMemory segments interaction history into local events, decouples each segment into memory components, aggregates related components into high-level groups using a sparsity--semantic faithfulness objective, and maintains this structure incrementally as memory evolves. At inference time, xMemory retrieves top-down, first selecting a compact backbone of complementary groups and components, and then expanding to segments and raw messages only when additional evidence reduces the reader's uncertainty. Experiments on LoCoMo and PerLTQA across diverse open source and closed source LLMs show consistent gains in answer quality and inference token efficiency, supported by analyses of redundancy, evidence density, and coverage.

## Toàn văn (arXiv HTML)

Beyond RAG for Agent Memory: Retrieval by Decoupling and Aggregation 
Zhanghao Hu † † thanks: Equal contribution. Affiliation: King’s College London Affiliation: Tencent, Yuanbao Team Email: zhanghao.hu@kcl.ac.uk Qinglin Zhu 1 1 footnotemark: 1 Affiliation: King’s College London Email: lin.1.gui@kcl.ac.uk Runcong Zhao Affiliation: King’s College London Di Liang Affiliation: Tencent, Yuanbao Team Hanqi Yan Affiliation: King’s College London Yulan He Affiliation: King’s College London Lin Gui Affiliation: King’s College London 
## 1 Introduction 
Figure 1 : From similarity top- $k$ retrieval to evidence-oriented retrieval for agent memory. Agent memory forms a coherent and highly correlated interaction stream, in which many spans are near duplicates. As a result, fixed top- $k$ similarity retrieval often overweights redundant evidence instead of surfacing what is most useful for the query. xMemory first decouples similar histories into memory components that isolate distinctive evidence, and then organises them into a retrieval hierarchy that yields shorter, more sufficient context. Large language model (LLM) agents increasingly rely on external memory to manage extended interaction histories, enabling capabilities such as multi-session dialogue, personalised assistance, and long-term task execution [ 1 , 2 , 3 ] . In these settings, an agent answers new queries by retrieving useful evidence from memory systems rather than relying only on parametric knowledge [ 4 , 5 ] . Current systems often approach memory retrieval as a standard RAG problem, relying on fixed top- $k$ similarity [ 6 , 7 , 8 ] .
However, agent memory poses a different retrieval challenge from standard RAG corpora. Unlike large heterogeneous document collections, agent memory forms a coherent interaction stream with substantial overlap in events and wording [ 9 , 10 ] . Consequently, the central retrieval difficulty is no longer merely locating generally relevant text, but rather distinguishing decisive evidence hidden among highly similar histories .
As a result, similarity top-k retrieval often returns multiple memories that are generally relevant but largely repetitive. This is particularly problematic when the answer hinges on a small update, constraint, or factual difference among otherwise similar interactions. 

This mismatch also exposes a limitation of existing memory organisation strategies. Recent systems use summaries, note structures, and hierarchical abstractions to improve scalability and navigation [ 11 , 7 , 8 ] .
Although these structures reduce the cost of flat retrieval, many still organise memory into a progressively compressed hierarchy, where nodes become fewer and more compressed at higher levels.
Such designs can improve efficiency, but they do not directly address the need to identify answer-critical evidence from highly similar histories. Repeated compression often preserves shared background information while blurring the subtle details that distinguish one candidate from another. 

Taken together, these considerations suggest a core design principle: decoupling before aggregation . As shown in Fig. 1 , rather than treating long, highly similar interaction logs as whole retrieval units, the memory system should first decompose them into smaller evidence units that isolate reusable facts, state updates, and distinguishing details.
Aggregation then organises these units into a higher-level memory structure that remains compact and coherent. Crucially, this structure should be revisable rather than fixed: as agent memory evolves, new interactions can reveal better relations among previously stored components and trigger corresponding updates to the high-level organisation. 

Based on this principle, we propose xMemory, a framework that couples memory structuring with adaptive retrieval .
Starting from raw messages, xMemory builds a hierarchical memory structure by following the principle of decoupling before aggregation : it extracts segments from raw messages as local events, decouples similar histories into memory components that isolate reusable facts and distinctive attributes, and then aggregates related components into groups for high-level access.
To organise these components into useful groups, xMemory evaluates the component-to-group organisation with a guidance objective that balances sparsity and semantic faithfulness.
This objective guides structure updates as memory evolves.
When new memory arrives, components are attached to compatible groups when possible, and the structure is revised as needed by splitting overly large or internally heterogeneous groups and merging overly small or isolated ones. Retrieval finally proceeds from coarse units to fine ones: the system first selects complementary groups and components, and expands to segments and original messages only when more detailed evidence is needed. 

Our contributions are summarised as follows: 
1. We identify a key mismatch between standard RAG and agent memory, and argue that agent memory should follow the principle of decoupling before aggregation . 

2. We propose xMemory, which constructs a revisable hierarchical memory structure by segmenting local interaction history, decoupling segments into memory components, and aggregating related components into high-level groups. 

3. We develop a top-down adaptive retrieval method over this memory structure, and show on LoCoMo and PerLTQA that it improves both answer quality and inference token efficiency. 

## 2 Related Work 
#### RAG-style retrieval for agent memory. 
Many memory systems follow the standard RAG paradigm, storing past interactions as retrievable units and selecting a top- $k$ set by embedding similarity [ 5 , 12 ] . This works well for heterogeneous corpora, but agent memory is often a coherent interaction stream with many semantically similar spans [ 13 ] . As a result, similarity retrieval can return redundant memories while missing small updates or temporal distinctions that determine the answer. xMemory addresses the mismatch by retrieving decoupled evidence units rather than raw spans. 

#### Hierarchical and graph-based memory organisation. 
Recent systems organise memory into summaries, notes, temporal layers, semantic memories, or graph communities to improve scalability [ 14 , 7 , 8 ] . While these structures reduce the cost of flat retrieval, many remain summary- or schema-centric: higher-level nodes abstract over lower-level content instead of preserving fine-grained distinctions. xMemory instead follows decoupling before aggregation : it first extracts reusable memory components from local segments, and then groups related components for efficient access. 

#### Adaptive retrieval over dynamic memory structures. 
RAG-style memory systems usually treat past interactions as a static retrieval corpus, accessed by top- $k$ search, neighbour expansion, or multi-stage filtering [ 6 , 12 ] .
Some hierarchical systems support incremental updates by inserting new memories into existing clusters or nodes, but this remains distinct from retroactive reorganisation [ 15 , 16 ] .
This distinction matters for agent memory, where later interactions can change how earlier evidence should be grouped.
xMemory therefore maintains a revisable hierarchy that uses split and merge operations to reorganise previously stored components before adaptive retrieval. 

## 3 Method 
Figure 2 : Overview of xMemory. xMemory follows the principle of decoupling before aggregation . It first organises raw interaction history into local segments, then decomposes each segment into reusable memory components that isolate decisive evidence, and finally aggregates related components into high-level groups for efficient retrieval. At retrieval time, the system first selects a compact backbone of relevant groups and components, and expands to segments and raw messages only when additional textual evidence reduces reader uncertainty. Given an interaction history $H=\{m_{1},\dots,m_{T}\}$ and a query $q$ , the goal is to construct a context $C$ for answering $q$ . As shown in Figure 2 , xMemory first organises the interaction history into a hierarchical memory structure.
The structure is built in three stages: raw messages are divided into local segments ; each segment is then decoupled into memory components that isolate reusable facts, constraints, and updates; and related components are finally aggregated into higher-level groups for efficient access. Retrieval proceeds top-down over this structure, starting from relevant groups and components, and expanding to segments and original messages only when finer-grained textual evidence is needed. 

### 3.1 Building a Revisable Memory Structure 
We next describe how xMemory constructs the hierarchy and updates it as new memory arrives. 

#### From messages to components. 
We first partition the message stream into contiguous segments , each capturing a coherent local event, because answer-critical evidence in agent memory is often expressed across neighbouring turns rather than in isolated messages. Segments preserve this intact local context, but they are still too coarse to retrieve directly. We therefore extract one or more memory components from each segment, where each component represents a reusable fact, constraint, attribute, relation, or state update. This is the decoupling step of xMemory: it separates the decisive evidence from the surrounding local context before retrieval, while retaining links back to the source segment so that intact context can still be recovered when needed. 

#### From components to groups. 
Once evidence has been decoupled into memory components, xMemory organises these components into higher-level groups , which serve as compact access units for retrieval. This is the aggregation step: rather than building the hierarchy directly over raw spans or summaries, we aggregate over already identified evidence units.
The role of grouping is to make high-level retrieval both efficient and discriminative. If groups are too broad, retrieval becomes less discriminative and more redundant; if they are too fragmented, related evidence is scattered across many small units, weakening coverage for multi-fact queries. We therefore organise components into groups using an objective that balances sparsity and semantic faithfulness . 

Let $\mathcal{P}=\{C_{k}\}_{k=1}^{K}$ denote a partition of $N$ memory components into $K$ groups, where $n_{k}=|C_{k}|$ . We score an organisation by 

$f(\mathcal{P})=\mathrm{SparsityScore}(\mathcal{P})+\mathrm{SemScore}(\mathcal{P}).$ (1) 
The sparsity term favours balanced groups by using the normalised inverse of the expected within-group scanning cost: 

$\mathrm{SparsityScore}(\mathcal{P})=\frac{N^{2}}{K\sum_{k=1}^{K}n_{k}^{2}}.$ (2) 
The semantic term encourages intra-group coherence and keeps the inter-group geometry navigable by Stage I’s kNN-based retrieval (Eq. ( 4 )). 

$\mathrm{SemScore}(\mathcal{P})=\frac{1}{K}\sum_{k=1}^{K}\left(\frac{1}{n_{k}}\sum_{i\in C_{k}}\cos(\mathbf{x}_{i},\boldsymbol{\mu}_{k})\right)\cdot g(s_{k}),$ (3) 
where $\mathbf{x}_{i}$ is the embedding of component $i$ , $\boldsymbol{\mu}_{k}$ is the centroid of group $k$ , and $g(s_{k})=\exp\!\left(-\frac{(s_{k}-\bar{s})^{2}}{2\sigma^{2}}\right)$ , with $s_{k}=\max_{j\neq k}\cos(\boldsymbol{\mu}_{k},\boldsymbol{\mu}_{j})$ , $\bar{s}=\mathrm{median}(\{s_{k}\})$ , and $\sigma=\mathrm{median}(\{|s_{k}-\bar{s}|\})+\varepsilon$ .
The bell-shaped $g(s_{k})$ acts on inter-group geometry: near-duplicate centroids ( $s_{k}$ above the median) reintroduce the redundancy that decoupling removes, while isolated ones ( $s_{k}$ below the median) drop out of Stage I’s kNN expansion as “semantic islands” [ 17 ] . Distinctiveness of individual components is already preserved upstream by decoupling; $g(s_{k})$ only shapes group-centroid geometry. 

#### Dynamic maintenance. 
Because agent memory evolves over time, the memory structure is maintained incrementally rather than fixed after construction. A new component with embedding $\mathbf{x}$ is attached to its nearest group $k^{\star}=\arg\max_{1\leq k\leq K}\cos(\mathbf{x},\boldsymbol{\mu}_{k})$ if the similarity exceeds a threshold; otherwise a new group is created.
Groups that become too large or internally incoherent are considered for splitting, while small or isolated groups are considered for merging. In both cases, the selected operation is the one that most improves Eq. ( 1 ). 

We additionally maintain top- $k$ nearest-neighbour links among groups to support local retrieval. Further details and a qualitative example are provided in Appendices A.1 , A.2 , and D . 

### 3.2 Retrieval from the Memory Structure 
The memory structure separates two roles that raw interaction history entangles: groups and memory components expose high-level evidence, while segments and original messages preserve the intact local context in which that evidence was expressed. Retrieval therefore proceeds in two stages. We first identify a compact high-level backbone of relevant evidence, and only then expand to lower-level text when more context is necessary for answer generation. 

#### Stage I: high-level backbone selection. 
Answers in agent memory are often supported by multiple related evidence units rather than a single best match. Stage I therefore selects a compact set of complementary high-level units, rather than repeatedly retrieving near-duplicate evidence by pure similarity ranking.
To support this, we maintain kNN links among groups in the memory structure. These links record which high-level units are semantically close, even when they belong to different groups, allowing Stage I to avoid repeatedly selecting near-duplicate evidence and to identify related evidence regions that remain uncovered. 

We first retrieve a small pool of groups by similarity between query and centroid, and include their neighbouring groups and associated components as candidate set $V$ . Let $R\subseteq V$ denote the selected evidence backbone.
For each candidate node $i\in V$ , let $\mathcal{N}(i)$ denote its neighbours under the kNN links, and let $w_{iu}>0$ denote the similarity weight on edge $(i,u)$ . We define the covered set as $C(R)=\{u\in V\mid\exists r\in R,\;u\in\{r\}\cup\mathcal{N}(r)\}$ , and the newly covered nodes contributed by candidate $i$ as $\Delta(i;R)=(\{i\}\cup\mathcal{N}(i))\setminus C(R)$ . At each step, we greedily select the next unit by trading off structural coverage against query relevance: 

$i^{\star}=\arg\max_{i\in V\setminus R}\left[\frac{\sum_{u\in\Delta(i;R)}w_{iu}}{Z}+\tilde{s}(q,i)\right],$ (4) 
where $\tilde{s}(q,i)\in[0,1]$ is the normalised query–node similarity, and $Z$ denotes the total candidate coverage weight. We apply Eq. ( 4 ) hierarchically, first selecting groups and then refining to components. 

#### Stage II: adaptive text expansion. 
The high-level backbone indicates where useful evidence resides, but it does not yet determine how much original text should be revealed to the reader. Expanding all linked segments and messages would often reintroduce the same redundancy that the high-level structure is designed to avoid. Stage II therefore adds lower-level text only when it further reduces the reader’s uncertainty. 

Starting from the selected components, we gather their linked segments and construct a coarse context. Let $U(C,q)$ denote the reader’s uncertainty under context $C$ and query $q$ , instantiated in our implementation via predictive entropy; concrete definitions and implementation details are given in Appendix A.3 . For a candidate segment $s$ , its marginal uncertainty reduction is 

$\Delta U(s\mid C,q)=U(C,q)-U(C\cup\{s\},q).$ (5) 
A segment is included only if it yields a positive marginal reduction, i.e., $\Delta U(s\mid C,q)>0$ . For a candidate message $m$ , we analogously compute $\Delta U(m\mid C,q)=U(C,q)-U(C\cup\{m\},q)$ 
and include it only when it further reduces uncertainty. Retrieval stops when no remaining candidate segment or message provides additional uncertainty reduction. 

## 4 Experiments 
### 4.1 Experimental Setup 
#### Datasets and metrics. 
We evaluate long-term agent memory on two complementary benchmarks: LoCoMo [ 18 ] and PerLTQA [ 19 ] . LoCoMo contains 50 multi-session dialogues, with an average of $\sim$ 18K tokens and $\sim$ 300 turns. Following prior work, we report results on its four answerable categories and omit the adversarial subset, which does not provide gold answers for the metrics used here. PerLTQA evaluates personalised long-term memory over longer contexts (around 25K tokens on average), with answers that are often sentence-style rather than short spans. We report BLEU-1 [ 20 ] and token-level F1 on both datasets, and additionally ROUGE-L [ 21 ] on PerLTQA to better capture sequence-level overlap for longer-form answers. 

#### Baselines. 
We compare against six baselines, grouped by how they access and organise memory. These baselines cover full-context reading, flat similarity retrieval, post-retrieval compression, and representative structured-memory designs. Flat or minimally structured baselines include (1) Full Memory , which provides the complete available history to the reader model without retrieval; (2) Naive RAG , which chunks original messages and retrieves the top- $20$ chunks by vector similarity; and (3) LightMem , which reduces retrieval cost through multi-stage filtering and compression [ 6 ] . Structured memory baselines include (4) Nemori , which builds a hierarchical memory from episodic memories to higher-level semantic memories for long-term recall [ 15 ] ; (5) A-Mem , which stores memory as structured notes connected by dynamic links [ 8 ] ; and (6) MemoryOS , which organises memory into temporally layered storage with lifecycle management [ 7 ] . 

#### Implementation details. 
We evaluate all compared methods with three reader LLMs: two recent open-source models, Qwen3-8B [ 22 ] and Llama-3.1-8B-Instruct [ 23 ] , and one closed-source model, GPT-5 nano. Final answers are generated with greedy decoding (temperature $=0.0$ ) for deterministic evaluation [ 24 ] . All retrieval and memory construction embeddings use text-embedding-3-small , and each method uses the same backbone model for memory construction and answer generation. Since LoCoMo and PerLTQA require different answer formats, we use dataset-specific answer prompts within each dataset. For GPT-5 nano, which does not expose token-level logits, we estimate uncertainty with GPT-4.1-mini. All xMemory hyperparameters are fixed across datasets and backbone models; their values and implementation details are reported in Appendix B for reproducibility. 

### 4.2 Main Results 
Table 1: Main results on LoCoMo. Methods marked with F are flat retrieval baselines, and methods marked with S are structured memory baselines. We report BLEU and F1 for each question category and the average. Token/query denotes the average total tokens per query (lower is better) during inference time. Best results within each backbone model are in bold. 
| Model | Method | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Token /query |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | |
| Qwen3-8B | Full Memory F | 24.63 | 31.66 | 10.02 | 12.58 | 12.48 | 17.59 | 33.80 | 44.00 | 25.83 | 33.54 | 18535.90 |
| Qwen3-8B | Naive RAG F | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 8633.28 |
| Qwen3-8B | LightMem F | 19.63 | 26.23 | 22.67 | 27.61 | 9.83 | 14.37 | 31.34 | 40.66 | 26.04 | 33.66 | 5545.35 |
| Qwen3-8B | Nemori S | 24.68 | 36.82 | 25.78 | 33.76 | 12.71 | 18.48 | 38.02 | 47.52 | 31.44 | 40.88 | 7754.66 |
| Qwen3-8B | A-Mem S | 23.32 | 33.26 | 22.29 | 32.53 | 9.08 | 16.72 | 33.61 | 42.52 | 27.84 | 37.13 | 9103.46 |
| Qwen3-8B | MemoryOS S | 17.12 | 21.74 | 26.84 | 32.26 | 14.53 | 16.25 | 35.83 | 40.37 | 29.20 | 33.76 | 7234.66 |
| Qwen3-8B | xMemory (Ours) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 4711.29 |
| Llama-3.1-8B-Ins | Full Memory F | 15.11 | 21.52 | 6.06 | 8.06 | 7.78 | 11.13 | 23.29 | 35.13 | 17.23 | 25.50 | 18524.70 |
| Llama-3.1-8B-Ins | Naive RAG F | 13.77 | 19.40 | 6.20 | 8.61 | 6.99 | 10.22 | 21.90 | 35.37 | 16.21 | 25.30 | 11522.60 |
| Llama-3.1-8B-Ins | LightMem F | 16.43 | 23.76 | 12.44 | 15.61 | 9.83 | 13.70 | 21.68 | 25.08 | 18.05 | 22.15 | 5708.11 |
| Llama-3.1-8B-Ins | Nemori S | 18.18 | 26.30 | 19.23 | 26.09 | 9.24 | 12.06 | 26.19 | 40.18 | 22.21 | 32.95 | 9802.69 |
| Llama-3.1-8B-Ins | A-Mem S | 15.88 | 20.90 | 19.92 | 24.91 | 9.92 | 11.34 | 24.86 | 39.90 | 21.52 | 31.51 | 10268.77 |
| Llama-3.1-8B-Ins | MemoryOS S | 13.26 | 17.83 | 19.88 | 23.95 | 11.48 | 12.92 | 24.76 | 28.67 | 20.81 | 24.72 | 7212.07 |
| Llama-3.1-8B-Ins | xMemory (Ours) | 22.21 | 30.99 | 21.20 | 27.42 | 11.58 | 14.61 | 28.43 | 41.15 | 24.73 | 34.77 | 5539.97 |
| GPT-5 nano | Full Memory F | 22.95 | 34.07 | 20.02 | 23.50 | 21.61 | 26.42 | 32.71 | 46.97 | 27.58 | 38.44 | 18544.25 |
| GPT-5 nano | Naive RAG F | 21.34 | 32.31 | 28.43 | 29.05 | 22.63 | 26.56 | 36.68 | 46.35 | 31.28 | 38.94 | 7531.46 |
| GPT-5 nano | LightMem F | 23.13 | 32.07 | 41.06 | 55.23 | 21.27 | 26.38 | 37.52 | 44.31 | 34.60 | 43.23 | 6850.04 |
| GPT-5 nano | Nemori S | 24.80 | 37.11 | 41.56 | 54.25 | 22.61 | 29.29 | 40.35 | 51.67 | 36.65 | 48.17 | 9154.76 |
| GPT-5 nano | A-Mem S | 24.12 | 35.88 | 40.87 | 54.67 | 20.83 | 27.61 | 38.42 | 46.13 | 35.22 | 44.88 | 9610.94 |
| GPT-5 nano | MemoryOS S | 24.47 | 36.13 | 39.78 | 55.34 | 21.45 | 28.71 | 39.39 | 48.68 | 35.62 | 46.53 | 7029.02 |
| GPT-5 nano | xMemory (Ours) | 27.56 | 39.97 | 46.10 | 57.62 | 25.53 | 30.92 | 41.14 | 52.63 | 38.71 | 50.00 | 6581.20 | 

#### LoCoMo: retrieval over coherent multi-session histories. 
Table 1 reports results on LoCoMo. Across all three backbones, xMemory achieves the best average performance, with especially clear gains on multi-hop and temporal questions. For example, with Qwen3-8B, average BLEU/F1 improves from 31.44/40.88 for Nemori to 34.48 / 43.98 ; with GPT-5 nano, it improves from 36.65/48.17 to 38.71 / 50.00 while reducing token usage from 9155 to 6581 per query. 

Compared with both flat retrieval and structured memory baselines, these results suggest that agent memory benefits from decoupling decisive evidence before high-level organisation and retrieval. Full Memory and Naive RAG preserve large amounts of raw context but often return redundant or weakly discriminative evidence, while LightMem reduces cost mainly through post-retrieval compression and performs worse on multi-hop and temporal questions. Structured baselines introduce higher-level organisation, but their memory structures are not explicitly centred on decoupled evidence units and revisable grouping. By contrast, xMemory first decouples distinctive evidence into memory components, organises them into revisable groups, and retrieves top-down over this structure. 

Table 2: Main results on PerLTQA. Methods marked with F are flat retrieval baselines, and methods marked with S are structured memory baselines. We report BLEU, F1, R-L (ROUGE-L), and Tok. (token usage per query during inference time, lower is better). Best results within each backbone model are in bold. 
| Method | Qwen3-8B | Qwen3-8B | Qwen3-8B | Qwen3-8B | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | GPT-5 nano | GPT-5 nano | GPT-5 nano | GPT-5 nano |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | BLEU | F1 | R-L | Tok. | BLEU | F1 | R-L | Tok. | BLEU | F1 | R-L | Tok. |
| Full Memory F | 32.73 | 42.15 | 36.65 | 25045 | 33.00 | 44.40 | 39.43 | 25098 | 24.37 | 34.97 | 29.81 | 25212 |
| Naive RAG F | 32.08 | 41.37 | 35.95 | 6274 | 33.67 | 44.84 | 39.65 | 9531 | 27.35 | 37.76 | 32.35 | 10756 |
| LightMem F | 29.12 | 40.21 | 34.67 | 7692 | 31.83 | 42.33 | 38.37 | 5452 | 24.84 | 34.51 | 29.33 | 7579 |
| Nemori S | 32.55 | 42.80 | 38.05 | 9092 | 41.01 | 49.62 | 44.65 | 11440 | 33.44 | 41.79 | 38.43 | 11883 |
| A-Mem S | 31.36 | 40.92 | 36.45 | 9864 | 35.56 | 45.79 | 41.38 | 7707 | 33.12 | 41.17 | 37.94 | 14718 |
| MemoryOS S | 35.14 | 42.35 | 38.48 | 6499 | 34.79 | 42.03 | 38.22 | 6511 | 27.66 | 33.83 | 31.44 | 12669 |
| xMemory (Ours) | 36.24 | 47.08 | 42.50 | 5087 | 42.68 | 52.37 | 47.84 | 6066 | 36.79 | 46.23 | 41.25 | 7307 | 

#### PerLTQA: generalisation to longer personalised memory. 
Table 2 reports results on PerLTQA, which contains longer contexts and more sentence-style answers than LoCoMo. xMemory remains consistently effective across all three backbone models, showing that the proposed retrieval principle transfers beyond multi-session dialogue recall to longer personalised memory reasoning. With Qwen3-8B, it achieves the best BLEU/F1/ROUGE-L at 36.24 / 47.08 / 42.50 while using the fewest tokens; with Llama-3.1-8B-Instruct, it reaches 42.68 / 52.37 / 47.84 .
These gains suggest that xMemory improves selective evidence access while preserving the information needed for coherent sentence-level reconstruction. 

#### Efficiency. 
We report tokens per query as the average end-to-end inference cost, including retrieval, answer generation, and auxiliary calls.
Across both datasets, xMemory achieves better answer quality with competitive or fewer tokens than strong memory baselines, indicating that its gains come from delivering more concentrated evidence rather than exposing more history.
For example, on LoCoMo with Qwen3-8B, xMemory reduces token usage from 7755 for Nemori to 4711 while also improving average BLEU/F1 from 31.44/40.88 to 34.48 / 43.98 . These results suggest that token efficiency in agent memory should be measured by evidence utility rather than context reduction alone. 

## 5 Analysis 
### 5.1 Ablation Studies 
#### Retrieval stage analysis. 
We first ablate memory structuring and the two retrieval stages on LoCoMo with Qwen3-8B.
As shown in Figure 3 (a), Memory-only improves average BLEU/F1 from 27.95/36.48 for Naive RAG to 31.81/40.77, showing that retrieval over decoupled memory units is more effective than retrieval over flat raw chunks, even with basic similarity matching.
Adding Stage I improves selection over groups and components, while Stage II improves uncertainty guided expansion to segments and messages.
Combining both stages gives the best trade-off, with the highest average BLEU/F1 and the lowest token usage. 

#### Group size upper bound analysis. 
We next study the upper bound on the number of memory components per group.
This parameter controls routing arity: a larger candidate set within each group makes decisive evidence harder to identify in dialogue memory with high semantic similarity, while an overly small group size scatters related facts.
Guided by a Fano style lower bound, which shows that routing error increases with candidate size when discriminative information is bounded, we choose 12 as a practical threshold and then validate it empirically.
Figure 3 (b) shows that this setting performs best, reaching 34.48 BLEU and 43.98 F1 with 4.48 components per group on average.
Larger groups weaken discrimination, while smaller groups fragment the hierarchy.
Full results and the detailed theoretical motivation are provided in Appendix C.1 and Appendix C.2 . 

Figure 3 : Ablation studies on LoCoMo with Qwen3-8B. (a) Retrieval-stage ablation summarising the effect of memory structuring, Stage I, and Stage II on average BLEU/F1 and token usage.
(b) Effect of the upper bound (UB) of memory components per group, showing average BLEU/F1 and the resulting average number of components per group. 

### 5.2 Retroactive Restructuring in Memory Construction 
Unlike standard RAG, where the retrieval corpus is usually fixed, agent memory evolves as new interactions arrive.
In xMemory, later insertions can trigger split or merge operations over high-level groups, thereby revising the assignment of previously created memory components.
We measure this effect with the dynamic reassignment ratio , defined as the fraction of existing components whose group assignment changes during later insertions. 

Figure 4 : Retroactive restructuring. Freezing high-level restructuring yields 0% reassignment and lower QA performance, while the full system performs substantial reassignment and achieves the best Avg. BLEU/F1. Figure 4 shows that such retroactive restructuring improves downstream QA.
Disabling both split and merge freezes the structure, yields 0% reassignment, and reduces average F1 to 38.59, whereas the full system reaches the highest reassignment ratio (44.91%) and the best average F1 (43.98).
The structure statistics in Appendix C.4 further show that split and merge play complementary roles: split enables revision by repartitioning broad groups, while merge prevents the high-level index from becoming unnecessarily fragmented.
These results support our claim that revisability is not merely an implementation detail, but a useful property for memory organisation under evolving evidence. 

### 5.3 Retrieval Efficiency and Cost Performance Trade-off 
Figure 5 : Evidence hit distribution by question category. Each subplot shows the proportions of retrieved blocks that are 1-hit, 2-hit, or multi-hit, comparing Naive RAG, RAG with pruning, and xMemory. Higher 2-hit and multi-hit proportions indicate denser evidence retrieval. #### Evidence density and coverage efficiency. 
To understand why xMemory improves answer quality while reducing inference-time context cost, we compare three retrieval settings on LoCoMo with Qwen3-8B: (1) Naive RAG with top- $20$ chunks; (2) RAG with the LLMLingua-2 pruning module [ 25 ] as in LightMem [ 6 ] ; and (3) xMemory. For each query, we remove stopwords from the reference answer and treat the remaining content words as answer evidence units. A retrieved block is counted as 1-hit , 2-hit , or multi-hit if it contains one, two, or at least three distinct answer evidence units, respectively. Figure 5 shows that xMemory retrieves denser evidence across all question categories, with consistently higher 2-hit and multi-hit proportions than both RAG baselines. This suggests that decoupling memory into finer-grained components helps concentrate answer-relevant evidence before retrieval, rather than leaving it dispersed across redundant raw chunks. By contrast, pruning shifts mass from 2-hit and multi-hit blocks toward 1-hit blocks, suggesting that post-retrieval compression can fragment entangled evidence even when the remaining context is broadly relevant. For example, on multi-hop questions, xMemory increases the 2-hit and multi-hit proportions to 13.14% and 12.19%, compared with 7.82% and 6.53% for Naive RAG. 

Table 3: Average evidence coverage efficiency on LoCoMo. Blocks denotes the average number of retrieved blocks needed to cover all answer evidence units, and Tokens denotes the corresponding token cost. Full category-level results are in Appendix C.3 . 
| Method | BLEU | F1 | Blocks $\downarrow$ | Tokens $\downarrow$ |
|---|---|---|---|---|
| Naive RAG | 27.95 | 36.48 | 10.81 | 1979.26 |
| RAG + Pruning | 26.55 | 34.58 | 13.31 | 1587.99 |
| xMemory | 34.48 | 43.98 | 5.66 | 974.56 | 

We further evaluate coverage efficiency by comparing how many retrieved blocks and tokens are needed to cover all answer evidence units. Table 3 shows that pruning reduces token cost relative to Naive RAG, but requires more blocks and yields lower accuracy, consistent with fragmented evidence after compression. In contrast, xMemory achieves the best BLEU/F1 while covering answer evidence with substantially fewer blocks and tokens. This suggests that xMemory improves not simply by retrieving less context, but by concentrating more answer-relevant evidence into a smaller retrieval budget. 

Figure 6 : Cost–performance trade-off on LoCoMo. Total token cost is plotted against average BLEU with Qwen3-8B. 
#### End-to-end cost–performance trade-off. 
The above analysis focuses on inference-time retrieval efficiency. We next examine whether this advantage remains after accounting for memory construction cost. Following the LightMem-style reporting setup [ 6 ] , we calculate construction tokens and compute total token cost as average construction cost plus average inference tokens per query multiplied by the corresponding query count. The exact statistics used for this analysis are reported in Appendix C.5 . 

As shown in Figure 6 , xMemory achieves the most favourable trade-off. Flat baselines such as Naive RAG and LightMem use relatively low or moderate token budgets, but obtain lower answer quality. Structured memory baselines improve over flat retrieval in some cases, but usually incur higher construction and inference costs. In contrast, xMemory attains the highest average BLEU while using a lower total token cost than Nemori, MemoryOS, and A-Mem. This suggests that the denser evidence retrieved by xMemory not only improves local coverage efficiency, but also translates into a better end-to-end efficiency–quality balance after amortising construction cost. 

## 6 Conclusion 
We presented xMemory, a retrieval framework that uses hierarchical organisation to address the
mismatch between agent memory and standard RAG assumptions. By disentangling highly correlated
memories into semantic components and retrieving top-down over the resulting hierarchy, xMemory
reduces redundancy while preserving temporally linked evidence. Across LoCoMo and PerLTQA,
xMemory improves answer quality with lower token cost and retrieves more evidence-dense contexts
than RAG baselines. These results suggest that effective agent memory should not only retrieve or
compress past interactions, but also reorganise them into evidence-oriented structures that make
subtle distinctions easier to access. We hope xMemory provides a useful step toward more adaptive
and efficient memory systems for long-horizon LLM agents. 

## Appendix 
A  Additional Method Details . A A.1 From Raw Messages to Segments and Components . A.1 A.2 Detailed Structure Maintenance . A.2 A.3 Detailed Retrieval Implementation . A.3 A.4 Pseudo-code of the Full Pipeline . A.4 B  Implementation Setup . B C  More Experiment Results . C.1 C.1 Detailed Ablation Results . C.1 C.2 Theoretical Motivation of Branching Factor . C.2 C.3 Evidence Density under RAG and Pruning Effect . C.3 C.4 Retroactive Restructuring in Memory Construction . C.4 C.5 Additional Cost–Performance Statistics . C.5 D  Case Study: Decoupling before Aggregation . D E  Limitations . E F  Broader Impact Statement . F G  Prompt Design . G 

## Appendix A Additional Method Details 
This appendix provides implementation details omitted from the main text, including segment construction, memory component extraction, dynamic structure maintenance, and retrieval-time uncertainty estimation. 

### A.1 From Raw Messages to Segments and Components 
#### Segment construction. 
The interaction history is first partitioned into contiguous segments , each intended to capture a coherent local event. In practice, segmentation is performed incrementally over the message stream. A new incoming message is attached to the current segment when it remains part of the same local interaction event, and starts a new segment otherwise. This decision is based on local semantic continuity, including topical consistency, temporal continuity, and explicit discourse shifts. The resulting segments preserve intact contextual evidence that may later be needed for reconstruction. 

#### Memory component extraction. 
Given a segment, xMemory uses an LLM to extract one or more memory components . Each component is a concise structured unit representing a reusable fact, constraint, attribute, preference, relation, or state update expressed in the segment. The extraction prompt instructs the LLM to decompose a segment into minimal evidence units that are likely to be useful for future question answering, while avoiding unnecessary duplication across components from the same segment. 

Each component is stored together with (1) its textual description, (2) an embedding for retrieval and grouping, and (3) a pointer to its source segment. This design allows the memory structure to operate over fine-grained evidence units while retaining access to the original local context. 

#### Component granularity. 
We aim for components that are finer-grained than segments but still semantically self-contained. In particular, a component should isolate a single reusable piece of evidence whenever possible, rather than conflate multiple loosely related facts. This granularity is important because highly similar segments often differ only in a small but answer-critical detail. Extracting such details as separate components makes them directly retrievable at the high level. 

### A.2 Detailed Structure Maintenance 
The main text introduces a guidance objective for organising components into groups and states that the memory structure is maintained incrementally. We provide more details here. 

#### Attach operation. 
Suppose a new memory component with embedding $\mathbf{x}$ arrives. Let $\boldsymbol{\mu}_{k}$ denote the centroid embedding of group $k$ . We first identify the nearest group 

$k^{\star}=\arg\max_{1\leq k\leq K}\cos(\mathbf{x},\boldsymbol{\mu}_{k}).$ 
If the similarity to this group exceeds a threshold $\tau_{\mathrm{attach}}$ , the component is attached to group $k^{\star}$ ; otherwise a new group is created. The threshold controls whether the current organisation is considered sufficiently expressive for the incoming evidence. 

#### Split triggers. 
A group is considered for splitting when it becomes too broad to serve as a useful high-level access unit. In our implementation, this happens when the group size exceeds a predefined threshold. We generate candidate partitions using graph-based local clustering on component embeddings: components are connected if their pairwise similarity exceeds a fixed threshold, and the resulting connected components form candidate clusters. A size-based fallback partition is used when necessary. Among these candidate partitions, we select the split that yields the largest improvement in Eq. ( 1 ). 

#### Merge triggers. 
A group is considered for merging when it contains only a single memory component and is therefore unlikely to provide a stable high-level access unit on its own. Candidate merge targets are drawn from its nearest neighbouring groups in centroid space, and the merge with the largest improvement in Eq. ( 1 ) is selected. 

#### Maintenance schedule. 
The attach operation is applied online whenever a new component is created. Split and merge are applied periodically, or when the arrival of new components causes local structural statistics to cross the corresponding thresholds. This makes the memory structure revisable rather than fixed: later observations can reorganise earlier evidence when better relations become apparent. 

#### kNN link updates. 
In addition to group membership, xMemory maintains top- $k$ nearest-neighbour links among groups and components in embedding space. These links are updated whenever new components are added and whenever split or merge operations alter the local structure. To avoid global recomputation after every update, kNN maintenance can be restricted to the affected neighbourhood. 

#### Complexity. 
The component-to-group organisation keeps high-level retrieval efficient by reducing the number of units examined at coarse stages. Dynamic maintenance introduces additional cost, but this cost is amortised over memory updates and is confined to local structural revisions rather than full reconstruction of the memory structure. In practice, attach is inexpensive, while split and merge are triggered much less frequently. 

### A.3 Detailed Retrieval Implementation 
This section provides details omitted from the main text for candidate generation, backbone selection, and uncertainty-based expansion. 

#### Initial candidate generation. 
Given a query $q$ , we first embed the query and retrieve a candidate set of groups and memory components from the memory structure. Candidate generation is performed independently at the group level and the component level using embedding similarity. The union of these candidates forms the high-level candidate set $V$ used in Stage I. This design allows retrieval to enter the search space both through coarse semantic regions and through directly matched fine-grained evidence units. 

#### Backbone selection. 
Stage I selects a compact set of complementary high-level units by balancing query relevance and structural coverage, as defined in Eq. ( 4 ). In practice, the procedure is greedy. At each step, the system recomputes the marginal gain of each remaining candidate under the current selected set $R$ , adds the best-scoring candidate, and terminates when the candidate set is exhausted. 

The coverage term is defined over local kNN neighbourhoods rather than the full graph, which keeps the computation sparse and prevents the selected set from collapsing into a single dense region of near-duplicate evidence. 

#### Hierarchy-aware refinement. 
Although Eq. ( 4 ) is written over a generic candidate set, we apply it hierarchically in practice. We first select a compact set of groups, then restrict attention to the components associated with those groups, and finally apply the same selection principle again to obtain the component-level evidence backbone. This reduces search cost and encourages diversity at both levels. 

#### Segment expansion. 
Each selected memory component points back to its source segment. Stage II first gathers the linked segments of the selected components and forms a coarse context consisting of the selected groups, component descriptions, and candidate segments. Segments are then considered according to their marginal uncertainty reduction. A segment is added only when it further reduces the reader’s uncertainty under the current context. 

#### Message expansion. 
Once a segment has been admitted, its constituent messages become eligible for finer-grained expansion. This allows the system to reveal only the most useful parts of a segment rather than always including the full span. Message-level expansion follows the same principle: a message is added only when it provides additional uncertainty reduction beyond the current context. 

#### Uncertainty estimation. 
The main text uses $U(C,q)$ to denote the reader’s uncertainty under context $C$ and query $q$ . In our implementation, when the reader model exposes token-level predictive distributions, we instantiate $U(C,q)$ as the entropy of the next-token answer distribution under the current context. This provides a scalar proxy for how uncertain the reader remains about the answer after seeing $C$ . 

When the reader model does not expose token-level predictive uncertainty, we estimate $U(\cdot)$ using a proxy model that provides token-level logits. The proxy model receives the same query and context, and its predictive entropy is used only for expansion decisions; the final answer is still generated by the designated reader model. This separation allows the retrieval policy to remain uncertainty-aware even for black-box or API-based readers. 

#### Stopping rule. 
Stage II terminates when no remaining candidate segment or message yields positive marginal uncertainty reduction. This prevents unnecessary expansion into redundant raw text after the reader’s uncertainty can no longer be further reduced by available candidates. 

### A.4 Pseudo-code of the Full Pipeline 
For completeness, we summarise the full pipeline below. 

Algorithm 1 xMemory Input: Interaction history $H=\{m_{1},\dots,m_{T}\}$ , query $q$ , token budget $B$ 
Output: Retrieved context $C$ 
Partition $H$ into segments; 
Extract memory components from each segment; 
Organise components into groups and build kNN links; 
foreach new component arrival do 
Attach to nearest compatible group or create a new group; 
if a group becomes too large or incoherent then 
Split using Eq. ( 1 ); 
if a group becomes too small or isolated, such as only including one memory component then 
Merge using Eq. ( 1 ); 
Retrieve candidate groups and components for query $q$ ; 
Select a compact high-level evidence backbone using Eq. ( 4 ); 
Initialise coarse context $C$ from selected groups and components; 
Gather candidate linked segments; 
foreach candidate segment $s$ in ranked order do 
if $\Delta U(s\mid C,q)>0$ then 
Add $s$ to $C$ ; 
foreach message $m$ in $s$ do 
if $\Delta U(m\mid C,q)>0$ then 
Add $m$ to $C$ ; 
return $C$ ; 

## Appendix B Implementation Setup 
#### xMemory hyperparameters. 
Unless otherwise specified, we use a group size cap of $12$ memory components, an attachment threshold of $0.6$ , a post-split clustering threshold of $0.65$ , and a merge threshold of $0.65$ across all datasets and backbone models. The attachment threshold controls whether a newly created component is assigned to an existing group, while the post-split clustering threshold controls the granularity of groups formed after a split operation. The merge threshold controls when a small or weakly separated group should be merged into a neighbouring group. Additionally, following prior structured retrieval [ 17 , 26 ] and agent-memory systems [ 8 ] , we set the kNN neighbourhood size to $10$ and the Stage I candidate pool size to $20$ . Experiments with open-source models are run on an NVIDIA A100 80GB GPU. 

#### Hyperparameter sensitivity. 
We evaluate the sensitivity of xMemory to the main structure-update thresholds on LoCoMo using Qwen3-8B for both memory construction and answer generation. For each experiment, we vary one threshold while keeping all other hyperparameters fixed. As shown in Table 4 , the default attachment threshold of $0.6$ , post-split clustering threshold of $0.65$ , and merge threshold of $0.65$ achieve the best average BLEU and F1 in their respective sensitivity groups. The method remains relatively stable across nearby values, suggesting that its performance does not depend on a narrow threshold choice. Lower attachment thresholds may attach components too aggressively, while higher thresholds make the structure more conservative. Similarly, lower post-split thresholds may produce overly coarse groups, whereas higher thresholds may over-fragment related components. For merging, both lower and higher thresholds lead to weaker average performance, indicating that an intermediate value better preserves the balance between structural compactness and semantic separation. 

Table 4: Sensitivity analysis of the main structure-update thresholds on LoCoMo using Qwen3-8B. We vary one threshold at a time while keeping all other hyperparameters fixed. Results are reported as BLEU/F1, and the default values are marked in gray. 
| Threshold | Value | Multi-hop | Temporal | Open-domain | Single-hop | Average |
|---|---|---|---|---|---|---|
| Attachment | $0.5$ | 25.36 / 37.29 | 28.13 / 35.38 | 14.97 / 19.12 | 39.86 / 49.65 | 33.21 / 42.51 |
| Attachment | $0.6$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Attachment | $0.7$ | 25.69 / 38.02 | 27.56 / 35.71 | 15.27 / 20.02 | 40.09 / 49.81 | 33.29 / 42.85 |
| Attachment | $0.8$ | 24.95 / 36.66 | 27.35 / 35.65 | 14.20 / 18.43 | 39.56 / 49.42 | 32.76 / 42.28 |
| Post-split clustering | $0.55$ | 26.82 / 37.91 | 28.82 / 36.78 | 14.59 / 20.06 | 39.10 / 49.20 | 33.18 / 42.73 |
| Post-split clustering | $0.65$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Post-split clustering | $0.75$ | 26.80 / 38.22 | 28.85 / 36.27 | 14.06 / 19.79 | 39.86 / 50.51 | 33.57 / 43.37 |
| Merge | $0.6$ | 26.34 / 37.21 | 28.65 / 36.51 | 14.88 / 19.40 | 39.70 / 49.21 | 33.40 / 42.51 |
| Merge | $0.65$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Merge | $0.7$ | 26.05 / 37.10 | 28.23 / 35.78 | 15.19 / 19.98 | 39.34 / 48.80 | 33.08 / 42.14 |
| Merge | $0.75$ | 25.43 / 36.16 | 27.83 / 35.37 | 14.59 / 19.68 | 39.19 / 48.21 | 32.77 / 41.55 | 

#### Existing assets and licenses. 
We use existing datasets, models, and baseline methods only for research evaluation. LoCoMo and PerLTQA are credited through their original papers in Section 4.1. PerLTQA is released under the CC BY-NC 4.0 license for non-commercial research use. LoCoMo is released with its accompanying data and code repository; we follow the terms provided by the dataset authors. We use Qwen3-8B, Llama-3.1-8B-Instruct, GPT-5 nano, GPT-4.1-mini, and text-embedding-3-small according to their respective model licenses or API terms. Baseline methods are credited through their original papers, and any reused code in the released package follows the corresponding licenses and attribution requirements. 

## Appendix C More Experiment Results 
### C.1 Detailed Ablation Results 
Table 5 reports the full category-level ablation results for the retrieval design on LoCoMo with Qwen3-8B.
The results confirm that memory structuring alone already provides a substantially stronger retrieval basis than Naive RAG, and that both Stage I and Stage II contribute further improvements from complementary directions.
Stage I mainly improves high-level evidence selection while reducing token usage, whereas Stage II contributes stronger gains in answer quality by uncertainty-guided expansion over segments and messages.
The full system achieves the best overall trade-off across performance and inference-time token cost. 

Table 5: Ablation on LoCoMo with Qwen3-8B. We report BLEU, F1, and Token/query (lower is better). Memory-only uses the full memory structure but replaces both retrieval stages with basic similarity retrieval. +Stage I adds group and component selection. +Stage II adds uncertainty-based segment and message expansion. Ours (Full) combines both stages. 
| Setting | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Token |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | /query |
| Naive RAG | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 8633.28 |
| Memory-only | 24.48 | 35.41 | 27.28 | 34.14 | 13.20 | 17.75 | 38.19 | 47.73 | 31.81 | 40.77 | 7235.56 |
| +Stage I | 26.55 | 38.02 | 28.08 | 35.72 | 14.30 | 19.75 | 38.36 | 45.79 | 32.55 | 40.64 | 6320.72 |
| +Stage II | 26.64 | 37.03 | 28.92 | 37.09 | 14.10 | 20.43 | 39.28 | 49.01 | 33.23 | 42.55 | 6556.58 |
| xMemory (Full) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 4711.29 | 

### C.2 Theoretical Motivation of Branching Factor in Hierarchical Dialogue Summarization 
#### C.2.1 Motivation and Fano Inequality 
Our hierarchy performs top-down retrieval, in which key subroutines repeatedly route to a relevant unit by selecting from a candidate set (e.g., a group/memory component relevant to the current query context). In high-similarity dialogue streams, the observable signal used for routing (summaries/embeddings/LLM scores) can be inherently weak at discriminating among many near-duplicate candidates. This subsection summarises a standard information-theoretic implication: with bounded discriminative information, the error of a multi-way routing decision cannot be made arbitrarily small as the candidate set grows. 

Consider one such routing decision that must identify the correct option among $n_{k}$ candidates within a group on the component–group level. Let $Z\in\{1,\dots,n_{k}\}$ be the (unknown) index of the correct candidate, and let $O$ denote the observable evidence (e.g., the group summary derived from its constituent components and the query/context representations) used for routing. Any routing rule outputs $\hat{Z}(O)$ with error probability $p_{e}=\Pr[\hat{Z}\neq Z]$ . A classical result (Fano’s inequality) implies 

$p_{e}\;\geq\;1-\frac{I(Z;O)+1}{\log_{2}n_{k}},$ (6) 

where $I(Z;O)$ denotes the mutual information between the routing evidence $O$ (derived from the query/context and stored representations) and the correct candidate index $Z$ . In our setting, candidates within the same group are often near-duplicates, and the evidence is produced from compressed LLM representations (with additional noise from imperfect assignments). As a result, the discriminative information available for distinguishing among candidates is bounded, i.e., $I(Z;O)$ is small. By Fano’s inequality, a bounded $I(Z;O)$ implies a non-trivial lower bound on the routing error that increases with $\log n_{k}$ . Therefore, to achieve a low misrouting rate (small $p_{e}$ ), it is necessary to control the candidate set size $n_{k}$ . This aligns with the practical intuition: when many candidates are highly similar, identifying the source becomes close to guessing unless we reduce the arity of the routing problem. 

#### C.2.2 Connection to Metric Designing 
Equation ( 6 ) shows that if $I(Z;O)$ is bounded (as expected when many candidates are highly similar), then increasing $n_{k}$ necessarily increases a lower bound on the misrouting probability. 

In our group partition $P=\{C_{k}\}_{k=1}^{K}$ of $N$ component nodes with $n_{k}=|C_{k}|$ , the typical within-group candidate set size directly governs the arity of routing within a group. Eq. (2) estimates the expected within-group scanning cost as
$E[n_{\mathrm{cluster}}]=\frac{1}{N}\sum_{k=1}^{K}n_{k}^{2}$ ,
and defines
$\mathrm{SparsityScore}(P)=\frac{N^{2}}{K\sum_{k=1}^{K}n_{k}^{2}}$ .
Maximising $\mathrm{SparsityScore}(P)$ thus controls the typical within-group candidate size (and prevents extremely large groups), which is precisely the regime where the lower bound in Eq. ( 6 ) becomes prohibitive. This provides a theoretical motivation for balancing group sizes: it limits unavoidable routing errors under bounded discriminative evidence in high-similarity dialogue memory. 

Table 6: Effect of the group size cap on LoCoMo (Qwen3-8B). We vary the upper bound of memory component nodes per group and report BLEU/F1 by question category and the average, together with resulting structure statistics. 
| Upper bound | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | # Com. | # Groups | Avg. com. per group |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | | | |
| 14 | 26.31 | 37.44 | 28.67 | 36.33 | 13.78 | 18.41 | 39.43 | 48.57 | 33.19 | 42.10 | 2861 | 383 | 7.47 |
| 12 | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 2879 | 642 | 4.48 |
| 10 | 26.52 | 37.62 | 28.93 | 36.78 | 14.12 | 18.02 | 39.31 | 49.66 | 33.23 | 42.80 | 2932 | 805 | 3.64 |
| 8 | 25.01 | 36.31 | 27.46 | 35.24 | 12.91 | 17.82 | 38.49 | 47.81 | 32.13 | 41.21 | 2862 | 1111 | 2.58 | 

#### C.2.3 Fano-style Lower Bound and optimal $n_{k}$ in hierarchical structure. 
In this subsection, we use the Fano-style lower bound to guide us to find the optimal $n_{k}$ . 

Theorem C.1 . Let $Z\in\{1,\dots,n_{k}\}$ denote the (unknown) correct index and let $O$ be the observable evidence used to infer $Z$ .
For any estimator $\hat{Z}=g(O)$ with error probability $p_{e}=\Pr[\hat{Z}\neq Z]$ , 

$H(Z\mid O)\leq h(p_{e})+p_{e}\log_{2}(n_{k}-1),$ (7) 
where $h(\cdot)$ is the binary entropy function.
In particular, if $Z$ is uniform on $\{1,\dots,k\}$ , then 

$p_{e}\geq 1-\frac{I(Z;O)+1}{\log_{2}n_{k}}.$ (8) 

Proof. Equation ( 7 ) is the standard form of Fano’s inequality.
Using $I(Z;O)=H(Z)-H(Z\mid O)$ and rearranging yields 

$H(Z)-I(Z;O)\leq h(p_{e})+p_{e}\log_{2}(n_{k}-1).$ 
Since $h(p_{e})\leq 1$ and $\log_{2}(n_{k}-1)\leq\log_{2}n_{k}$ , we have 

$H(Z)-I(Z;O)\leq 1+p_{e}\log_{2}n_{k}.$ 
If $Z$ is uniform, then $H(Z)=\log_{2}n_{k}$ , hence 

$\log_{2}n_{k}-I(Z;O)\leq 1+p_{e}\log_{2}n_{k}\quad\Rightarrow\quad p_{e}\geq 1-\frac{I(Z;O)+1}{\log_{2}n_{k}},$ 
which is ( 8 ).
∎ 

Corollary C.2 (Admissible candidate set size under bounded discriminability) . Assume the routing evidence has bounded discriminative information $I(Z;O)\leq B$ (in bits).
If we require $p_{e}\leq\varepsilon$ for some $\varepsilon\in(0,1)$ , then any feasible $n_{k}$ must satisfy 

$\log_{2}n_{k}\leq\frac{B+1}{1-\varepsilon}\quad\Longrightarrow\quad n_{k}\leq 2^{\frac{B+1}{1-\varepsilon}}.$ (9) 

Proof. Rearrange ( 8 ) and substitute $I(Z;O)\leq B$ .
∎ 

To instantiate Corollary C.2 , we need a conservative upper bound $B$ on the mutual information $I(Z;O)$ between the routing evidence and the correct candidate index. Within a group of near-duplicate components, the summary signal $O$ carries only a few bits of discriminative information beyond what the components share; we therefore adopt $B=2$ bits, an upper-bounding assumption that lets an oracle perfectly distinguish at most $2^{B}=4$ candidates without further side information. With a routing accuracy target of $\alpha=1-\varepsilon=0.85$ , Corollary C.2 yields 

$n_{k}\;\leq\;2^{(B+1)/\alpha}\;=\;2^{3.529}\;\approx\;11.5,$ 
which we round to $n_{k}^{\max}=12$ as the split threshold in our implementation. 

This information-theoretic prediction is corroborated empirically. Table 6 sweeps the cap from $8$ to $14$ on LoCoMo with Qwen3-8B and shows that $n_{k}^{\max}=12$ achieves the best BLEU/F1 in every question category and the best average ( $34.48/43.98$ ). Caps above $12$ (e.g., $14$ ) reduce performance because larger groups exceed the routing-discriminability budget predicted by Fano, while caps below $12$ (e.g., $10$ or $8$ ) over-fragment the hierarchy and weaken multi-fact coverage. 

The actual average branching factor under the cap of $12$ is $\approx 4.5$ components per group. The cap is a ceiling rather than a target: the SparsityScore + SemScore objective in Eq. ( 1 ) produces a distribution of group sizes well concentrated below $n_{k}^{\max}$ , with only the largest groups approaching the Fano-admissible limit. The two mechanisms are complementary: Fano supplies a worst-case ceiling that prevents pathologically large groups, while the objective handles fine-grained sizing within the safe regime. 

### C.3 Full Performance in Evidence Density under RAG and Pruning Effect 
Table 7 provides the detailed performance and coverage statistics for the three settings on LoCoMo with Qwen3-8B.
RAG with pruning shows mixed behaviour across categories: while it slightly improves BLEU on multi-hop and open-domain questions, it reduces F1 and consistently underperforms Naive RAG on single-hop and the overall average.
This is consistent with Figure 5 , where pruning shifts retrieved blocks from 2-hit and multi-hit toward 1-hit, suggesting that compression often discards answer-bearing details.
In contrast, xMemory improves both BLEU and F1 in every category, with particularly large gains on temporal and single-hop questions, and achieves the highest overall average.
It also covers answer evidence more efficiently, requiring fewer blocks for full coverage (5.66 vs. 10.81 and 13.31) and substantially lower coverage token cost (974.56 vs. 1979.26 and 1587.99), indicating more answer-sufficient retrieval under a tighter budget. 

Table 7: Expanded results for evidence density and coverage efficiency on LoCoMo (Qwen3-8B). We report BLEU and F1 for each question category and the average. Avg. blocks for coverage is the average number of retrieved blocks required to cover all answer content tokens, and Cover token cost/query is the corresponding token cost (lower is better). 
| Framework | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Avg. blocks $\downarrow$ for coverage | Avg. tokens $\downarrow$ for coverage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | | |
| Naive RAG | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 10.81 | 1979.26 |
| RAG + Pruning | 23.81 | 33.58 | 16.53 | 23.33 | 12.92 | 16.22 | 32.85 | 41.23 | 26.55 | 34.58 | 13.31 | 1587.99 |
| xMemory (Ours) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 5.66 | 974.56 | 

### C.4 Full Performance of Retroactive Restructuring in Memory Construction 
#### Extended results. 
Table 8 provides category-level QA results together with the dynamic reassignment ratio for different construction settings.
Table 9 reports the resulting numbers of group and memory component nodes. 

Table 8: Extended results for retroactive restructuring on LoCoMo (Qwen3-8B). We report BLEU/F1 by question category and the average, together with the dynamic reassignment ratio under each construction setting. 
| Setting | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Reassign ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | |
| w/o merge&split | 24.01 | 34.35 | 28.24 | 34.90 | 10.97 | 14.04 | 37.24 | 44.23 | 31.30 | 38.59 | 0.00% |
| w/o split | 24.46 | 35.46 | 28.55 | 34.77 | 11.61 | 15.75 | 37.69 | 44.79 | 31.73 | 39.18 | 17.33% |
| w/o merge | 24.81 | 35.46 | 29.68 | 35.99 | 13.09 | 18.09 | 38.45 | 46.16 | 32.54 | 40.33 | 26.23% |
| xMemory (Full) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 44.91 % | 

Table 9: Structure statistics under different construction settings. We report the resulting numbers of group and memory component nodes. 
| Setting | #Groups | #Components |
|---|---|---|
| w/o merge&split | 1114 | 2876 |
| w/o split | 651 | 2897 |
| w/o merge | 1122 | 2928 |
| Full | 642 | 2879 | 

#### Summary. 
Disabling both operators yields a static hierarchy with 0% reassignment and the lowest overall accuracy.
Allowing split or merge enables retroactive reassignment and improves QA, while the full system achieves the highest reassignment ratio and the best accuracy across all categories.
Split accounts for a larger share of reassignment, whereas merge is important for consolidating redundant groups and producing a compact high-level organisation, as reflected by the reduced number of groups under the full setting. 

### C.5 Additional Cost–Performance Statistics 
Table 10 reports the token and performance statistics used in Figure 6 . Following the LightMem-style reporting setup [ 6 ] , We report the average construction cost and inference-time token cost per query, and average BLEU/F1 on LoCoMo with Qwen3-8B. Methods marked with F are flat retrieval baselines, and methods marked with S are structured memory baselines. The table shows that xMemory introduces moderate construction overhead compared with Nemori, but substantially reduces inference-time token cost while achieving the highest BLEU and F1. 

Table 10: Token and performance statistics for the cost–performance analysis on LoCoMo with Qwen3-8B. Construction Token denotes the memory construction cost in thousands of tokens, following the LightMem-style reporting setup.
Token/query denotes the average inference-time token cost per query.
Methods marked with F are flat retrieval baselines, and methods marked with S are structured memory baselines. 
| Method | Construction Token (k) | Token /query | Avg BLEU | Avg F1 |
|---|---|---|---|---|
| Full Memory F | 0.00 | 18535.90 | 25.83 | 33.54 |
| Naive RAG F | 0.00 | 8633.28 | 27.95 | 36.48 |
| LightMem F | 125.95 | 5545.35 | 26.04 | 33.66 |
| Nemori S | 381.29 | 7754.66 | 31.44 | 40.88 |
| A-Mem S | 1008.55 | 9103.46 | 27.84 | 37.13 |
| MemoryOS S | 481.89 | 7234.66 | 29.20 | 33.76 |
| xMemory (Ours) | 421.91 | 4711.29 | 34.48 | 43.98 | 

## Appendix D Case Study: Decoupling before Aggregation 
To illustrate the memory constructed by xMemory, Figure 7 shows a qualitative example from LoCoMo. The query asks: “When did Gina lose her job at DoorDash?” , whose gold answer is “January 2023.” The original memory stream contains several related events: Gina mentions losing her DoorDash job in January, later refers again to the job loss, and subsequently discusses opening and promoting an online clothing store. The challenge is therefore not that relevant information is missing, but that the decisive temporal evidence is embedded within a cluster of highly similar memories. 

The left side of Figure 7 shows how flat similarity-based retrieval behaves over this raw memory stream. Since later memories are semantically close to the query, top- $k$ retrieval selects broadly relevant memories about Gina’s job loss and business transition. However, these memories mix the original job-loss event with its later consequences, so the temporal anchor is not clearly isolated and the reader produces a vague answer. 

Figure 7 : Case study on LoCoMo. The query asks “When did Gina lose her job at DoorDash?” The original memory stream contains several similar events about Gina’s DoorDash job loss and later clothing-store transition. Flat similarity retrieval selects broadly relevant memories from this cluster, but mixes the original job-loss event with later consequences. In contrast, xMemory organises the same history into a hierarchy: a group provides coarse access to the relevant memory region, components separate the DoorDash job-loss fact from related business-transition facts, and the linked source segment preserves the January evidence needed for answer generation. The right side of Figure 7 illustrates how xMemory represents the same evidence through its hierarchy. The group provides compact access to Gina’s employment and business-transition memories. Within this group, separate memory components distinguish related but different facts, such as Gina’s prior DoorDash job and her later online clothing store. The selected component then points back to the source segment, where the January interaction provides the original local context and temporal evidence. 

This example illustrates why the hierarchy is not merely a compressed summary of the raw history. Groups provide coarse access to related evidence regions, components preserve distinctions among similar events, and source-linked segments retain the original context needed for final answer generation. 

## Appendix E Limitations 
This work focuses on retrieval and memory organisation for long-term agent memory, and its empirical evaluation is conducted on LoCoMo and PerLTQA. Although these benchmarks cover multi-session dialogue and personalised long-term memory, they do not exhaust all possible agent-memory settings. We therefore view extending the evaluation to broader agentic settings as an important direction for future work. 

xMemory also introduces additional memory-construction cost because it extracts memory components and maintains a revisable hierarchy. Our experiments include an end-to-end cost–performance analysis that accounts for construction and inference tokens, but the practical trade-off may depend on the frequency of memory updates and future queries. In applications with very few queries after memory construction, simpler retrieval methods may be preferable. 

Finally, the current implementation relies on LLM-generated memory components and summaries. While the structure is designed to reduce redundancy and preserve links to source segments, errors in component extraction may still affect downstream retrieval. Future work could investigate more robust extraction, verification, and privacy-preserving memory maintenance. 

## Appendix F Broader Impact Statement 
This work advances agent-memory retrieval for long-horizon interactions by reducing redundant context while preserving temporally linked evidence. It may improve the reliability and efficiency of applications such as personal assistants, long-term dialogue systems, and multi-session decision-support tools, while reducing inference cost through lower token usage. 

Potential risks include privacy leakage, unintended retention of sensitive user information, and harmful reliance on outdated or incorrect memories when deployed with real user data. More effective memory retrieval may also increase the importance of responsible memory management, since retrieved information can influence downstream agent behaviour. Our work does not introduce new data collection and is evaluated on existing benchmarks, but practical deployments should incorporate user consent, data minimisation, access control, retention and deletion policies, and mechanisms for users to inspect, correct, or override stored memories. Overall, we do not anticipate societal impacts beyond those commonly associated with retrieval-augmented LLM systems, but responsible use requires careful privacy and safety safeguards. 

## Appendix G Prompt Design 
In this section, we present the specific prompts used for the experiments in Section 4.1 . 

### G.1 Memory Structure Management 
This appendix lists the prompts used to construct our hierarchical memory from fine to coarse granularity.
We first apply a boundary detector to segment the dialogue stream into coherent segments.
For each segment, we generate an episodic memory record with a title, third-person narrative content, and an explicit timestamp.
We then distill high-value, persistent memory components from accumulated segments to form reusable long-term knowledge, filtering out transient conversation details.
Finally, we summarise clusters of related memory component statements into concise group descriptions that serve as stable high-level indices for structure management and retrieval. 

### G.2 Answer Generation 
We provide dataset-specific answer generation prompts to match the distinct answer formats and evaluation protocols of LoCoMo and PerLTQA.
For LoCoMo, the prompt enforces short phrase-style outputs and explicit handling of temporal reasoning by resolving relative time expressions using memory timestamps.
For PerLTQA, the prompt requests a single complete sentence and prioritises explicit factual attributes from the memory store, resolving conflicts by recency.
Importantly, to ensure fair comparison, we keep the final answer prompt identical across different baselines within each dataset.