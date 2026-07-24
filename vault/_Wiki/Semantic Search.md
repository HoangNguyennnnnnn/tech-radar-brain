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

Tìm kiếm **theo nghĩa** thay vì khớp từ khoá (lexical). Hiểu *ý định* của người hỏi và ngữ
cảnh của từ trong tài liệu để trả kết quả liên quan hơn. Hệ hiện đại dùng **vector embedding**
(qua [[Vector Database]]) — biến từ/câu/tài liệu thành vector số, so khớp theo nghĩa.

Trong dự án này, search wiki là **hybrid**: [[Thuật toán — BM25|BM25]] (lexical) + [[Cosine similarity|cosine]] (semantic) gộp lại — bắt
được cả khớp từ khoá lẫn gần nghĩa. Là nền cho `sb wiki query` / [[Retrieval Augmented Generation]].

## Nguồn
- Wikipedia: Semantic search
- [[Information_retrieval|Wikipedia: Information retrieval]]

## Liên quan
- [[Multi-modal Search]]
- [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Kiến trúc tìm kiếm (Architecture Search)]]
- [[Thuật toán — Reranker (Cross-Encoder)]]

## Cập nhật [2026-07-24]

Semantic Search (Tìm kiếm ngữ nghĩa) là một phương pháp tìm kiếm thông tin tập trung vào ý nghĩa và ngữ cảnh của truy vấn, thay vì chỉ dựa vào các từ khóa chính xác. Mục tiêu là hiểu được ý định thực sự của người dùng và trả về các kết quả có liên quan về mặt ngữ nghĩa, ngay cả khi chúng không chứa các từ khóa giống hệt trong truy vấn.

**Cách hoạt động:**
1.  **Chuyển đổi thành vector**: Cả truy vấn và các tài liệu trong kho dữ liệu đều được chuyển đổi thành các [[Vector Database|vector]] (biểu diễn số học) trong một không gian đa chiều bằng cách sử dụng các mô hình nhúng (embedding models) như [[Sentence-BERT]] hoặc các [[Large Language Model]] (LLM).
2.  **So sánh độ tương đồng**: Hệ thống tính toán độ tương đồng giữa vector truy vấn và các vector tài liệu (thường sử dụng [[Cosine similarity]]). Các tài liệu có độ tương đồng cao nhất sẽ được coi là có liên quan về mặt ngữ nghĩa.

**Ưu điểm:**
*   Hiểu ý định người dùng tốt hơn.
*   Xử lý các truy vấn ngôn ngữ tự nhiên phức tạp.
*   Tìm kiếm hiệu quả ngay cả khi có sự khác biệt về từ ngữ (ví dụ: từ đồng nghĩa, cách diễn đạt khác).

**Ứng dụng:**
*   **[[Retrieval Augmented Generation]] (RAG)**: Là thành phần cốt lõi trong bước truy xuất của RAG, giúp tìm kiếm các đoạn văn bản liên quan để bổ sung cho LLM.
*   **[[GraphRAG]]**: Được sử dụng trong bước [[Hybrid Retrieval (GraphRAG)]] để kết hợp tìm kiếm ngữ nghĩa với duyệt đồ thị, tăng cường khả năng truy xuất thông tin.
*   **[[Personal Knowledge Management]]**: Giúp người dùng tìm kiếm và tổ chức thông tin cá nhân một cách hiệu quả hơn.
*   **Hệ thống khuyến nghị**: Đề xuất các mục dựa trên sự tương đồng ngữ nghĩa.

**Công nghệ liên quan:**
*   [[Vector Database]]
*   [[Thuật toán — Embeddings (EmbeddingGemma)|Embeddings]] ([[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]])
*   [[Large Language Model]]
*   [[Thuật toán — Reranker (Cross-Encoder)|Reranker]] ([[Thuật toán — Reranker (Cross-Encoder)|Cross-Encoder]])

Semantic Search là một bước tiến quan trọng so với tìm kiếm từ khóa truyền thống, mang lại trải nghiệm tìm kiếm thông minh và chính xác hơn.

## Cập nhật [2026-07-24]

Similarity Search là quá trình tìm kiếm các mục dữ liệu tương tự về mặt ngữ nghĩa với một truy vấn nhất định. Khác với tìm kiếm khớp chính xác, Similarity Search tập trung vào việc tìm kiếm các mục có ý nghĩa hoặc đặc điểm tương đồng.

Quá trình này thường dựa trên việc so sánh các embedding của dữ liệu trong không gian vector. Các [[Vector Database]] là công cụ lý tưởng cho Similarity Search vì chúng được tối ưu hóa để lưu trữ và truy xuất các vector, thường sử dụng các thuật toán [[Approximate Nearest Neighbor]] (ANN) để tăng tốc độ.

[[Vector Database]]
Semantic Search
[[Approximate Nearest Neighbor]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Semantic search cải thiện kết quả tìm kiếm bằng cách hiểu ý nghĩa ngữ cảnh (intent + contextual meaning) thay vì chỉ khớp từ khóa. Sử dụng kỹ thuật: word [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]], knowledge graphs, NLU. Phân biệt với lexical search ([[Thuật toán — BM25|BM25]]/TF-IDF). Ứng dụng: search engines, question answering, e-commerce product search.