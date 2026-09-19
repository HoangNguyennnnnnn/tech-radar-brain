---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật tiền xử lý RRR (Rewrite-Retrieve-Rerank) sử dụng LLM để viết lại truy vấn nhằm làm rõ nghĩa và tối ưu hóa kết quả truy xuất."
aliases: ["Viết lại truy vấn"]
---

# Query Rewriting (RAG)

Query Rewriting (RAG) là một kỹ thuật tiền xử lý (pre-retrieval) trong [[Advanced RAG]] nhằm cải thiện chất lượng của truy vấn trước khi thực hiện quá trình truy xuất. Kỹ thuật này, thường được gọi là RRR (Rewrite-Retrieve-Rerank), sử dụng một [[Large Language Model]] (LLM) nhỏ để viết lại truy vấn ban đầu của người dùng.

**Mục đích:**
*   Làm rõ truy vấn mơ hồ.
*   Mở rộng truy vấn để bao gồm các từ khóa hoặc ngữ cảnh liên quan.
*   Điều chỉnh truy vấn để phù hợp hơn với cách lập chỉ mục của cơ sở dữ liệu.
*   Tối ưu hóa truy vấn cho các hệ thống truy xuất cụ thể.

**Cách thức hoạt động:**
Một mô hình ngôn ngữ nhỏ (ví dụ: T5-large) được huấn luyện để nhận một truy vấn đầu vào và tạo ra một hoặc nhiều phiên bản truy vấn được viết lại. Quá trình huấn luyện này thường sử dụng [[Học tăng cường]] (RL) để tối ưu hóa khả năng của mô hình trong việc tạo ra các truy vấn dẫn đến kết quả truy xuất tốt hơn.

**Ví dụ:**
Nếu truy vấn ban đầu là "AI Karpathy", mô hình có thể viết lại thành "Andrej Karpathy AI research" hoặc "Andrej Karpathy's work on large language models" để cung cấp ngữ cảnh rõ ràng hơn cho bộ truy xuất.

Query Rewriting (RAG) là một phần quan trọng trong việc tối ưu hóa [[Retrieval Augmented Generation]] và thường được kết hợp với các kỹ thuật khác như [[Query Expansion (RAG)]] và [[Re-ranking (RAG)]].

## Liên quan
- [[Retrieval Augmented Generation]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Personalized PageRank (PPR)]]
- [[Modular RAG]]
- [[Microsoft GraphRAG]]
- [[RAG truyền thống]]
- [[Retrieval Encoders]]
- [[FLARE]]
- [[Self-RAG]]
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[GraphRAG]]
- [[Small-to-Big Retrieval]]
- [[Corrective RAG]]
- [[Chunk Compression (RAG)]]
- [[Query Decomposition (RAG)]]