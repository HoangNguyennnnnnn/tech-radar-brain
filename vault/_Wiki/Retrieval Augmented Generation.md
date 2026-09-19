---
type: concept
aliases:
- RAG
- Sinh tăng cường truy hồi
- Retrieval-Augmented Generation
source_count: 13
sources:
- '[[Retrieval_augmented_generation|Wikipedia: RAG]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\Retrieval_augmented_generation.md
- '[[Retrieval_augmented_generation|Retrieval augmented generation]]'
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
status: review
summary: Cho LLM truy xuất + chèn thông tin từ nguồn ngoài trước khi trả lời, thay
  vì chỉ dựa tri thức đã huấn luyện.
tags:
- domain/ai
- type/concept
updated: '2026-09-19'
---

**Retrieval Augmented Generation (RAG)** (đề xuất năm 2020 bởi Lewis et al., Facebook AI Research) là một kiến trúc kết hợp khả năng tạo sinh của mô hình ngôn ngữ (parametric memory - pre-trained LLM) với khả năng [[Information retrieval|truy xuất thông tin]] từ một kho tri thức bên ngoài (non-parametric memory - external knowledge retrieval). 

RAG cho phép LLM truy xuất và chèn thông tin mới từ nguồn ngoài trước khi trả lời, thay vì chỉ dựa vào tri thức đã huấn luyện. Bằng cách tham chiếu một tập tài liệu được chỉ định, LLM có thể sử dụng được dữ liệu **cập nhật** hoặc **riêng tư** (dữ liệu nội bộ công ty) mà model chưa từng thấy trong quá trình huấn luyện, giúp giải quyết triệt để vấn đề hallucination và knowledge cutoff.

> [!warning] So sánh với [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]
> Đối lập với pattern **[[Bản đồ — Quản lý tri thức]]** (dự án này dùng): RAG tra-cứu-lại mỗi query; hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên dịch kiến thức MỘT LẦN vào wiki rồi giữ cập nhật.

## Nguyên lý hoạt động (Pipeline chuẩn)

Một pipeline RAG tiêu chuẩn hoạt động qua 3 bước chính:

1. **Truy vấn (Query):** Người dùng đưa ra một truy vấn.
2. **Truy xuất (Retrieval):** Một bộ truy xuất (retriever - dense/sparse) tìm kiếm các tài liệu hoặc đoạn văn (chunks) liên quan nhất từ một [[Knowledge base|cơ sở tri thức]] bên ngoài (như [[Embedding Cache]], [[GraphRAG]], hoặc các tài liệu văn bản thông thường). Quá trình này thường dựa trên [[Cosine similarity]] hoặc các thuật toán truyền thống khác.
3. **Tạo sinh có điều kiện (Conditional Generation):** Các tài liệu được truy xuất (retrieved documents) cùng với truy vấn ban đầu được đưa vào ngữ cảnh (context) của LLM để tạo ra câu trả lời chính xác và có căn cứ.

## Ưu điểm và Hạn chế

### Ưu điểm
* **Cập nhật tri thức:** Cho phép LLM truy cập thông tin mới nhất mà không cần huấn luyện lại toàn bộ mô hình.
* **Giảm hallucination:** Cung cấp căn cứ thực tế cho câu trả lời, giảm khả năng tạo ra thông tin sai lệch.
* **Tính minh bạch và có thể kiểm chứng:** Câu trả lời có thể được truy ngược về các nguồn tài liệu đã được truy xuất, tăng cường khả năng giải thích (explainability).
* **Xử lý thông tin chuyên biệt:** Cho phép LLM hoạt động hiệu quả trong các lĩnh vực chuyên môn sâu hoặc dữ liệu nội bộ của tổ chức ([[Enterprise AI]]).

### Hạn chế
* **Độ trễ truy xuất (Retrieval Latency):** Việc truy xuất tài liệu tại thời điểm truy vấn có thể gây ra độ trễ, ảnh hưởng đến tốc độ suy luận và [[LLM Serving]].
* **Nhiễu truy xuất (Retrieval Noise):** Bộ truy xuất có thể lấy ra các tài liệu không liên quan hoặc chứa thông tin nhiễu, làm giảm chất lượng câu trả lời.
* **Hạn chế với câu hỏi phức tạp:** RAG vector thuần thường gặp khó khăn với các câu hỏi [[Thuật toán — Multi-hop & Bandit|đa bước]] hoặc câu hỏi vĩ mô cần liên kết nhiều thực thể cách xa nhau.

## Sự phát triển và các Biến thể nâng cao

RAG đã tiến hóa qua nhiều thế hệ kiến trúc được tổng hợp chi tiết tại [[Bản đồ — Các biến thể RAG SOTA]]:
* **[[Naive RAG]]**: Pipeline cơ bản (Retrieve -> Read).
* **[[Advanced RAG]]**: Bổ sung các kỹ thuật tối ưu hóa trước và sau truy xuất (như [[Chunk Compression (RAG)]] và Re-ranking).
* **[[Modular RAG]]**: Chia nhỏ RAG thành các module có thể tùy chỉnh và tái cấu trúc linh hoạt.

Các biến thể chuyên biệt tiêu biểu bao gồm:
* **[[GraphRAG]]**: Kết hợp [[Knowledge Graph|đồ thị tri thức]] để đi theo quan hệ thực thể, giúp giải quyết các câu hỏi phức tạp và tổng hợp thông tin vĩ mô.
* **[[Agentic RAG]]**: Sử dụng [[AI Agent]] để lập kế hoạch truy xuất và tạo sinh thông tin một cách chủ động.
* **[[Corrective RAG]]**: Tích hợp cơ chế tự sửa lỗi hoặc xác minh thông tin.
* **[[Self-RAG]]**: Mô hình tự đánh giá và cải thiện quá trình truy xuất và tạo sinh thông tin thông qua các reflection tokens.
* **[[FLARE]]**: Truy xuất chủ động khi mô hình nhận thấy sự thiếu hụt tri thức trong quá trình tạo sinh.

## So sánh với Streaming Knowledge Compilation

[[Streaming Knowledge Compilation]] và các hệ thống LLM wiki (như [[Online WiCER]]) được giới thiệu như một giải pháp thay thế hấp dẫn cho RAG. 

Thay vì truy xuất tài liệu tại thời điểm truy vấn, các hệ thống này biên dịch một corpus thành một wiki có cấu trúc và điền trước [[KV Cache]] của LLM. Điều này cho phép suy luận nhanh, có căn cứ mà không gặp độ trễ truy xuất, đổi lại là chi phí biên dịch ban đầu. Mặc dù RAG là một kỹ thuật mạnh mẽ, các hệ thống LLM wiki cung cấp một hướng tiếp cận tối ưu hơn về mặt độ trễ trong các môi trường thông tin thay đổi liên tục.

## Nguồn
- Wikipedia: Retrieval Augmented Generation
- arXiv:2606.09877 (OnlineWiCER-Streaming)

## Liên quan
- [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]]
- [[LlamaIndex]]
- [[GraphRAG-Bench]]
- [[Mem0]]
- [[RAG truyền thống]]
* [[A-MEM (Agentic Memory)]]
* [[Chunk Compression (RAG)]]
* [[Corrective RAG]]
* [[Self-RAG]]
* [[FLARE]]
* [[Entity-Relation Extraction]]
* [[LLM Serving]]
* [[Context Bottleneck]]
* [[Adaptive Retrieval (MRL)]]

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
alternative to Retrieval Augmented Generation (RAG) [Lewis et al., 2020]: rather than retrieving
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
failures. Amateriality signal ϕt(k, n)∈[

## 2. Kiến trúc hoạt động của GraphRAG
1. **Trích xuất Thực thể & Quan hệ ([[Entity-Relation Extraction]]):** LLM trích xuất các Node và Edge từ tài liệu.
2. **Xây dựng [[Knowledge Graph|Đồ thị tri thức]]:** Lưu trữ cấu trúc đồ thị (dùng [[NetworkX]] hoặc cơ sở dữ liệu như [[Neo4j]]).
3. **Phân cụm và Tóm tắt ([[Community structure|Community Detection]]):** Gom cụm các thực thể liên quan và viết báo cáo tóm tắt giúp trả lời câu hỏi vĩ mô ([[Global Queries]]).
4. **Truy vấn Kết hợp (Hybrid Retrieval):** Kết hợp tìm kiếm vector ngữ nghĩa và duyệt đồ thị.

## Links
- https://alphaxiv.org/abs/2407.21059 ([[Modular RAG]])
- https://alphaxiv.org/abs/2501.09136 ([[Agentic RAG]])
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 ([[Stable-RAG]])
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])

Retrieval Augmented Generation là kỹ thuật giúp [[Large Language Model]] truy xuất và kết hợp thông tin mới từ các nguồn dữ liệu bên ngoài, mở rộng khả năng tiếp cận thông tin cập nhật.

## Cập nhật [2026-09-19]

## Tổng quan và Nguồn gốc

Retrieval-Augmented Generation (RAG) là một kỹ thuật tiên tiến được đề xuất lần đầu tiên vào năm 2020 ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}. Công nghệ này cho phép các [[Large Language Model]] truy xuất và kết hợp các thông tin mới từ các nguồn dữ liệu bên ngoài hệ thống huấn luyện gốc ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}.

## Ứng dụng và Lợi ích

Nhờ có cơ chế RAG, các mô hình ngôn ngữ lớn có thể tận dụng dữ liệu theo từng lĩnh vực cụ thể (domain-specific) cũng như các thông tin mới được cập nhật liên tục — những yếu tố vốn không có sẵn trong tập dữ liệu huấn luyện ban đầu ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}. Phương pháp này đóng vai trò quan trọng trong hệ sinh thái của các hệ thống tri thức, kết hợp chặt chẽ với các phương pháp như [[Advanced RAG]], [[Modular RAG]], và các mô hình [[Bản đồ — Các biến thể RAG SOTA]] để tối ưu hóa hiệu suất truy hồi thông tin.

## Liên quan
- [[Retrieval & Search Performance Metrics]]
- [[Augmentation (LLM)]]
- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[Query Expansion (RAG)]]
- [[Multimodal RAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]