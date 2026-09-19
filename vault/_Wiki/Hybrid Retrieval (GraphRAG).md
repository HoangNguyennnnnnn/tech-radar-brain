---
source_count: 1
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
summary: Phương pháp truy xuất kết hợp tìm kiếm vector ngữ nghĩa và duyệt đồ thị tri
  thức để giải quyết các câu hỏi phức tạp.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: []
---

# Hybrid Retrieval (GraphRAG)

Hybrid Retrieval (GraphRAG) là một phương pháp [[Information retrieval|truy xuất thông tin]] kết hợp nhiều chiến lược khác nhau để tận dụng tối đa ưu điểm của từng phương pháp. Trong bối cảnh [[GraphRAG]], nó đặc biệt đề cập đến việc kết hợp:
1.  **Tìm kiếm vector ngữ nghĩa ([[Semantic Search]])**: Sử dụng các [[Vector Database|vector]] biểu diễn ngữ nghĩa của văn bản để tìm kiếm các đoạn thông tin có liên quan dựa trên độ tương đồng ngữ nghĩa.
2.  **Duyệt đồ thị (Graph [[Thuật toán — Multi-hop & Bandit|Traversal]])**: Khám phá các mối quan hệ và liên kết giữa các Thực thể (Nodes) và Mối quan hệ (Edges) trong [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs).

**Mục đích:**
Sự kết hợp này cho phép [[GraphRAG]] giải quyết các câu hỏi phức tạp một cách hiệu quả hơn, đặc biệt là các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] và [[Global Queries]]. Nó tận dụng cả khả năng hiểu ngữ cảnh sâu sắc của các mô hình nhúng ([[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) và khả năng khám phá các liên kết cấu trúc rõ ràng của đồ thị, mang lại kết quả truy xuất toàn diện và chính xác hơn.

Đây là một trong bốn bước chính trong kiến trúc hoạt động của [[GraphRAG]].

## Liên quan
- [[NexusFramework]]
- [[DynamicRouter]]
- [[Hippocampus (HippoRAG)]]
- [[Knowledge base]]
- [[Named entity recognition]]
- [[Information retrieval]]
- [[Graph database]]
- [[Multimodal RAG]]
- [[GFM-RAG]]
- [[Community structure]]
- [[Retrieval Encoders]]
- [[Multi-modal Search]]
- [[Modular RAG]]
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[Agentic RAG]]
- [[Corrective RAG]]
- [[Retrieval Augmented Generation]]
- [[Microsoft GraphRAG]]