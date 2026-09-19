---
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật phân rã truy vấn phức tạp thành các sub-query đơn giản hơn để cải thiện khả năng truy xuất và bao phủ thông tin trong RAG."
aliases: ["Phân rã truy vấn"]
---

# Query Decomposition (RAG)

**Query Decomposition** là một kỹ thuật phân rã một truy vấn phức tạp của người dùng thành các sub-query đơn giản, nguyên tử hơn trong bối cảnh [[Retrieval Augmented Generation]] (RAG).

**Mục đích:**
*   Giải quyết các truy vấn phức tạp chứa các toán tử logic (ví dụ: loại trừ, phủ định), hoặc yêu cầu tổng hợp thông tin từ nhiều nguồn.
*   Hỗ trợ các tác vụ [[Multi-hop Question Answering (QA)]] bằng cách chia nhỏ vấn đề thành các bước nhỏ hơn.

**Lợi ích:**
*   Tối đa hóa recall bằng cách truy xuất tài liệu độc lập cho từng sub-query.
*   Đảm bảo bao phủ các nhu cầu thông tin phức tạp mà một truy vấn đơn lẻ có thể bỏ lỡ.

**Thách thức:**
*   Có thể dẫn đến việc truy xuất quá nhiều tài liệu, gây ra nhiễu (noise) và chi phí tính toán cao.
*   Số lượng tài liệu lớn có thể vượt quá cửa sổ ngữ cảnh của [[Large Language Model]] (LLM), dẫn đến việc cắt bớt thông tin quan trọng hoặc gây ra [[Lost in the Middle Problem]] và [[Attention Dilution]].
*   Việc giới thiệu tài liệu không liên quan làm giảm chất lượng tạo sinh (generation) của LLM.
*   Các phương pháp phân bổ tài liệu truyền thống thường truy xuất một số lượng tài liệu cố định cho mỗi sub-query, không thích ứng với tiện ích thực tế của chúng.

**Giải pháp được đề xuất trong [[Bandit Learning and Sub-Query Decomposition for Retrieval]]**:
Kết hợp với [[Multi-Armed Bandit (MAB)]] để phân bổ ngân sách truy xuất một cách thích ứng giữa các sub-query, cân bằng giữa [[Exploitation-Exploration Dilemma]]. Điều này giúp chọn lọc các tài liệu liên quan hiệu quả hơn, giảm nhiễu và tối ưu hóa việc sử dụng cửa sổ ngữ cảnh của LLM.

**Liên quan đến:** [[Retrieval Augmented Generation]], [[Bandit Learning and Sub-Query Decomposition for Retrieval]], [[Multi-hop Question Answering (QA)]], [[Prompt engineering]], [[Large Language Model]].

## Liên quan
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[MuSiQue (Benchmark)]]
- [[Corrective RAG]]
- [[Agentic RAG Taxonomy]]
- [[Modular RAG Flow Patterns]]
- [[Chunk Compression (RAG)]]
- [[Re-ranking (RAG)]]
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[Query Rewriting (RAG)]]
- [[Knowledge Graph]]
- [[Microsoft GraphRAG]]
- [[Global Queries]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Modular RAG]]
- [[GraphRAG]]