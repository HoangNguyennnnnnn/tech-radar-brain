---
source_count: 3
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
summary: Cơ chế bộ nhớ lưu trữ các cặp Key-Value của token đã xử lý trong LLM để tránh
  tính toán lại, giúp tăng tốc độ suy luận và giảm chi phí.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Key-Value Cache"]
---

Trong kiến trúc của các mô hình ngôn ngữ lớn (LLM), **KV Cache (Key-Value Cache)** là một cơ chế bộ nhớ dùng để lưu trữ các cặp Khóa (Key - K) và Giá trị (Value - V) của các token đã được xử lý trước đó trong một chuỗi. 

Cơ chế này giúp tránh việc phải tính toán lại các phép toán attention cho mỗi token mới trong quá trình tạo sinh (inference/decoding), từ đó tăng tốc độ suy luận và giảm chi phí vận hành.

## Cơ chế hoạt động

Trong một mô hình Transformer, mỗi token đầu vào được chuyển đổi thành các vector Query (Q), Key (K) và Value (V). 

* **Giai đoạn Prefill (Điền trước):** Khi xử lý chuỗi đầu vào ban đầu, mô hình tính toán các vector K và V cho tất cả các token này và lưu chúng vào KV Cache.
* **Giai đoạn Decoding (Giải mã tuần tự):** Khi mô hình tạo ra từng token tiếp theo:
  1. Thay vì tính toán lại các vector K và V cho tất cả các token trước đó ở mỗi bước, mô hình chỉ cần tính toán Q, K, V cho duy nhất token mới nhất.
  2. Vector K và V mới này được thêm (append) vào KV Cache hiện có.
  3. Mô hình sử dụng vector Q của token hiện tại để truy vấn (attention) trên toàn bộ KV Cache (bao gồm cả các token cũ và token mới nhất) để tính toán phân phối xác suất cho token kế tiếp.

### Lợi ích
* **Tăng tốc độ suy luận:** Giảm đáng kể số lượng phép tính cần thiết ở mỗi bước tạo sinh, đặc biệt là đối với các chuỗi dài.
* **Giảm chi phí tính toán:** Tiết kiệm tài nguyên phần cứng bằng cách loại bỏ các phép tính attention dư thừa trên các token đã qua.

---

## Thách thức và Nút thắt cổ chai

Mặc dù mang lại hiệu quả lớn, KV Cache đối mặt với những giới hạn nghiêm trọng khi xử lý ngữ cảnh dài:
* **Tăng trưởng tuyến tính:** Kích thước của KV Cache tăng tuyến tính với độ dài ngữ cảnh và kích thước batch. Đối với các hệ thống xử lý ngữ cảnh dài, KV Cache trở thành một nút thắt cổ chai cực kỳ nghiêm trọng về dung lượng bộ nhớ GPU và độ trễ truyền tải dữ liệu (I/O).
* **Hiện tượng [[Attention Dilution]] (Pha loãng chú ý):** Khi quy mô tài liệu tăng lên, hiệu năng của cơ chế full-context KV cache bắt đầu suy giảm do hiện tượng [[Attention Dilution]]. 
  * *Ví dụ thực tế:* Trên tập dữ liệu Policygenius (curated, 30 bài viết, ~67K tokens, chiếm 70% cửa sổ ngữ cảnh 96K), [[Full-context KV cache inference]] vượt trội RAG (4.38 vs 4.08/5) và đạt tốc độ TTFT (Time to First Token) nhanh hơn 7.3×. Tuy nhiên, khi mở rộng quy mô lên 80 tài liệu [[RepLiQA]] thô mỗi chủ đề (55–95K tokens, chiếm 57–99% cửa sổ ngữ cảnh), [[Attention Dilution]] khiến chất lượng của full-context giảm xuống dưới RAG (3.47 vs 3.64).
* **[[Compilation Gap]] (Khoảng cách biên dịch):** Việc biên dịch mù (blind compilation) [[Raw sources|tài liệu thô]] thành một wiki tĩnh để giảm tải bộ nhớ thường thất bại thảm hại do LLM compiler nén quá đà (2–3× so với mục tiêu), làm mất các sự kiện quan trọng và chỉ đạt điểm số 2.14–2.32 so với 3.47 của tài liệu thô (tỉ lệ lỗi thảm họa lên tới 53–60%). Để giải quyết vấn đề này, các thuật toán như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] đã được phát triển.

---

## Các hướng Tối ưu hóa và Quản lý

Để giải quyết các nút thắt cổ chai về bộ nhớ và hiệu năng của KV Cache, nhiều kỹ thuật và kiến trúc đã được phát triển:

* **Tối ưu hóa phần cứng và thuật toán prefill:**
  * *MInference (Jiang et al. 2024):* Giải quyết trực tiếp nút thắt cổ chai prefill bằng cách xác định các mẫu attention thưa động (dynamic sparse attention patterns bao gồm: A-shape, Vertical-Slash, Block-Sparse) trong mỗi attention head và chỉ tính toán các mục quan trọng, đạt tốc độ prefill nhanh hơn tới 10× trên ngữ cảnh dài mà không cần tinh chỉnh mô hình.
* **[[Nén KV Cache]] trực tiếp:**
  * Các phương pháp như [[Attention Matching (KV Cache Compression)]], [[Cartridges (KV Cache Compression)]], hay [[KVzip]] thực hiện cắt giảm dung lượng cache bằng cách loại bỏ các mục nhập ít quan trọng. Tuy nhiên, các phương pháp này gặp hạn chế khi tích hợp vào các công cụ suy luận hiện đại (như [[vLLM]] hoặc [[SGLang]]) do phân bổ ngân sách không đồng đều giữa các attention head và layer, hoặc yêu cầu bước prefill dài gấp 2-3 lần thông thường.
* **Nén ngữ cảnh đầu vào (Soft-token Compression):**
  * Thay vì can thiệp trực tiếp vào KV Cache, các mô hình [[Encoder-decoder compressor]] như [[Latent Context Language Models (LCLMs)]] nén toàn bộ ngữ cảnh đầu vào thành các latent embedding ngắn hơn trước khi đưa vào decoder, giúp tối ưu hóa toàn diện cả tốc độ prefill lẫn dung lượng KV Cache.

---

## Liên kết hệ thống LLM Wiki
* [[Cache-Augmented Generation (CAG)]]
* [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
* [[Online WiCER]]
* [[Latent Context Language Models (LCLMs)]]
* [[Embedding Cache]]

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

WiCER: Wiki-memory Compile, Evaluate, Refine
Iterative Knowledge Compilation for LLM Wiki
Systems
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
TheLLM Wikipattern—to compile and provide domain knowledge into a persistent
artifact and serve it to LLMs via KV cache inference—promises context access
at sub-second latency with zero retrieval failure. Realizing this requires solving
thecompilation gap: LLM-compilation distilling raw documents into a wiki with-
out catastrophically discarding critical facts. We characterize this gap across 17
[[RepLiQA]] domains (6,800 questions): we observe that full-context KV cache infer-
ence outperforms RAG on curated knowledge (4.38 vs. 4.08/5, 7.3× faster TTFT)
but degrades below RAG at scale due to [[Attention Dilution]], and blind compilation
fails entirely (2.14–2.32 vs. 3.46, 53–60% catastrophic failure rate). To address the
[[Compilation Gap]], we proposeWiCER(Wiki-memory Compile, Evaluate, Refine),
an iterative algorithm inspired by counterexample-guided abstraction refinement
(CEGAR) that closes this gap. WiCER evaluates compiled wikis against diagnostic
probes, identifies dropped facts, and forces their preservation in subsequent compi-
lations. One to two iterations recover 80% of lost quality (mean 3.24 vs. 3.47 for
raw full-context across the 15 topics with baselines), reducing catastrophic failures
by 55% relative. An ablation across all 17 topics confirms that targeted diagnosis
(+0.95), not generic pinning (+0.16), drives the gains. All code and benchmarks
are released for reproducible research.
1 Introduction
A growing class of user-facing AI applications—customer support chatbots, domain-specific assistants
and systems (e.g., legal, insurance, etc.), interactive knowledge bases—must satisfy two competing
requirements simultaneously: answers must be grounded in authoritative domain knowledge, and
response latency must be low enough for real-time conversational interaction. Retrieval-augmented
generation (RAG) Lewis et al. [2020], Gao et al. [2024] addresses grounding by retrieving relevant
document chunks at query time, but adds retrieval latency and risks missing relevant context when
the retriever fails.
A fundamentally different approach is gaining interest: rather than retrieving fragments at query
time,compiledomain knowledge into a persistent artifact and let the model reason over the full
collection. Karpathy’sLLM Wikipattern Karpathy [2026] articulates this vision—a three-layer
architecture of [[Raw sources]], compiled wiki, and structured schemas, where “knowledge is compiled
once and then kept current, not re-derived on every query.” Chanet al.formalize the same intuition
asCache-Augmented Generation(CAG) Chan et al. [2025]: preload all knowledge into the context
and cache the resulting KV states.
Preprint.
arXiv:2605.07068v1  [cs.CL]  8 May 2026

In this paper, we argue thatfull-context KV cache inference is a practical, deployable im-
plementation of the LLM Wiki pattern. By loading a curated document collection into a
model’s context window and persisting the KV cache states (e.g., viallama.cpp’s prompt caching
(–cache-prompt) ggml-org [2024]), every subsequent query is served against the full knowledge
base with sub-second latency, while minimizing retrieval failure risk and chunk-boundary information
loss.
RAG baseline.The alternative embeds queries and retrieves the top- k most relevant document
chunks, constructing a focused prompt with only the retrieved passages Lewis et al. [2020], Karpukhin
et al. [2020]. This dramatically reduces per-query token consumption but risks missing relevant
information when retrieval fails.
[[Compilation Gap]].[[Full-context KV cache inference]] delivers on the LLM Wiki approach when
knowledge is pre-compiled: e.g., using the 30 curated articles of the Policygenius corpus (67K tokens,
70% of the 96K context window), it outperforms RAG (4.38 vs. 4.08/5) with 7.3× faster TTFT
(Section 4). But the approach breaks at scale: on 80 raw [[RepLiQA]] documents Montero et al. [2024]
per topic (55–95K tokens, filling 57–99% of the window) across 17 domains, [[Attention Dilution]]
degrades full-context quality below RAG (3.47 vs. 3.64; Section 5). The natural fix—compiling raw
documents into a structured wiki—fails catastrophically due to information loss at compilation: the
LLM compiler over-compresses 2–3× beyond targets, discarding critical facts and scoring 2.14–2.32
vs. 3.47 for raw full-context (Section 6).
WiCER.We proposeWiCER(Wiki-memory Compile, Evaluate, Refine), an iterative algorithm
that closes this [[Compilation Gap]]. Inspired by CEGAR Clarke et al. [2000]—which refines an abstract
model whenever a spurious counterexample reveals inadequate precision—WiCER evaluates each
compiled wiki against diagnostic probes, diagnoses which facts the compiler dropped, and forces the
next compilation to preserve them. Across seventeen topics, one to two WiCER iterations recover
80% of the quality lost by blind compilation (mean 3.24 vs. 3.47 for raw full-context, 15 topics with
baselines), reducing catastrophic failures by 55% relative (Section 7). Critically, in deployed systems
the real query stream could act as a free, continuously updated probe set: frequently asked questions
naturally surface the facts users nee

[[Streaming Knowledge Compilation]]: Proactive
Materiality-Scored Pinning for Time-Evolving LLM
Wikis
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
LLM wiki systems compile knowledge into pre-filled KV caches for efficient infer-
ence, but assume a static corpus—an assumption that fails whenever the underlying
information landscape evolves continuously. We formalizeStreaming Knowledge
Compilation: given a document stream, a fixed token budget, and future queries un-
known at ingestion time, maintain a compiled wiki that minimizes cumulative regret
against an offline oracle with perfect foresight. The enabling insight is amateriality
signal ϕt(k, n)∈[0,1] that scores the informational importance of document n for
entity k at time t and acts as a surrogate for query relevance, permitting proactive
pinning before queries arrive; we prove an O(√TlogK) regret bound where the
prediction-error term ε=E[|ϕ t − ˆϕt|] is the only domain-specific quantity. We
instantiate the framework in two domains:finance, where ϕt is abnormal stock
volatility predicted by a frozen [[Llama 3.1 8B]] classification head (AUROC = 0.728
on 76K articles, strict temporal split; 1.49× higher realized forward volatility for
predicted-material articles); andWikipedia, where ϕt is the Abnormal Edit Ratio
(AER), a cross-sectionally normalized edit velocity—demonstrating that the same
algorithm generalizes to non-financial streaming corpora under a different signal.
End-to-end QA evaluation on 173 matched pairs (finance) and 119 matched pairs
(Wikipedia) reveals a pervasive [[LLM-as-judge confound]] on post-training facts, es-
tablishing that regret analysis—not absolute QA scores—is the reliable evaluation
metric for compiled knowledge systems. Finance cumulative regret converges to
−20.0 (−0.12/step); Wikipedia regret is +16.0 (+0.13/step), with positive sign
confirming that Wikipedia edit content is genuinely post-training—richer context
consistently improves scores (No Wiki 3.80 vs. Oracle 4.74)—eliminating the
confound present in the finance evaluation. The predictive CEGAR formalization
and O(√TlogK) guarantee apply to any domain where knowledge gaps can be
predicted from streaming signals.
1 Introduction
The emergence of LLM wiki systems [Huerta, 2026, Chan et al., 2025] has established a compelling
alternative to [[Retrieval Augmented Generation]] (RAG) [Lewis et al., 2020]: rather than retrieving
documents at query time, onecompilesa corpus into a structured wiki and pre-fills the LLM’s KV
cache, enabling fast, grounded inference without retrieval latency. The [[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER algorithm]] [Huerta,
2026] formalizes this compilation through an iterativeCompile–Evaluate–Refineloop inspired by
counterexample-guided abstraction refinement (CEGAR) [Clarke et al., 2000]: compile a wiki,
evaluate it against probe questions, diagnose missing facts,pinthem, and recompile.
Preprint.
arXiv:2606.09877v1  [cs.LG]  3 Jun 2026

This framework implicitly assumes astaticunderlying corpus. In practice, this assumption fails
across a wide range of high-value domains. Consider a financial analyst wiki compiled on a Friday
evening for a portfolio of 50 stocks: by Monday morning, a DOJ antitrust investigation may have been
announced, an earnings surprise reported, or a CEO departed. Consider a medical [[Knowledge base]] for
clinical decision support: a drug recall, trial result, or updated dosing guideline may arrive overnight.
Consider a Wikipedia-backed QA system: the pages for major AI companies or geopolitical events
may receive hundreds of edits in a single day around a breaking development. In each case, the
wiki is stale before it is ever queried, and the fundamental challenge is not merelyupdatingit—it is
decidingwhichof the hundreds of daily documents warrant incorporation within a fixed token budget.
Our key insight is that the CEGAR “counterexample” need not be discovered reactively through QA
failures. Amateriality signal ϕt(k, n)∈[0,1] —scoring the informational importance of document n
for entity k at time t—can serve as a proxy for query relevance, enabling proactive pinning before
any query exposes a knowledge gap. What this signal is concretely is domain-specific: in finance, it
is [[Abnormal Stock Volatility]]; in Wikipedia, it is abnormal edit velocity. But the algorithm, theory, and
guarantees are entirely agnostic to this choice. This transforms the WiCER refinement loop from
reactive diagnosis toproactive, prediction-drivenknowledge maintenance.
We introduceOnline WiCER, an algorithm that operates on a continuous news stream:
1.Mine: Extract candidate facts from incoming news articles.
2. Score: Assess each fact’smarginalvalue using a state-aware scorer: a regression head on
the same frozen backbone that conditions on the current pin set, estimating the expected
regret reduction of each candidate given what is already pinned.
3. Pin: Greedily select facts that maximise marginal regret reduction under the token budget,
evicting stale pins via a decay-weighted priority queue.
4. Compile: Perform incremental wiki updates daily and full WiCER recompilation every Tr
steps.
Contributions.
1. Streaming Knowledge Compilationformalized as a budget-constrained online optimiza-
tion problem: maintain a compiled wiki against a streaming corpus,

End-to-End Context Compression at Scale
Ang Li ♠▲⋆1 Sean McLeish ♥⋆ Haozhe Chen ♣⋆ Nimit Kalra ♦
Zaiqian Chen ♦ Artem Gazizov ⋆ Venkata Anoop Suhas Kumar Morisetty ♦
Bhavya Kailkhura • Harshitha Menon • Zhuang Liu ♣ Brian R. Bartoldson •
Tom Goldstein ♥ Sanae Lotfi ■2 Micah Goldblum ♦‡ Pavel Izmailov ♠‡
♠New York University ▲Modal Labs ♥University of Maryland ♣Princeton University
♦Columbia University ⋆Harvard University • Lawrence Livermore National Laboratory
■FAIR at Meta
⋆Equal contribution, correspondence toal6843@nyu.edu, smcleish@umd.edu, hc5019@princeton.edu
‡Equal advising, correspondence tomicah.g@columbia.edu, pi390@nyu.edu
[[Long-Context Language Model Inference]] is bottlenecked by memory, as the KV cache grows with
context length. Recent techniques to compress the KV cache fall short: they either degrade model
quality substantially or require considerable time and compute to compress a single long prompt.
Furthermore, many methods require the input to fit within the target model’s context window, and are
generally incompatible with modern production inference engines. Encoder-decoder compressors,
which map a long token sequence to a shorter sequence of latent [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]] consumed by a
decoder, are an appealing alternative in principle. However, existing approaches are not competitive
with KV cache compression on the accuracy-efficiency frontier. In this work, we revisit encoder-
decoder compression and close this gap. We first perform an architecture search, pre-training many
variants from scratch to determine how best to design and train encoder-decoder compressors.
Guided by our findings, we continually pre-train a family of 0.6B-encoder, 4B-decoder models on
over 350B tokens each, at compression ratios of 1:4, 1:8, and 1:16. We introduceLatent Context
Language Models(LCLMs), a family of compressors that improve the Pareto frontier across general-
task performance, compression speed, and peak memory usage. We demonstrate that LCLMs serve
as efficient backbones for long-horizon agents, letting the agent skim through a compressed long
context and adaptively expand relevant segments on demand.
Models: huggingface.co/latent-context
/githubCode: github.com/LeonLixyz/LCLM
1 Introduction
Reasoning over long contexts is a crucial capability for state-of-the-art Large Language Models (LLMs), as it
enables them to parse long documents, engage in multi-turn conversations, and perform long-horizon agentic tasks.
However, in production systems, the input context, working horizon, and memory can grow to millions of tokens,
making inference increasingly constrained by memory and latency due to the growth of the KV cache (Hooper et al.,
2024). Even when inputs fit within the model’s maximum context window, models often struggle to reliably use
information distributed across long contexts (Liu et al., 2024b; An et al., 2025). As a result, context and memory
management have emerged as critical systems and modeling challenges for deploying long-horizon LLM systems.
A natural response is to reduce the size of the KV cache directly. KV cache compression methods reduce the memory
footprint of cached activations by evicting cache entries (Li et al., 2024c; Devoto et al., 2025; Kim et al., 2025; Zweiger
et al., 2026) or training a compact cache offline (Eyuboglu et al., 2025). However, they have important limitations for
general long-context inference. Many methods still require the full context to be prefilled before compression, and
some require substantial additional time or memory beyond the original prefill. Query-dependent methods produce
caches that are difficult to reuse across turns (Li et al., 2024b), while methods that evict caches non-uniformly across
attention heads and layers (Kim et al., 2025) are difficult to integrate with modern inference engines that assume a
shared sequence length across the cache.
1Work completed during an internship at Modal.
2Served solely in an advisory role for this paper. All model training and data processing were conducted entirely outside of Meta.
1
arXiv:2606.09659v1  [cs.CL]  8 Jun 2026

10 1
 100
TTFT (s)
20
40
60
80Accuracy (%)
RULER @ 4k Context
8.8× faster
100 101
TTFT (s)
25
30
35
40
45EN-16 macro (%)
LongBench @ 64k Context
5.2× faster
Compression Ratio Compression Methods
4×
8×
16×
No Compression
[[LCLM (Latent Context Language Models)|LCLM 0.6B-4B]] (Ours)
4×
8×
16×
No Compression
LCLM 0.6B-4B (Ours)
[[SnapKV]]
[[SnapKV]] (Query-Aware)
[[SnapKV]] (Self-Study)
Expected Attention
[[KVzip]]
FastKVzip
Attention Matching (fast)
Attention Matching
Figure 1Our Latent Context Language Models achieve high quality compression while being fast and memory
efficient.We show RULER (Hsieh et al., 2024) (left) and LongBench (Bai et al., 2024) (right) accuracy vs. TTFT (time to first
token) per sample on a single H200. All methods are based on the same decoderQwen3-4B-Instruct-2507 (Yang et al., 2025). We
see that our models lie on a new Pareto frontier, compressing contexts much faster while maintaining high accuracy, especially
for high compression ratios. KV cache compression baselines appear as vertical lines because the context is prefilled the same
way regardless of compression ratio, and the eviction operation is much faster than the prefill time.
Encoder-decoder soft-token methods (e.g. Lin et al., 2025; Ge et al., 2023; Chevalier et al., 2023; Liao et al.,