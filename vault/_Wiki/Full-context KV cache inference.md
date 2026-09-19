---
source_count: 4
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260507068_WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming]]'
- '[[Retrieval_augmented_generation]]'
status: draft
summary: Phương pháp tải toàn bộ tài liệu vào cửa sổ ngữ cảnh và duy trì trạng thái
  KV Cache để thay thế cho việc truy xuất RAG truyền thống.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: ["Cache-Augmented Generation"]
---

# Full-context KV cache inference

Full-context KV cache inference là một phương pháp triển khai thực tế của [[LLM Wiki Pattern by Andrej Karpathy]] và [[Cache-Augmented Generation (CAG)]]. Thay vì truy xuất các đoạn tài liệu tại thời điểm truy vấn (như trong [[Retrieval Augmented Generation]]), phương pháp này tải toàn bộ bộ sưu tập tài liệu đã được biên dịch (curated document collection) vào cửa sổ ngữ cảnh (context window) của [[Large Language Model]] và duy trì các trạng thái [[KV Cache]] (ví dụ: thông qua tính năng prompt caching của `llama.cpp`).

**Ưu điểm:**
*   **Độ trễ thấp:** Các truy vấn tiếp theo được phục vụ dựa trên toàn bộ [[Knowledge base]] với độ trễ dưới giây (sub-second latency).
*   **Giảm rủi ro lỗi truy xuất:** Loại bỏ hoàn toàn rủi ro lỗi truy xuất (retrieval failure) và mất thông tin tại ranh giới đoạn (chunk-boundary information loss).
*   **Hiệu suất cao trên tri thức tuyển chọn:** Trên các tập tri thức được tuyển chọn như [[Policygenius (Corpus)]], nó vượt trội hơn [[Retrieval Augmented Generation]] về chất lượng (4.38 so với 4.08/5) và tốc độ (nhanh hơn 7.3 lần TTFT - Time To First Token).

**Nhược điểm và Thách thức:**
*   **[[Attention Dilution]]**: Khi số lượng [[Raw sources|tài liệu thô]] tăng lên (ví dụ: 80 tài liệu [[RepLiQA]] mỗi chủ đề), chất lượng của Full-context KV cache inference có thể suy giảm xuống dưới mức của [[Retrieval Augmented Generation]].
*   **[[Information Loss (Compilation)]]**: Nếu tài liệu thô được biên dịch mù quáng thành wiki, thông tin quan trọng có thể bị mất một cách thảm khốc, dẫn đến hiệu suất kém nghiêm trọng. Đây là vấn đề chính mà [[Compilation Gap]] và [[WiCER]] tìm cách giải quyết.
*   **[[Lost in the Middle Problem]]**: Phương pháp này kế thừa vấn đề "mất giữa" khi thông tin quan trọng nằm ở giữa một ngữ cảnh quá dài, khiến LLM khó truy xuất.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Cache-Augmented Generation (CAG)]], [[KV Cache]], [[Retrieval Augmented Generation]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Compilation Gap]], [[WiCER]], [[Lost in the Middle Problem]], [[Policygenius (Corpus)]], [[RepLiQA]], [[Large Language Model]], [[Prompt engineering]].

## Liên quan
- [[Embedding Cache]]
- [[Nén KV Cache]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Compiler]]
- [[KV Cache Sharing and Disaggregation]]

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: RAGと[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]の違いは何ですか？

**Fact đã pin:**
- RAG hoạt động theo luồng tuyến tính (Index → Retrieve → Generate), trong khi LLM-Wiki hoạt động theo chu trình (Ingest → Compile → Lint → View → Query → Enhance).
- LLM-Wiki giúp giảm chi phí token ngữ cảnh khoảng 84-90% so với việc đọc hàng trăm tệp thô như [[RAG truyền thống]].
- LLM-as-judge thường bị nhiễu (confound) khi đánh giá các sự kiện post-training, khiến regret analysis trở thành thước đo tin cậy hơn so với điểm QA tuyệt đối.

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
artifact and serve it to LLMs via [[KV Cache]] inference—promises context access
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
architecture of raw sources, compiled wiki, and structured schemas, where “knowledge is compiled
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
Compilation gap.Full-context KV cache inference delivers on the LLM Wiki approach when
knowledge is pre-compiled: e.g., using the 30 curated articles of the Policygenius corpus (67K tokens,
70% of the 96K context window), it outperforms RAG (4.38 vs. 4.08/5) with 7.3× faster TTFT
(Section 4).