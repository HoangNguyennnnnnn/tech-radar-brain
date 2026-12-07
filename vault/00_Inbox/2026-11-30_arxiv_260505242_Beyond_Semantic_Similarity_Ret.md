---
type: paper
created: 2026-11-30
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2605.05242
arxiv: '2605.05242'
authors:
- Zhuofeng Li
- Haoxiang Zhang
- Cong Wei
- Pan Lu
- Ping Nie
- Yi Lu
- Yuyang Bai
- Shangbin Feng
- Hangxiao Zhu
- Ming Zhong
- Yuyu Zhang
- Jianwen Xie
- Yejin Choi
- James Zou
- Jiawei Han
- Wenhu Chen
- Jimmy Lin
- Dongfu Jiang
- Yu Zhang
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-06'
ingested_hash: f4061a161c8a20596b74de57ba640245a03bcc4d
---

# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction

> Nguồn: https://arxiv.org/abs/2605.05242 · arXiv:2605.05242
> Zhuofeng Li, Haoxiang Zhang, Cong Wei, Pan Lu, Ping Nie, Yi Lu, Yuyang Bai, Shangbin Feng, Hangxiao Zhu, Ming Zhong, Yuyu Zhang, Jianwen Xie, Yejin Choi, James Zou, Jiawei Han, Wenhu Chen, Jimmy Lin, Dongfu Jiang, Yu Zhang · 2026-05-03

## Abstract

Modern retrieval systems, whether lexical or semantic, expose a corpus through a fixed similarity interface that compresses access into a single top-k retrieval step before reasoning. This abstraction is efficient, but for agentic search, it becomes a bottleneck: exact lexical constraints, sparse clue conjunctions, local context checks, and multi-step hypothesis refinement are difficult to implement by calling a conventional off-the-shelf retriever, and evidence filtered out early cannot be recovered by stronger downstream reasoning. Agentic tasks further exacerbate this limitation because they require agents to orchestrate multiple steps, including discovering intermediate entities, combining weak clues, and revising the plan after observing partial evidence. To tackle the limitation, we study direct corpus interaction (DCI), where an agent searches the raw corpus directly with general-purpose terminal tools (e.g., grep, file reads, shell commands, lightweight scripts), without any embedding model, vector index, or retrieval API. This approach requires no offline indexing and adapts naturally to evolving local corpora. Across IR benchmarks and end-to-end agentic search tasks, this simple setup substantially outperforms strong sparse, dense, and reranking baselines on several BRIGHT and BEIR datasets, and attains strong accuracy on BrowseComp-Plus and multi-hop QA without relying on any conventional semantic retriever. Our results indicate that as language agents become stronger, retrieval quality depends not only on reasoning ability but also on the resolution of the interface through which the model interacts with the corpus, with which DCI opens a broader interface-design space for agentic search.

## Toàn văn (arXiv HTML)

Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction 
Zhuofeng Li Haoxiang Zhang Cong Wei Pan Lu Ping Nie Affiliation: Texas A&M University University of Waterloo UC San Diego Stanford University Yi Lu Yuyang Bai Shangbin Feng Hangxiao Zhu Ming Zhong Yuyu Zhang Jianwen Xie Yejin Choi James Zou Jiawei Han Wenhu Chen Jimmy Lin Affiliation: Texas A&M University University of Waterloo UC San Diego Stanford University Affiliation: University of Washington University of Illinois Urbana-Champaign Verdent AI Lambda Dongfu Jiang Yu Zhang 

https://github.com/DCI-Agent/DCI-Agent-Lite 

Figure 1: Pareto frontier of performance vs. cost on BrowseComp-Plus, comparing two paradigms: retrieval ( Qwen3-Embed-8B retriever) and our proposed direct corpus interaction (two DCI-Agents $\bigstar$ and $\bigstar$ )
. The x-axis shows the estimated API cost over the entire evaluation set. † † footnotetext: $\dagger$ : Project Leads. * : Core Contributors. 🖂: Corresponding Authors. ## 1 Introduction 
“The medium shapes and controls the scale and form of human association and action.” 
— Marshall McLuhan 

For language agents, retrieval serves as the primary interface through which external corpora are accessed and perceived. This interface underpins a wide range of applications, including retrieval-augmented generation ( Lewis et al., 2020 ; Gao et al., 2023 ; Singh et al., 2025 ) , open-domain question answering ( Trivedi et al., 2022 ; Press et al., 2023 ) , and deep research ( Wei et al., 2025 ; Chen et al., 2025b ) . In standard retrieval-augmented pipelines, documents are chunked, indexed, and filtered into a top- $k$ candidate set using well-established sparse ( Robertson et al., 1994 ) or dense ( Karpukhin et al., 2020 ) techniques before downstream reasoning begins. 

Entering the agentic era, retrieval agents ( Zhai, 2025 ) can iteratively plan, reformulate queries, and read, enabling more complex multi-round search behaviors ( Jin et al., 2025 ; Jiang et al., 2025 ; Team et al., 2025b ; Team et al., 2025a ; Li et al., 2026b ) . However, this increased flexibility is still constrained by a fixed, off-the-shelf retrieval interface that exposes only a top- $k$ slice of the corpus at each step.
This limitation becomes more pronounced in emerging benchmarks such as BrowseComp-Plus ( Chen et al., 2025b ) , which require agents to compose many actions (e.g., discovering intermediate entities, aggregating sparse clues, enforcing exact lexical constraints, and revising search plans after inspecting local context). Under such demands, restricted evidence exposure hinders effective exploration. As a result, performance bottlenecks arise not only from post-retrieval reasoning but from the retrieval interface itself. 

To overcome the bottleneck, in this paper, we position direct corpus interaction (DCI) as a new retrieval interface for agentic search. Instead of querying a conventional semantic retriever or retrieval API, the agent searches the raw corpus directly using general-purpose terminal tools such as grep , simple file reads, shell commands, and lightweight scripts. No off-the-shelf embedding model, vector index, or top- $k$ interface mediates access: the entire corpus remains available, and semantic interpretation is delegated to the agent itself. This becomes particularly beneficial once the agent is strong enough to search strategically (as recent systems suggest; e.g., Anthropic, 2026b ; OpenAI, 2026b ), because it can compose the search primitives on its own, preventing potentially useful evidence from being discarded before reasoning begins. In practice, DCI provides a small but highly flexible and composable set of operations for corpus exploration (e.g., find ), exact matching (e.g., grep ), local inspection (e.g., head , tail , or sed ), and iterative refinement. Furthermore, these operations can be pipelined to enforce lexical constraints (e.g., grep ’foo’ file | grep ’bar’ ), combine weak clues (e.g., find . | grep ’report’ | grep ’2024’ ), and verify hypotheses against local context (e.g., grep -n ’keyword’ file | head ). 

To demonstrate the effectiveness of DCI, we evaluate it in end-to-end agentic search on BrowseComp-Plus ( Chen et al., 2025b ) , multi-hop QA benchmarks ( Yang et al., 2018 ; Trivedi et al., 2022 ) , and ranking-oriented IR benchmarks ( Thakur et al., 2021 ; Su et al., 2025 ) .
On BrowseComp-Plus, replacing the Qwen3-Embedding-8B retrieval tool with DCI under the same Claude Sonnet 4.6 backbone improves accuracy from 69.0% to 80.0% ( $+$ 11.0 points) while reducing cost from $1,440 to $1,016 ( $-$ 29.4%). On multi-hop QA, combining DCI with Claude Code as the command-line interface agent achieves 83.0 average accuracy, surpassing the strongest retrieval-agent baseline ( Gao et al., 2025 ) by 30.7 points. On IR ranking, the same setup reaches 68.5 average NDCG@10, outperforming the best retrieval baseline ( Liu et al., 2025 ) by 21.5 points.
To demonstrate generality, we further pair DCI with a minimal terminal-based coding harness (built on Pi and GPT-5.4 nano rather than Claude Code and Sonnet 4.6) that relies solely on bash and read , with lightweight runtime context-management strategies such as truncation and compaction. This configuration also consistently outperforms baselines on QA and IR benchmarks, while both improving performance and reducing cost on BrowseComp-Plus compared to conventional retrieval tools. 

We further conduct controlled ablations and trajectory analyses to pinpoint the sources of DCI’s gains. Examining trajectory-level search patterns ( RQ2 ), evidence use ( RQ3 ), corpus scale ( RQ4 ), context management ( RQ5 ), and tool usage ( RQ6 ), we find that DCI’s advantage does not primarily come from surfacing more gold documents: on BrowseComp-Plus, it often prevails even when retrieval agents have already surfaced some or all gold evidence, with the largest gains arising from converting surfaced evidence into higher-value, fine-grained local search and verification steps.
We term this finer-grained mode of corpus access “ retrieval interface resolution ”, where “ resolution ” denotes the ability to operate on units smaller and more precise than entire documents or passages.
The benefit persists even under a highly restricted tool profile.
Separately, our scaling and context-management studies further delineate DCI’s operating envelope and the runtime choices that make it practical. 

These results point to a broader view of retrieval in agentic systems: the central question is not just which retriever to use, but which interface best aligns with the agent’s reasoning. When models can search like human researchers (e.g., formulating hypotheses, testing exact patterns, reading local context, and refining queries), compressed similarity indexes become a bottleneck, making higher-resolution interfaces more valuable.
In this light, DCI is not simply another approach but evidence that retrieval for capable agents should be reframed as an interface-design problem ( whose granularity determines what the agent can observe, verify, and act upon ), rather than solely a retriever-design problem ( Zhang et al., 2024 ; Singh et al., 2025 ) .
Indeed, dense and sparse retrieval remain scalable and effective for large, static corpora, but they occupy only one point in the broader design space of corpus interfaces. In real agentic workspaces ( Steinberger and OpenClaw Contributors, 2025 ; Anthropic, 2026a ) where corpora can be local, heterogeneous, and continually evolving, DCI via a standard bash terminal requires no offline embedding or indexing, adapts naturally to changing files, and lets the agent operate directly within the environment it is reasoning over. 

To summarize, our work makes three key contributions: 
• We formalize direct corpus interaction (DCI) as a retrieval paradigm and systematically evaluate it across diverse agentic search settings. 

• We show that DCI is a competitive method for document ranking, multi-hop QA, and end-to-end agentic search, outperforming competitive baselines without relying on external retrievers across most benchmarks. 

• We introduce retrieval interface resolution as a conceptual lens to explain DCI’s effectiveness, and support this view with trajectory-level evidence via coverage and localization analyses. 

## 2 Related Work 
#### Retrieval-Augmented Generation (RAG). 
RAG ( Guu et al., 2020 ; Lewis et al., 2020 ; Borgeaud et al., 2022 ; Asai et al., 2023 ; Ram et al., 2023 ; Gao et al., 2023 ; Shi et al., 2024 ) augments large language models (LLMs) with external knowledge via a retrieve-then-generate pipeline: given a query, the system first retrieves potentially relevant documents from a corpus, and the model conditions on the retrieved evidence to produce the final output. In classical RAG, retrieval is mediated by a prebuilt index for efficient search. Typically, documents are chunked, converted to sparse or dense representations, and indexed in advance. Sparse retrieval relies on lexical matching such as BM25 ( Robertson et al., 1994 ) , while dense retrieval performs nearest-neighbor search over learned vectors ( Khattab and Zaharia, 2020 ; Karpukhin et al., 2020 ; Izacard et al., 2022 ; Wang et al., 2022 ; Li et al., 2023 ; Zhang et al., 2025 ) . Subsequent advances, including LLM-based reranking ( Sun et al., 2023 ; Zhuang et al., 2025 ; Weller et al., 2025 ) and adaptive RAG ( Jeong et al., 2024 ) , improve individual stages but retain the same underlying retrieval structure. 

#### The Rise of Agentic Search. 
A paradigm shift is underway from single-shot retrieve-then-generate pipelines to multi-step retrieval agents ( Jin et al., 2025 ; Jiang et al., 2025 ; Li et al., 2025 ) . Recent systems ( Team et al., 2025b ; Team et al., 2025a ; Li et al., 2026b ) leverage larger context windows and adaptive scaffolding to run long-horizon investigations, iteratively searching, accumulating evidence, and refining plans based on intermediate observations. Yet across these systems, the model’s only channel to the corpus is a fixed retriever that pushes semantic understanding upward into an index. As agents grow more capable and tasks become more challenging ( Mialon et al., 2024 ; Wei et al., 2025 ; Chen et al., 2025a ; Chen et al., 2025b ) , the bottleneck becomes not only post-retrieval reasoning but the interface itself, which fails to fully expose the corpus’s semantics. Our work inverts this design by moving semantic understanding downward to the LLM and granting it direct, high-resolution access to the raw corpus. 

#### Coding Agents. 
Modern agents equipped with command-line interfaces (CLI) have demonstrated a strong ability to resolve complex software engineering tasks ( Liu et al., 2023 ; Jimenez et al., 2024 ; Deng et al., 2025 ; Anthropic, 2025a ; Merrill et al., 2026 ; Li et al., 2026a ) . SWE-agent ( Yang et al., 2024 ) shows that agents equipped with bash , file search, and code editing tools substantially outperform direct prompting, while Agentless ( Xia et al., 2025 ) demonstrates that even a simple grep-and-read pipeline can match full agent frameworks. Platforms such as OpenHands ( Wang et al., 2025 ) and Aider ( Gauthier, 2024 ) have further consolidated terminal-based coding agents as a mature paradigm. Beyond task completion, Sutawika et al. (2026) recently shows that CLI primitives alone are sufficient for precise code localization; Subramanian et al. (2025) shows that a tool-augmented keyword-search agent over raw PDFs can approach vector-database RAG for document QA, whereas we study direct corpus interaction as a broader retrieval interface for agentic search.
These systems establish that grep , file reads, and shell commands serve as primary information channels through which agents create and edit code files, navigate entire repositories, and execute tests and other programs. The primary advantage of CLI tools lies not just in their precision, but in their flexibility and composability via
pipelines ( GNU Project, 2025 ) . Our work positions CLI as a new retrieval medium for agentic search, treating general-purpose terminal tools, such as grep , file reads, and shell commands, as a high-resolution interface to the corpus. 

## 3 Direct Corpus Interaction 
Figure 2: Two retrieval interfaces for agentic search. ( Left ) Retriever-mediated retrieval relies on offline indexing over a corpus and a retriever: the agent queries the retriever and reasons over
the returned top- $k$ candidates. ( Right ) In contrast , direct corpus interaction bypasses preprocessing and any separate retriever: the agent searches the raw corpus directly using general-purpose terminal tools such as grep , glob , bash , along with lightweight scripts, enabling fine-grained pattern matching and precise evidence localization. In this paper, we aim to compare two broad paradigms for how an agent accesses a corpus during agentic search, as shown in Figure 2 . In retriever-mediated access , corpus interaction is mediated by a conventional retriever: the agent formulates a query, receives a ranked top- $k$ list of documents or snippets, and iterates by reformulating queries based on the returned candidates. In this setting, the agent’s observations are largely constrained to what the retriever chooses to expose (typically short snippets plus document identifiers), and all evidence must pass through the retriever’s scoring and ranking interface. 

In direct corpus interaction (DCI), the agent bypasses any embedding model, vector index, or retrieval API, and instead interacts with the raw corpus through a general-purpose command-line interface. Concretely, the agent issues tool calls such as grep and rg for exact or regular-expression matches, find and glob for structural navigation, and targeted file reads or lightweight scripts to inspect local context around matches. The resulting observations are therefore tool outputs (e.g., matched spans with surrounding context, file paths, counts, and metadata) rather than a fixed-format ranked list. 

### 3.1 DCI Agent Implementations 
We instantiate DCI under two agent scaffolds, plus controlled ablations. Both implementations search the raw corpus directly via terminal tools and file reads. They differ only in runtime support, allowing us to separate the core effect of the DCI interface from additional harness engineering. 

#### DCI-Agent-Lite: Minimal Scaffold. 
To isolate the interface change as cleanly as possible, we introduce DCI-Agent-Lite, a lightweight terminal coding agent adapted from Pi ( Zechner and Pi Contributors, 2026 ) and restricted to raw terminal interaction. The agent accesses the corpus through bash and file reads, using general-purpose shell operations such as grep and rg for lexical matching, find and glob for file discovery, together with lightweight scripts. Importantly, DCI-Agent-Lite contains no retrieval-specific module: there is no offline indexing, no dense retriever, and no reranker. This minimal scaffold enables controlled experiments in which improvements can be attributed primarily to the DCI paradigm. 

#### DCI-Agent-CC: Stronger Scaffold. 
To probe the performance frontier of the same paradigm under a more capable harness, we also implement DCI using Claude Code ( Anthropic, 2025a ) as an off-the-shelf CLI agent. We name this variant as DCI-Agent-CC. Compared with DCI-Agent-Lite, it provides stronger prompting, more robust tool orchestration, and built-in context handling, which together improve stability on long-horizon search and heterogeneous corpora. Note that we treat DCI-Agent-CC as a stronger instantiation of DCI rather than a different retrieval method: it still operates purely through terminal tools over the raw corpus and does not call any embedding retriever or retrieval API. 

### 3.2 Runtime Context Management for DCI 
Figure 3: Visualization of runtime context-management strategies for long-horizon DCI. We use three mechanisms (i.e., tool-result truncation, history compaction, and summarization) to mitigate context pressure while preserving the search trajectory structure. Table 1: Runtime context-management profiles. 
| Level | Truncation | Compaction | Summarization |
|---|---|---|---|
| L0 | ✗ | ✗ | ✗ |
| L1 | ✓ (max 50K chars) | ✗ | ✗ |
| L2 | ✓ (max 20K chars) | ✗ | ✗ |
| L3 | ✓ (max 20K chars) | ✓ | ✗ |
| L4 | ✓ (max 20K chars) | ✓ | ✓ | 
Repeated grep and rg calls may return many matches, and opening files or extracting surrounding context can expose long spans of text. Over a long-horizon trajectory, these observations accumulate quickly and can exceed the model’s finite context window. The runtime must therefore balance two competing needs: (1) retaining evidence and intermediate constraints for later reasoning, and (2) making room for new observations as the search proceeds. 

To support long-horizon DCI, we equip DCI-Agent-Lite with a lightweight runtime context-management layer, visualized in Figure 3 . The layer is built around three mechanisms. 
• Truncation caps the text from each tool call before reinserting it into the live working context, preserving that an observation occurred while limiting per-turn verbosity. 

• Compaction is an in-memory, zero-LLM operation that clears the contents of older tool-result turns once accumulated tool output exceeds a configured threshold, replacing those turns with short placeholders that preserve the tool-call structure. 

• Summarization is a higher-intervention strategy that, under additional context pressure, replaces compacted history with a model-generated summary while keeping the most recent context intact. 

For controlled analysis, as shown in Table 1 , we implement a small family of context-management policies, each enabling a different subset of these mechanisms with different aggressiveness. Concretely, L0 does not perform any context management. L1 applies only truncation (capping each tool result at 50,000 characters), while L2–L4 use a stricter 20,000-character cap. L3 additionally enables compaction, triggering once accumulated tool-result content exceeds 240,000 characters and compacting all but the most recent 12 turns. L4 further invokes summarization after compaction: if the estimated context tokens still exceed a threshold, the runtime replaces the compacted history with a model-generated summary while retaining the most recent 20,000 tokens, and it suppresses further attempts after three consecutive summarization failures within a session. 

Note that these policies do not change the retrieval interface itself. They only change how much tool-mediated evidence survives in the model’s working context during long-horizon search. 

### 3.3 Evaluating DCI: Coverage and Localization 
Answer accuracy on downstream tasks is of course an important metric for evaluating DCI. However, accuracy alone is insufficient to capture how DCI and conventional retriever-mediated access succeed or fail in qualitatively different ways. Retriever-mediated access typically provides high-level recall but offers limited control over exact string matches, conjunctions of weak lexical signals, and precise span-level triggers for the next hop. In contrast, DCI exposes a higher-resolution search interface: once the agent reaches a useful document, it can directly probe for specific terms, open the full file, extract new entities or constraints, and immediately launch follow-up searches grounded in localized evidence. To characterize these differences at the process level, we introduce two trajectory-level metrics. Coverage measures whether a trajectory surfaces the relevant (gold) documents at all, reflecting broad evidence access. Localization measures how efficiently the trajectory narrows to a small, usable evidence span within each surfaced gold document, reflecting within-document evidence isolation. 

Formally, let $\mathcal{D}^{*}(q)$ denote the gold documents for question $q$ , and let
$\mathcal{M}(q,\tau)\subseteq\mathcal{D}^{*}(q)$ be those surfaced along trajectory $\tau$ .
Here, a document is surfaced when it appears explicitly in the recorded trace, either as a retrieved snippet or as a file returned by a tool call. 

#### Coverage. 
We report the three coverage aggregates: 

$\displaystyle\texttt{coverage}_{\texttt{any}}(q,\tau)=\mathds{1}\!\left[|\mathcal{M}(q,\tau)|\geq 1\right],\;\texttt{coverage}_{\texttt{mean}}(q,\tau)=\frac{|\mathcal{M}(q,\tau)|}{|\mathcal{D}^{*}(q)|},\;\text{and}$ (1) $\displaystyle\texttt{coverage}_{\texttt{all}}(q,\tau)=\mathds{1}\!\left[|\mathcal{M}(q,\tau)|=|\mathcal{D}^{*}(q)|\right].$ 
Empirically, these coverage scores are reach metrics. $\texttt{coverage}_{\texttt{any}}$ measures whether the trajectory surfaces at least one gold document, $\texttt{coverage}_{\texttt{mean}}$ is the average over gold documents of whether each document is surfaced, and $\texttt{coverage}_{\texttt{all}}$ measures whether the full gold set is surfaced. They therefore reflect broad evidence access rather than fine-grained evidence use within a surfaced document. 

#### Localization. 
Let a trajectory $\tau=(o_{1},\ldots,o_{T})$ comprise a sequence of observations.
For each observation $o_{t}$ , we define
$\mathcal{R}(o_{t})=\{(d_{t,1},\sigma_{t,1}),\ldots,(d_{t,n},\sigma_{t,n})\},$ 
where $n$ is the number of exposed items in observation $o_{t}$ , $d_{t,i}$ is the corresponding document, $\sigma_{t,i}$ is the snippet exposed
for $d_{t,i}$ , and $\ell_{t,i}=|\sigma_{t,i}|$ is its character length. We write
$\bm{\ell}_{t}=(\ell_{t,1},\ldots,\ell_{t,n})$ for the snippet-length list of
observation $o_{t}$ .
We use fixed-width character segments (whose length is $c_{\mathrm{seg}}$ in characters) rather than lines as the unit of analysis, since many web and PDF exports collapse layout into long lines where line boundaries are not a reliable proxy for evidence granularity. 

Localization builds on the following normalizations: 

$\nu(x)=\max\!\left(1,\left\lceil\frac{x}{c_{\mathrm{seg}}}\right\rceil\right),\qquad\psi(a;b)=\max\!\left(1-\frac{\log a}{\log b},\,0\right)\quad\text{for }1\leq a\leq b,\;b>1,$ (2) 
with $\psi(a;1)=1$ . Here $\nu(x)$ maps a character length to a segment count, and
$\psi(a;b)$ assigns a higher score when $a$ is small relative to $b$ . 

For the $i$ -th candidate $d_{t,i}$ in observation $o_{t}$ that is aligned to a gold document $d^{*}$ , we define 

$\texttt{seg-score}(d_{t,i};d^{*})=\psi\!\left(\nu(\ell_{t,i});\nu(|d^{*}|)\right).$ (3) 
This score measures how localized the exposed snippet is within the full gold document, assigning higher values when the exposed span is smaller relative to the document. Here, $\ell_{t,i}$ is the character length of the snippet exposed by candidate $d_{t,i}$ in observation $o_{t}$ , and $|d^{*}|$ is the character length of the full gold document. The DCI-specific mapping from tool outputs to snippets is implementation-dependent. One can refer to § A.3 for details. 

For each surfaced gold document $d^{*}$ , let $\mathcal{H}(d^{*},\tau)$ be the set of aligned
candidates in trajectory $\tau$ . We define the best localization on $d^{*}$ as 

$s(d^{*},\tau)=\max_{d_{t,i}\in\mathcal{H}(d^{*},\tau)}\texttt{seg-score}(d_{t,i};d^{*}).$ (4) 
We then aggregate over surfaced gold documents: 

$\texttt{localization}(q,\tau)=\frac{1}{|\mathcal{M}(q,\tau)|}\sum_{d^{*}\in\mathcal{M}(q,\tau)}s(d^{*},\tau).$ (5) 
That is, localization $(\cdot,\cdot)$ is the trajectory-level average of the best segment-level score attained for each surfaced gold document. Empirically, localization $(\cdot,\cdot)$ is a within-document metric: given that a useful document has been reached, it tests whether the trajectory can narrow to a small, usable evidence span. A high localization score thus indicates the agent is not merely reaching relevant documents but also extracting concentrated evidence from them. 

## 4 Experiments 
### 4.1 Experimental Setup 
#### Implementation Details. 
We first detail the implementation of two scaffolds for DCI. DCI-Agent-Lite is a minimal Pi-based harness that exposes only bash and read , with lightweight runtime context management to support long-horizon exploration. (Unless otherwise noted, we use L3 in the main results and L4 in ablation experiments.) DCI-Agent-ClaudeCode (CC) is built on Claude Code and otherwise follows its default configuration, except that we disable web-search , web-fetch , and subagents, and we block access to the data directory to prevent answer leakage. Unless otherwise noted, DCI-Agent-Lite uses GPT-5.4 nano ( OpenAI, 2026a ) as its base model, providing a lightweight setting for evaluating DCI under strict budget constraints. In contrast, DCI-Agent-ClaudeCode (CC) uses Claude Sonnet 4.6 ( Anthropic, 2026b ) as its base model, providing a high-capacity setting to probe the paradigm’s performance ceiling when budget constraints are relaxed. We set the reasoning effort to high for GPT-5.4 nano and to medium for Claude Sonnet 4.6, with a maximum turn budget of 300 for both agents. Further details on agent prompts are provided in § C . 

#### Benchmarks. 
We evaluate DCI-Agents across three benchmark families: 

• Agentic Search. We use BrowseComp Plus ( Chen et al., 2025b ) to assess agentic deep research capabilities. We adopt the officially released corpus, which includes both gold documents supporting the QA and distractors. For the retrieval-agent baselines introduced below, we additionally use the released FAISS index built from Qwen3-Embedding-8B embeddings ( Zhang et al., 2025 ) as the offline search engine. 

• Knowledge-Intensive QA. We include NQ ( Kwiatkowski et al., 2019 ) , TriviaQA ( Joshi et al., 2017 ) , Bamboogle ( Press et al., 2023 ) , HotpotQA ( Yang et al., 2018 ) , 2WikiMultiHopQA ( Ho et al., 2020 ) , and MuSiQue ( Trivedi et al., 2022 ) , to evaluate multi-hop QA via corpus search. Following prior work ( Jin et al., 2025 ; Gao et al., 2025 ) , we use the 2018 Wikipedia dump ( Karpukhin et al., 2020 ) as the corpus. For retrieval-agent baselines, we build the index with E5 embeddings ( Wang et al., 2022 ) . 

• IR Ranking. We include four datasets (Biology, Earth Science, Economics, and Robotics) from the BRIGHT benchmark ( Su et al., 2025 ) and two datasets (ArguAna and SciFact) from the BEIR benchmark ( Thakur et al., 2021 ) for ranking evaluation. 

More benchmark details are provided in § A.1 . 

Table 2: Accuracy on multi-hop QA benchmarks. $\Delta$ Avg. denotes the improvement in average accuracy over ASearcher-Local-14B, the strongest retrieval-agent baseline. Bold and underlined entries mark the best and second-best results in each column, respectively. 
| Model | NQ | Trivia | Bam. | Hotpot | 2Wiki | MuSiQue | Avg. | $\Delta$ Avg. |
|---|---|---|---|---|---|---|---|---|
| Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents |
| R1-Searcher-7B | 58 | 50 | 54 | 46 | 40 | 24 | 45.3 | $\downarrow$ 7.0 |
| Search-R1-32B | 56 | 46 | 52 | 44 | 50 | 32 | 46.7 | $\downarrow$ 5.6 |
| ZeroSearch-7B | 26 | 30 | 18 | 10 | 18 | 4 | 17.7 | $\downarrow$ 34.6 |
| Verl-Tool-Search-7B-DAPO | 56 | 44 | 32 | 50 | 32 | 12 | 37.7 | $\downarrow$ 14.6 |
| ASearcher-Local-14B | 56 | 58 | 62 | 58 | 56 | 24 | 52.3 | – |
| DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents |
| DCI-Agent-Lite (GPT-5.4 nano) | 72 | 84 | 72 | 72 | 68 | 40 | 68.0 | $\uparrow$ 15.7 |
| DCI-Agent-CC (Sonnet 4.6) | 78 | 96 | 80 | 88 | 82 | 74 | 83.0 | $\uparrow$ 30.7 | 
Table 3: NDCG@10 on IR ranking benchmarks. $\Delta$ Avg. denotes the improvement in average accuracy over ReasonRank-32B, the strongest conventional retrieval baseline. Bold and underlined entries mark the best and second-best results in each column, respectively. 
| | BRIGHT | BRIGHT | BRIGHT | BRIGHT | BEIR | BEIR | Summary | Summary |
|---|---|---|---|---|---|---|---|---|
| Method | Bio. | Earth. | Econ. | Robotics | ArguAna | SciFact | Avg. | $\Delta$ Avg. |
| Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval |
| BM25 | 18.9 | 27.2 | 14.9 | 13.6 | 31.5 | 15.8 | 20.3 | $\downarrow$ 26.7 |
| OpenAI-text-emb-3-large | 23.3 | 26.7 | 19.5 | 12.8 | 58.1 | 58.1 | 33.1 | $\downarrow$ 13.9 |
| GTE-Qwen2-7B-Instruct | 30.6 | 36.4 | 17.8 | 13.2 | 62.7 | 75.3 | 39.3 | $\downarrow$ 7.7 |
| Rank-R1-14B | 31.2 | 38.5 | 21.2 | 22.6 | 31.3 | 72.2 | 36.2 | $\downarrow$ 10.8 |
| Rank1-32B | 49.7 | 35.8 | 22.0 | 22.5 | 57.6 | 74.8 | 43.7 | $\downarrow$ 3.3 |
| ReasonRank-32B | 58.2 | 48.9 | 36.6 | 33.9 | 28.7 | 75.5 | 47.0 | – |
| DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents |
| DCI-Agent-Lite (GPT-5.4 nano) | 60.0 | 50.8 | 32.3 | 42.4 | 81.9 | 72.7 | 56.7 | $\uparrow$ 9.7 |
| DCI-Agent-CC (Sonnet 4.6) | 77.1 | 69.0 | 46.8 | 56.8 | 85.3 | 75.7 | 68.5 | $\uparrow$ 21.5 | 

#### Baselines. 
We include two categories of baselines to contextualize results: 

• Retrieval Agents. For BrowseComp-Plus, we adopt the official agentic search pipeline with a conventional retriever interface, using BM25 and Qwen3-Embedding-8B, paired with GPT-5 ( OpenAI, 2025c ) , o3 ( OpenAI, 2025d ) , GLM-4.7 ( Z.AI, 2025 ) , Claude Sonnet 4.5 ( Anthropic, 2025b ) , and Claude Sonnet 4.6 ( Anthropic, 2026b ) . For knowledge-intensive QA, we compare against commonly adopted agentic retrieval baselines, including R1-Searcher ( Song et al., 2025 ) , Search-R1 ( Jin et al., 2025 ) , ZeroSearch ( Sun et al., 2025 ) , Verl-Tool-Search ( Jiang et al., 2025 ) , and ASearcher ( Gao et al., 2025 ) . 

• Sparse & Dense Retrieval. For IR-ranking, we compare against both sparse and dense retrievers, including
BM25 ( Robertson et al., 1994 ) , OpenAI-text-embedding-3-large ( OpenAI, 2024 ) ,
GTE-Qwen2-7B-Instruct ( Li et al., 2023 ) , as well as reasoning-oriented rerankers, including
Rank-R1 ( Zhuang et al., 2025 ) , Rank1 ( Weller et al., 2025 ) , and ReasonRank ( Liu et al., 2025 ) . 

More details on baseline implementations are provided in § A.2 . 

### 4.2 Main Results 
#### RQ1: Can a mature DCI agent already achieve strong performance? 
The answer is affirmative. We provide consistent evidence across three representative settings. 

#### Agentic Search. 
As shown in Figure 1 , replacing a conventional retriever with DCI yields substantial gains on BrowseComp-Plus. Specifically, with the same Claude Sonnet 4.6 backbone, replacing Qwen3-Embedding-8B with DCI increases accuracy from 69.0% to 80.0% ( $+$ 11.0 points) while reducing cost from $1,440 to $1,016 ( $-$ 29.4%). Notably, DCI-Agent-CC not only outperforms its matched retrieval counterpart but also surpasses the strongest retrieval baseline overall, GPT-5 + Qwen3-Embedding-8B (71.7%), by +8.3 points. Meanwhile, DCI-Agent-Lite (GPT-5.4 nano) strikes a good balance between performance and cost: it achieves 62.9% accuracy at a cost of only $93, remaining competitive with substantially stronger retrieval agents such as o3 + Qwen3-Embedding-8B (66.0%) while reducing cost by $647. These results indicate that DCI can deliver strong deep-research accuracy and high cost efficiency. 

#### Knowledge-Intensive QA. 
As shown in Table 2 , DCI agents consistently surpass retrieval-agent baselines on knowledge-intensive QA. DCI-Agent-CC attains 83.0% average accuracy, exceeding the strongest baseline, ASearcher-Local-14B (52.3%), by 30.7 points, while DCI-Agent-Lite is also competitive at 68.0%. The gains are especially pronounced on multi-hop benchmarks: relative to ASearcher-Local-14B, DCI-Agent-CC improves by 30 points on HotpotQA, 26 on 2Wiki, and 50 on MuSiQue. Across all six datasets, DCI-Agent-CC and DCI-Agent-Lite take the top two positions, indicating that DCI is a strong alternative to conventional retrieval-augmented pipelines for complex, multi-step evidence aggregation and reasoning. 

#### IR Ranking. 
As shown in Table 3 , DCI agents exhibit a clear advantage over conventional retrieval baselines for IR ranking. DCI-Agent-CC (68.5%) achieves the best NDCG@10 score on all six datasets, exceeding the strongest retrieval baseline, ReasonRank-32B (47.0%), by 21.5 points on average. DCI-Agent-Lite remains highly competitive, ranking second overall with an average NDCG@10 of 56.7, still 9.7 points above the strongest retrieval baseline. These results suggest that the DCI paradigm is effective for ranking. 

Taken together, these results indicate that DCI is a promising operating regime, pairing strong performance with favorable cost efficiency across diverse retrieval and reasoning tasks. Next, we examine the mechanisms behind these gains through controlled ablations and trajectory-level analyses. 

### 4.3 Controlled Ablations and Mechanism Analysis 

Figure 4: Left: Results on all 830 BrowseComp-Plus questions with the Sonnet 4.6 backbone, comparing DCI-Agent-CC to the retrieval agent using Qwen3-Embedding-8B as the retriever. Right: Distribution of tool calls and Bash intents across all DCI-Agent-CC runs, illustrating how the dominant Bash tool decomposes into ten concrete command intents. #### RQ2: Why does DCI help? 
We find that DCI’s advantage arises less from higher gold-document recall and more from fine-grained discovery, composition, and use of evidence through flexible, compositional bash commands. As shown in Figure 4 (left), with the same Sonnet 4.6 backbone, DCI-Agent-CC correctly answers 176 BrowseComp-Plus questions that the matched retrieval agent misses, whereas only 76 show the reverse pattern. Crucially, this gap is not primarily due to outright retrieval failure: among the 176 CC-win cases, only 34 contain no gold documents retrieved by the retrieval agent, while the remaining 142 already surface at least one gold document. These errors fall into two regimes: partial-chain failures ( $0 < \text{recall} < 100$ , 83 cases), where retrieval exposes some but insufficient evidence to bridge the next hop, and post-retrieval failures (recall $=100$ , 59 cases), where all gold documents are surfaced but not successfully utilized. The tool distribution in Figure 4 (right) reinforces this interpretation. DCI-Agent-CC relies primarily on Bash (62.4%) and Grep (33.0%), where Grep is Claude Code’s built-in file-search primitive, roughly analogous to grep -style lexical search. Within Bash, usage concentrates on chained search (22.3%), local context peeking (18.0%), regex matching (17.0%), and file localization (14.0%), while full-document reads account for only 9.1%. Taken together, these patterns indicate that DCI’s gains come from exploiting the expressive, compositional nature of bash interactions to compose lexical constraints, verify exact spans, and selectively expand promising snippets into evidence. 

Table 4: Trajectory analysis on a BrowseComp-Plus subset ( $n$ = 100). As mentioned in § 3.3 , coverage is computed over per–gold-document hit lists using three aggregations: any , mean (recall), and all ; Avg. localization averages the best segment-level localization score across matched gold documents only. Costs reflect agent-side cost only. 
| Method | Avg. tools | Cost / q ($) | coverage $\uparrow$ | coverage $\uparrow$ | coverage $\uparrow$ | Avg. localization | Acc. | $\Delta$ Acc. |
|---|---|---|---|---|---|---|---|---|
| | $\downarrow$ | $\downarrow$ | any | mean (recall) | all | $\uparrow$ | $\uparrow$ | |
| Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) |
| BM25 | 19.07 | 0.0527 | 63.0 | 42.8 | 17.0 | 23.5 | 32.0 | $\downarrow 13.0$ |
| Qwen3-Embedding-8B | 17.55 | 0.0498 | 74.0 | 56.7 | 28.0 | 21.7 | 45.0 | – |
| DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) |
| Direct interaction (L4) | 35.35 | 0.1021 | 70.0 | 28.0 | 1.0 | 48.4 | 73.0 | $\uparrow 28.0$ | 

#### RQ3: What behavioral tradeoffs distinguish DCI from retrieval? 
This question clarifies what DCI buys and what it costs. The key pattern in Table 4 is that DCI-Agent-Lite does not win by exhaustively recovering more gold documents. Its mean gold-document coverage is much lower than Qwen3-Embedding-8B’s (28.0 vs. 56.7), but its $\texttt{coverage}_{\texttt{any}}$ score is comparable (70.0 vs. 74.0), while its localization score is dramatically higher (48.4 vs. 21.7). This matters because BrowseComp-Plus questions typically have only 1–4 gold documents. In that regime, once DCI surfaces one useful gold document, it can pivot from broad retrieval to fine-grained inspection and verification. In effect, DCI trades exhaustive gold-chain recovery for high-resolution local progress: it finds a relevant document often enough, then extracts substantially more value from the document it has already reached. This pattern aligns with the observed $+$ 28-point accuracy gain despite lower mean coverage and roughly twice as many tool calls. Additional analyses of DCI-Agent-Lite’s search patterns are provided in § B.1 . 

Figure 5: Corpus-scaling results for DCI-Agent-CC on a BrowseComp-Plus subset ( $n$ = 100). 

| Method | Avg. tools $\downarrow$ | Cost / q ($) $\downarrow$ | Acc. $\uparrow$ |
|---|---|---|---|
| Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) | Retrieval Agents (GPT-5.4-nano) |
| BM25 | 19 | 0.0527 | 32 |
| Qwen3-Embedding-8B | 18 | 0.0498 | 45 |
| DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) | DCI-Agent-Lite (GPT-5.4-nano) |
| read + grep (L4) | 19 | 0.0355 | 61 |
| Open bash (L4) | 35 | 0.1021 | 73 | 

Table 5: Tool-profile ablation on a BrowseComp-Plus subset ( $n$ = 100). Bold denotes the best result. 

#### RQ4: How does DCI scale with corpus size? 
As shown in Figure 5 , DCI has a clear operating envelope: it scales well in search depth, but incurs rapidly rising costs in search breadth. We expand the BrowseComp-Plus corpus from 100K to 200K documents by injecting additional distractors from FineWeb ( Penedo et al., 2024 ) into the original set. Under this change, DCI-Agent-CC requires far more tool calls per question (38.5 $\rightarrow$ 86.9), latency more than doubles, cost more than doubles, and accuracy drops by 13.6 points. At 400K documents, degradation is more severe: accuracy falls to 37.5%, average tool usage rises to 122.4 calls, and 20 examples terminate after hitting the maximum tool budget. In short, the high-resolution interface remains powerful once the agent reaches a promising document, but the cost of locating that first useful anchor grows sharply as the candidate space expands. 

#### RQ5: How does runtime context management affect DCI-Agent-Lite? 
We isolate the impact of runtime context management on DCI by evaluating it under a minimal harness and identifying the policy that best supports long-horizon search. The five levels listed in Table 1 are examined. For evaluation, we randomly sample 100 BrowseComp-Plus examples, with ablations reported in Table 6 . The pattern is distinctly non-monotonic: more aggressive management does not simply yield better results. L1 is the fastest and retains the most gold evidence in the final state (31.3), yet L3 achieves the best answer accuracy (77) with lower retained coverage (27.0), indicating that preserving more verbatim evidence is not the same as maintaining the right working state for continued search. Meanwhile, L2 attains the lowest cost but the worst accuracy (69), and L4 declines again after the L3 peak. Overall, there is a sweet spot: policies that selectively forget are beneficial for sustaining multi-step hypothesis revision, whereas compression that is too weak allows drift and compression that is too blunt discards useful intermediate structure. 

Table 6: DCI-Agent-Lite (GPT-5.4 nano) context-management ablation on a BrowseComp-Plus subset ( $n$ = 100). Retained cov. is the fraction of gold evidence documents remaining in the final conversation state. Parenthesized deltas in Retained cov. and Acc. are computed relative to the L0 baseline. Bold denotes the best result in each metric column. 
| Level | Avg. tools $\downarrow$ | Latency (s) $\downarrow$ | Cost / q ($) $\downarrow$ | Retained cov. $\uparrow$ | Acc. $\uparrow$ |
|---|---|---|---|---|---|
| L0 | 28.54 | 2226.22 | 0.0716 | 26.9 | 72 |
| L1 | 29.00 | 1819.78 | 0.0720 | 31.3 $(+\!4.4)$ | 75 $(+\!3)$ |
| L2 | 29.95 | 4412.73 | 0.0590 | 27.2 $(+\!0.3)$ | 69 $(-\!3)$ |
| L3 | 36.89 | 8711.81 | 0.1109 | 27.0 $(+\!0.1)$ | 77 $(+\!5)$ |
| L4 | 35.35 | 4531.11 | 0.1021 | 28.0 $(+\!1.1)$ | 73 $(+\!1)$ | 

#### RQ6: How much does tool-set expressivity matter for DCI-Agent-Lite? 
This question examines whether the observed gains come from DCI itself or from access to highly expressive tools such as an unrestricted shell. The ablation in Table 5 suggests a two-fold answer. First, the benefit already appears under a highly constrained interface: with only “ read + grep ”, restricting the agent to file inspection and exact or pattern-based search, the agent achieves 61% accuracy on BrowseComp-Plus, outperforming the retrieval-agent baseline using Qwen3-Embedding-8B (45%) by 16 points, while maintaining nearly identical tool-call intensity. Second, enabling the bash command set adds a further 12-point gain, but at the cost of substantially higher tool usage, latency, and compute. A detailed breakdown of DCI-Agent-Lite’s bash command usage is provided in § B.1 . Overall, these results indicate that a small set of bash commands is sufficient to unlock most of the improvement, whereas additional expressivity yields incremental gains with reduced efficiency. 

## 5 Conclusion 
This paper formalizes direct corpus interaction (DCI) as an alternative retrieval paradigm for agentic search, in which an agent searches and verifies against the raw corpus using general-purpose terminal tools rather than a conventional retriever. Across ranking-oriented IR, multi-hop QA, and end-to-end agentic search benchmarks, DCI already serves as a competitive approach without any offline index. Controlled ablations and trajectory-level analyses indicate that its advantage stems from retrieval-interface resolution: DCI often succeeds not by recovering more of the gold chain, but by converting surfaced evidence into higher-value local inspection, verification, and compositional search steps. We hope these results encourage future work to evaluate not only retrieval models, but also the corpus interfaces available to capable agents. 

## Table of Contents 

## Appendix 

## Appendix A Experimental Details 
### A.1 Benchmarks 
BRIGHT (Biology, Earth Science, Economics, and Robotics), as well as Bamboogle, we evaluate on the full test sets. For all other datasets, we evaluate a random sample of 50 examples per dataset for efficiency. 

Agentic Search 
• BrowseComp-Plus ( Chen et al., 2025b ) is a closed-corpus benchmark designed for controlled evaluation of deep research agents. It employs a fixed, carefully curated corpus with human-verified supporting
documents and mined hard negatives, enabling fair and transparent experimentation. The
benchmark consists of complex, deep research questions, derived from a subset of
BrowseComp ( Wei et al., 2025 ) queries, which require retrieving and synthesizing evidence from multiple documents within the corpus, making it well-suited for assessing deep retrieval and multi-hop reasoning capabilities. For embedding-based retrieval baselines, we use the officially released corpus together with a BM25/Qwen3-Embedding-8B FAISS index to construct an offline search engine, removing dependence on live web access. For DCI, the agent accesses the same corpus via terminal tools without any index. 

Knowledge-Intensive QA 
• NQ ( Kwiatkowski et al., 2019 ) is a large-scale open-domain QA benchmark derived from real Google search queries, paired with Wikipedia passages as evidence. It primarily tests single-hop factual retrieval. 

• TriviaQA ( Joshi et al., 2017 ) contains trivia questions authored by enthusiasts, with evidence gathered from Wikipedia and the web, evaluating single-hop retrieval under diverse, naturally occurring questions. 

• Bamboogle ( Press et al., 2023 ) is a manually constructed multi-hop dataset designed to resist shortcut answers by requiring exactly two inferential steps. Each question is unanswerable without combining evidence from at least two documents. 

• HotpotQA ( Yang et al., 2018 ) is a widely used multi-hop benchmark built from Wikipedia, featuring bridge and comparison questions that require reasoning across two supporting documents. 

• 2WikiMultiHopQA ( Ho et al., 2020 ) is a multi-hop QA dataset that combines structured Wikidata knowledge with unstructured Wikipedia text and provides annotated reasoning chains to support interpretable sequential inference across interconnected facts. 

• MuSiQue ( Trivedi et al., 2022 ) is a challenging multi-hop reasoning
benchmark constructed by composing single-hop questions into multi-step chains, where each
reasoning step depends on information derived from the preceding one. It is designed to
minimize reasoning shortcuts and requires genuine sequential inference. 

We exclude ambiguous questions and time-sensitive cases whose correct answers may have changed since the corpus was collected. 

IR Ranking 
• BRIGHT ( Su et al., 2025 ) is a reasoning-intensive retrieval benchmark where queries require nontrivial domain inference beyond surface keyword overlap. We evaluate four BRIGHT datasets spanning distinct scientific domains: Biology (103 queries), Earth Science (116 queries), Economics (103 queries), and
Robotics (101 queries). 

• BEIR ( Thakur et al., 2021 ) is a heterogeneous IR benchmark covering diverse domains and tasks. We evaluate two BEIR datasets: ArguAna ( Wachsmuth et al., 2018 ) , a counter-argument retrieval task (1,406 queries; we sample 50), and SciFact ( Wadden et al., 2020 ) , a scientific fact-checking task that retrieves abstracts supporting or refuting a claim (300 queries; we sample 50). 

Table 7 summarizes the retrieval corpora used across all benchmarks. 

Table 7: Retrieval corpus statistics. Avg. len. is the mean document length measured in whitespace-split words. 
| Corpus | Used by | # Docs | Avg. len. (words) |
|---|---|---|---|
| BrowseComp-Plus | BrowseComp-Plus | 100,195 | 5,179 |
| BRIGHT-Biology | BRIGHT-Biology | 57,359 | 48 |
| BRIGHT-Earth Science | BRIGHT-Earth Science | 121,249 | 28 |
| BRIGHT-Economics | BRIGHT-Economics | 50,220 | 52 |
| BRIGHT-Robotics | BRIGHT-Robotics | 61,961 | 25 |
| Wikipedia-18 | NQ, TriviaQA, Bamboogle, | 21,015,324 | 100 |
| | HotpotQA, 2WikiMHQA, MuSiQue | | |
| BEIR-ArguAna | BEIR-ArguAna | 8,674 | 167 |
| BEIR-SciFact | BEIR-SciFact | 5,183 | 214 | 

### A.2 Compared Baselines 
Proprietary Models 

The following proprietary models serve as agent backbones in the BrowseComp-Plus baseline evaluations. 
• OpenAI Series (OpenAI): o3 ( OpenAI, 2025d ) , GPT-5.2 ( OpenAI, 2025b ) , and GPT-5.4 nano ( OpenAI, 2026a ) . In our experiments, o3 delivers the strongest retrieval - augmented performance on BrowseComp-Plus among all baseline agents. GPT-5.2 serves as a standard retrieval agent backbone. GPT-5.4 nano is a lightweight model used as the backbone for DCI-Agent-Lite across all comprehensive evaluations and controlled ablations. 

• Claude 4 Series (Anthropic): Claude Sonnet 4.6 ( Anthropic, 2026b ) , Claude Sonnet 4.5 ( Anthropic, 2025b ) , and Claude Haiku 4.5. Each model is evaluated as a retrieval agent backbone on BrowseComp-Plus, with Claude Sonnet 4.6 further serving as the primary backbone for DCI-Agent-CC across all evaluations. 

• GLM Series (Z.AI): GLM-4.7 ( Z.AI, 2025 ) , a frontier model evaluated as a retrieval - agent backbone on BrowseComp - Plus. 

• Kimi Series (Moonshot AI): Kimi K2, a frontier model evaluated as a retrieval - agent backbone on BrowseComp - Plus. 

Retrieval Agents 
• R1-Searcher-7B ( Song et al., 2025 ) : an open - weight agent that enables LLMs to invoke external search systems via a two - stage outcome - supervised RL framework, without process rewards or distillation. It is compatible with both base and instruction-tuned models. 

• Search-R1-32B ( Jin et al., 2025 ) : an open - weight agent that interleaves reasoning and retrieval through RL. 

• ZeroSearch-7B ( Sun et al., 2025 ) : an open - weight agent trained to use search without live engines during training, using SFT to simulate retrieval and a curriculum that degrades document quality to strengthen reasoning. 

• Verl-Tool-Search-7B-DAPO ( Jiang et al., 2025 ) : an open - weight agent built on a unified framework for tool - use RL, supporting multi - turn stateful interactions via asynchronous rollouts and standardized tool APIs; trained with DAPO ( Yu et al., 2025 ) . 

• ASearcher-Local-14B ( Gao et al., 2025 ) : an open - weight deep research agent trained with fully asynchronous RL that decouples trajectory collection from model training, enabling up to 128 interaction turns. 

Sparse & Dense Retrieval 
• BM25 ( Robertson et al., 1994 ) : a classical sparse method based on lexical matching and term frequency weighting. It is used as the standard sparse-retrieval baseline in IR ranking and as one of the two retrievers for retrieval agents on BrowseComp - Plus. 

• OpenAI text-embedding-3-large ( OpenAI, 2024 ) : a proprietary dense embedding model evaluated via nearest - neighbor search over a prebuilt index. It serves as a strong dense-retrieval baseline on BRIGHT and BEIR. 

• GTE-Qwen2-7B-Instruct ( Li et al., 2023 ) : an open - weight dense embedding model from the GTE family built on Qwen2, evaluated via nearest - neighbor search on IR ranking benchmarks. 

• E5 ( Wang et al., 2022 ) : an open-weight dense embedding model. It serves as the primary retriever for retrieval agent baselines on knowledge-intensive QA tasks. 

• Qwen3-Embedding-8B ( Zhang et al., 2025 ) : an open-weight embedding model from the Qwen3 family. It serves as the primary dense retriever for retrieval agent baselines on BrowseComp-Plus. 

• Rank-R1-14B ( Zhuang et al., 2025 ) : an open - weight reranker that performs explicit reasoning over the query and candidate documents, trained via RL with a small set of relevance labels and no reasoning supervision. 

• Rank1-32B ( Weller et al., 2025 ) : an open - weight reranker that applies test - time compute by distilling reasoning traces from large reasoning models (e.g., DeepSeek - R1) into a smaller model trained on MS MARCO, producing explainable chains before relevance judgments. 

• ReasonRank-32B ( Liu et al., 2025 ) : a reasoning - intensive listwise reranker trained in two stages (SFT for reasoning - pattern learning followed by RL with a multi - view ranking reward) using an automated reasoning - focused data synthesis pipeline. 

### A.3 Metrics 
#### Accuracy Metrics 
For Browsecomp-Plus and knowledge-intensive QA, we use GPT-4.1 ( OpenAI, 2025a ) as an LLM-based judge to assess the correctness of the final
answers. The judge compares the predicted answer with the reference answer only. Since the
reference answers are short and well-defined, the comparison is largely unambiguous and reliably captures both semantic and numerical equivalence. The specific judging prompt is detailed in § C.3 . For IR Ranking benchmarks, following prior work ( Voorhees and Tice, 2000 ; Bajaj et al., 2016 ; Thakur et al., 2021 ; Su et al., 2025 ) , we use NDCG@10 as the main metric. 

#### Resolution Metrics 
The resolution metrics in § 3.3 operate on observation-level candidate sets
$\mathcal{R}(o_{t})=\{(d_{t,1},\sigma_{t,1}),\ldots,(d_{t,n_{t}},\sigma_{t,n_{t}})\}$ . This section
specifies how $\mathcal{R}(o_{t})$ , the snippets $\sigma_{t,i}$ , and hence the snippet lengths
$\ell_{t,i}=|\sigma_{t,i}|$ are instantiated for each interface. 

For retriever-mediated access, the mapping is direct: each returned result becomes one candidate
$(d_{t,i},\sigma_{t,i})$ , where $d_{t,i}$ is the retrieved document and $\sigma_{t,i}$ is
the preview text returned by the retriever. Thus, for a top- $k$ retrieval call, $n_{t}=k$ , and
$\bm{\ell}_{t}$ is simply the list of preview lengths. 

For DCI traces, $\mathcal{R}(o_{t})$ must be reconstructed from raw tool outputs rather than
provided explicitly by the interface. The evaluator first aligns each observation to any surfaced
gold document $d^{*}\in\mathcal{D}^{*}(q)$ , either through an explicit file path or through matched
local text that can be mapped back to $d^{*}$ . It then assigns snippets conservatively according to
the tool type: 
• grep / rg -style search. Each aligned matched line induces one
candidate $(d_{t,i},\sigma_{t,i})$ , with $\sigma_{t,i}$ equal to that matched line. If an
observation contains multiple aligned lines from the same gold document, all of them belong to
$\mathcal{R}(o_{t})$ , and the metric in § 3.3 will later keep the best seg-score among them through the maximization over $\mathcal{H}(d^{*},\tau)$ . 

• read -style file inspection. If a tool reads a gold-document file and the
returned text overlaps sufficiently with the annotated gold evidence, the exposed read span is
used as $\sigma_{t,i}$ . 

• Path-only surfacing or unmatched local text. Some observations surface a gold
document through a path, listing, or other metadata without exposing a reliable local text span.
In that case, the observation still contributes to coverage by marking $d^{*}$ as surfaced, but
we set $\ell_{t,i}=|d^{*}|$ , equivalently treating $\sigma_{t,i}$ as a full-document snippet
for localization purposes. This yields a low seg-score , reflecting document reach without
useful evidence localization. 

This fallback rule matters mainly for DCI because different tools expose evidence at very
different granularities. Retriever-mediated access, by contrast, already standardizes both
$\mathcal{R}(o_{t})$ and $\sigma_{t,i}$ through the retriever API. 

Figure 6: Distribution of Bash command patterns in DCI-Agent-Lite trajectories across 100 cases (3,168 commands total). The ratios aggregate command usage across both correct and incorrect runs and show that the agent relies primarily on compositional search operators such as rg | head and rg | rg , with full-document reads appearing only rarely. 

## Appendix B Further Discussion of Experimental Results 
### B.1 In-Depth Analysis of DCI-Agent-Lite Search Patterns 
To better understand how DCI agents allocate tool usage, Figure 6 breaks Bash interactions into representative command patterns. Bash usage is dominated by search-plus-limit operations ( rg | head , 56.2%) and chained search ( rg | rg , 20.6%), with smaller shares devoted to aggregation or counting ( wc , 7.8%), single-keyword search ( rg keyword , 6.3%), and directory listing ( ls , 4.3%). Python scripting ( python -c , 2.4%) and file localization ( find / ls | rg , 2.1%) appear only occasionally, while full-document reads are almost never used ( cat , 0.1%); the remaining 0.2% falls into miscellaneous commands. Overall, this distribution suggests that the agent treats Bash as a high-resolution search interface: it composes lexical filters, inspects only bounded local snippets, and narrows the candidate space through iterative exact-match verification rather than broad document reading. 

Based on these command traces, we further group tool-calling behavior into six representative operation patterns, roughly following their chronological order:
(1) corpus exploration , which scans the directory structure to identify potentially relevant regions of the corpus (e.g., via ls );
(2) broad keyword search , which performs corpus-level pattern matching to surface candidate files or snippets (e.g., rg -n );
(3) iterative narrowing , which progressively refines search queries to prune the search space (e.g., chaining increasingly specific rg patterns such as rg -n "keyword1" | rg "keyword2" );
(4) targeted document reading , which inspects specific files once they have been identified as promising (e.g., read or cat );
(5) in-document deep search , which probes within a single document using multiple keywords or localized searches (e.g., rg -n "term" file.txt ); and
(6) cross-document comparison , which alternates across multiple documents for verification, disambiguation, or analysis (e.g., rg -n "keyword" file1.txt file2.txt ). 

## Appendix C Instruction Templates 
### C.1 QA Instruction 

### C.2 IR Instruction 

### C.3 LLM as Judge 

## Appendix D Case Study 
In this section, we present a case study showing how DCI-Agent-Lite and DCI-Agent-CC conduct deep research with greater elegance, efficiency, and robustness. 

### D.1 Case 1: Demonstration Example 
This case demonstrates the basic agentic reasoning paradigm of our system on a knowledge-intensive QA task. The model receives a simple factual query from the Natural Questions benchmark, decomposes it into searchable terms, and iteratively refines its retrieval strategy when the initial approach encounters scaling limitations. In contrast to retrieval agents, our agent operates directly on a closed corpus using Grep and Bash , enabling precise lexical matching over structured document collections. 

### D.2 Case 2a: DCI-Agent-CC on Agentic Search 
This case illustrates how the model tackles a highly challenging, multi-document reasoning problem on BrowseComp-Plus—a benchmark for agentic search requiring deep research and constraint verification. The query contains twelve interlocking clues about a football match, and the model must identify the match, verify each constraint against corpus documents, and extract the target entity. The full trace spans 80 turns; we highlight the key moments of hypothesis formation, constraint verification, and cross-document inference. 

### D.3 Case 2b: DCI-Agent-Lite on Agentic Search 
This trace shows DCI-Agent-Lite—a lightweight variant equipped with only Bash and Read tools—successfully solving a multi-constraint BrowseComp-Plus query. The agent must identify a book from clues spanning publication date, plot details (tank, scoreboard, eye-color nickname), and author biography. Despite the narrower tool set, the agent progressively narrows the search space via targeted rg commands and verifies the answer by reading the candidate document. 

### D.4 Case 3a: DCI-Agent-CC on Knowledge-Intensive QA 
This case demonstrates the model’s ability to perform single-hop factual retrieval on the Natural Questions benchmark—a standard knowledge-intensive QA dataset. The query asks about a specific film role, and the model quickly locates the relevant Wikipedia article and cross-references it with the actor’s biography to produce a confident, cited answer. 

### D.5 Case 3b: DCI-Agent-Lite on Knowledge-Intensive QA 
This case demonstrates the lite model’s ability to answer a factoid question from a large local Wikipedia corpus. The query asks for a count rather than a named entity, so the model first searches for the relevant city and sports context, then extracts the exact sentence that enumerates the NFL teams associated with St. Louis. 

### D.6 Case 4a: DCI-Agent-CC on Information Retrieval 
This case showcases reasoning-intensive retrieval on the BRIGHT-Biology benchmark—an information retrieval task requiring domain-specific reasoning. The query is a complex scientific question about insect phototaxis that requires understanding the distinction between proximate and ultimate causation, as well as evaluating competing hypotheses (heat-seeking vs. light-driven orientation). The gold evidence is split across two source articles: the proximate/ultimate causation article and the phototaxis article. 

### D.7 Case 4b: DCI-Agent-Lite on Information Retrieval 
This case shows the lite model performing evidence-focused retrieval on BEIR-SciFact. The query is a biomedical claim, and the model must identify the exact paper that directly tests radioiodine treatment in non-toxic multinodular goitre while filtering out related but less relevant thyroid and dosimetry papers. 

### D.8 Case 5a: Failure Case of DCI-Agent-CC in Agentic Search 
This case demonstrates a failure mode of DCI-Agent-CC on a BrowseComp-Plus query requiring multi-hop reasoning over football match incidents and player loan histories. The agent must identify a player involved in a 2019 English football water-bottle scuffle, trace his loan from a European club, and determine which team he faced while on the bench for his parent club in a European competition. Although the agent correctly identifies Denis Suarez and FC Barcelona through corpus documents, it misattributes the UEFA Champions League bench appearance to the wrong opponent. 

### D.9 Case 5b: Failure Case of DCI-Agent-Lite in Agentic Search 
This trace illustrates a failure mode of DCI-Agent-Lite on a BrowseComp-Plus movie-identification task. The agent is given multiple interlocking clues (2000s release, rags-to-riches plot, actors born in the 1960s, and a Nov 2023 director–actor-brother dispute) but struggles to formulate precise search queries. It repeatedly issues overly broad rg patterns that return irrelevant documents, fails to converge on the correct corpus files, and ultimately hallucinates an incorrect answer ( The Family Man ) that partially matches some surface-level keywords.