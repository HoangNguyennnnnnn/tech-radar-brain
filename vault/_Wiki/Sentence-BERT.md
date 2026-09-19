---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Kiến trúc sửa đổi từ BERT sử dụng pooling để tạo ra các vector câu dày đặc, hỗ trợ hiệu quả cho Semantic Search và RAG."
aliases: ["SBERT"]
---

# Sentence-BERT

Sentence-BERT là một kiến trúc được giới thiệu bởi Reimers và Gurevych [2019], được thiết kế để tạo ra các embedding câu (sentence [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) có ý nghĩa ngữ nghĩa. Nó sửa đổi kiến trúc [[Transformer (deep learning)]] của BERT để tạo ra các vector dày đặc (dense vectors) đại diện cho toàn bộ câu hoặc đoạn văn.

**Cơ chế:**
Không giống như BERT truyền thống, nơi các embedding token riêng lẻ được tạo ra, Sentence-BERT sử dụng các kỹ thuật gộp (pooling) (ví dụ: mean pooling) trên các embedding đầu ra của BERT để tạo ra một embedding duy nhất cho toàn bộ câu. Điều này cho phép so sánh trực tiếp giữa các câu hoặc đoạn văn bằng các phép đo khoảng cách như [[Cosine similarity]].

**Ứng dụng:**
Sentence-BERT đã trở thành một công cụ phổ biến và hiệu quả trong nhiều tác vụ xử lý ngôn ngữ tự nhiên, đặc biệt là trong:
*   **[[Semantic Search]] ([[Semantic Search|Tìm kiếm ngữ nghĩa]]):** Để tìm kiếm các tài liệu hoặc câu có ý nghĩa tương tự với truy vấn.
*   **[[Retrieval Augmented Generation]] (RAG):** Được sử dụng để nhúng truy vấn và các đoạn tài liệu, giúp hệ thống RAG truy xuất các đoạn văn bản liên quan một cách hiệu quả.
*   **Phân cụm văn bản (Text Clustering):** Nhóm các câu hoặc tài liệu tương tự lại với nhau.
*   **Phát hiện trùng lặp (Duplicate Detection):** Xác định các câu hoặc đoạn văn có nội dung tương tự.

**Liên quan:** [[Retrieval Augmented Generation]], [[Semantic Search]], [[Cosine similarity]], [[Transformer (deep learning)]], [[Large Language Model]].

## Liên quan
- [[FinBERT]]
- [[Transformer (deep learning)]]
- [[Structured Knowledge Compilation]]
- [[Thuật toán — Embeddings (EmbeddingGemma)]]