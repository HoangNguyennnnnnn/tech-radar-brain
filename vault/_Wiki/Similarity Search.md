---
source_count: 5
sources:
- '[[Semantic_search|Wikipedia: Semantic search]]'
- '[[Information_retrieval|Wikipedia: IR]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[Vector_database|Vector database]]'
- 00_Inbox\Semantic_search.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Quá trình tìm kiếm các mục dữ liệu tương đồng trong không gian vector bằng cách đo khoảng cách giữa các embedding, thường dùng Vector Database."
aliases: ["Tìm kiếm tương đồng"]
---

# Similarity Search

Similarity Search (Tìm kiếm tương đồng) là quá trình tìm kiếm các mục dữ liệu tương tự về mặt ngữ nghĩa hoặc đặc điểm với một truy vấn nhất định. Khác với tìm kiếm khớp chính xác (exact match), Similarity Search tập trung vào việc tìm kiếm các mục có ý nghĩa hoặc đặc trưng tương đồng trong không gian biểu diễn.

## Cách hoạt động
Quá trình này dựa trên việc so sánh các embedding của dữ liệu trong không gian vector:
1. Biểu diễn dữ liệu dưới dạng vector số.
2. Đo lường khoảng cách hoặc độ tương đồng (ví dụ: [[Cosine similarity]]) giữa vector truy vấn và các vector dữ liệu.

Các [[Vector Database]] là công cụ lý tưởng cho Similarity Search vì chúng được tối ưu hóa để lưu trữ và truy xuất các vector, thường sử dụng các thuật toán [[Approximate Nearest Neighbor]] (ANN) để tăng tốc độ tìm kiếm trên quy mô lớn.

## Liên quan
- [[Embedding Cache]]
- [[Retrieval & Search Performance Metrics]]
- [[Semantic Search]]
- [[Vector Database]]
- [[Approximate Nearest Neighbor]]