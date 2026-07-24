---
aliases:
- Semantic Search
- Tìm kiếm ngữ nghĩa
source_count: 5
sources:
- '[[Semantic_search|Wikipedia: Semantic search]]'
- '[[Information_retrieval|Wikipedia: IR]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[Vector_database|Vector database]]'
- 00_Inbox\Semantic_search.md
status: review
summary: Tìm kiếm theo nghĩa (hiểu ý định + ngữ cảnh) thay vì khớp từ khoá — dùng
  vector embedding.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-24'
---

# Semantic Search

Tìm kiếm **theo nghĩa** (ngữ cảnh và ý định người dùng - intent + contextual meaning) thay vì chỉ khớp từ khoá truyền thống (lexical search như [[Thuật toán — BM25|BM25]]/TF-IDF). Hệ thống hiểu được ý định thực sự của người hỏi để trả về các kết quả có liên quan về mặt ngữ nghĩa, ngay cả khi chúng không chứa các từ khóa giống hệt trong truy vấn.

Trong dự án này, search wiki là **hybrid**: [[Thuật toán — BM25|BM25]] (lexical) + [[Cosine similarity|cosine]] (semantic) gộp lại — bắt được cả khớp từ khoá lẫn gần nghĩa. Đây là nền tảng cho `sb wiki query` / [[Retrieval Augmented Generation]].

## Cách hoạt động
1.  **Chuyển đổi thành vector**: Cả truy vấn và các tài liệu trong kho dữ liệu đều được chuyển đổi thành các [[Vector Database|vector]] (biểu diễn số học) trong một không gian đa chiều bằng cách sử dụng các kỹ thuật như word [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]], các mô hình nhúng (embedding models) như [[Sentence-BERT]] hoặc các [[Large Language Model]] (LLM).
2.  **So sánh độ tương đồng**: Hệ thống tính toán độ tương đồng giữa vector truy vấn và các vector tài liệu (thường sử dụng [[Cosine similarity]] thông qua cơ chế [[Similarity Search]]). Các tài liệu có độ tương đồng cao nhất sẽ được coi là có liên quan về mặt ngữ nghĩa.
3.  **Kỹ thuật bổ trợ**: Sử dụng knowledge graphs, NLU (Natural Language Understanding) để tối ưu hóa kết quả.

## Ưu điểm
*   Hiểu ý định người dùng tốt hơn.
*   Xử lý các truy vấn ngôn ngữ tự nhiên phức tạp.
*   Tìm kiếm hiệu quả ngay cả khi có sự khác biệt về từ ngữ (ví dụ: từ đồng nghĩa, cách diễn đạt khác).

## Ứng dụng
*   **[[Retrieval Augmented Generation]] (RAG)**: Là thành phần cốt lõi trong bước truy xuất của RAG, giúp tìm kiếm các đoạn văn bản liên quan để bổ sung cho LLM.
*   **[[GraphRAG]]**: Được sử dụng trong bước [[Hybrid Retrieval (GraphRAG)]] để kết hợp tìm kiếm ngữ nghĩa với duyệt đồ thị, tăng cường khả năng truy xuất thông tin.
*   **[[Personal Knowledge Management]]**: Giúp người dùng tìm kiếm và tổ chức thông tin cá nhân một cách hiệu quả hơn.
*   **Hệ thống khác**: Hệ thống khuyến nghị (đề xuất các mục dựa trên sự tương đồng ngữ nghĩa), search engines, question answering, e-commerce product search.

## Công nghệ liên quan
*   [[Vector Database]]
*   [[Thuật toán — Embeddings (EmbeddingGemma)|Embeddings]] ([[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]])
*   [[Large Language Model]]
*   [[Thuật toán — Reranker (Cross-Encoder)|Reranker]] ([[Thuật toán — Reranker (Cross-Encoder)|Cross-Encoder]])
*   [[Similarity Search]]

## Nguồn
- Wikipedia: Semantic search
- [[Information_retrieval|Wikipedia: Information retrieval]]

## Liên quan
- [[QMD (Local Search Engine)]]
- [[Multi-modal Search]]
- [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Kiến trúc tìm kiếm (Architecture Search)]]
- [[Thuật toán — Reranker (Cross-Encoder)]]