---
type: concept
source_count: 5
sources:
- Semantic_search
- Information_retrieval
- 2026-05-29_Tim_hieu_ve_GraphRAG_v2
- Vector_database
status: draft
tags:
- type/concept
updated: '2026-12-05'
summary: Quá trình tìm kiếm các mục dữ liệu tương đồng trong không gian vector bằng
  cách đo khoảng cách giữa các embedding, thường dùng Vector Database.
aliases:
- Tìm kiếm tương đồng
---

# Similarity Search

Similarity Search (Tìm kiếm tương đồng) là quá trình tìm kiếm các mục dữ liệu tương tự về mặt ngữ nghĩa hoặc đặc điểm với một truy vấn nhất định. Khác với tìm kiếm khớp chính xác (exact match), Similarity Search tập trung vào việc tìm kiếm các mục có ý nghĩa hoặc đặc trưng tương đồng trong không gian biểu diễn.

## Cách hoạt động
Quá trình này dựa trên việc so sánh các embedding của dữ liệu trong không gian vector:
1. Biểu diễn dữ liệu dưới dạng vector số.
2. Đo lường khoảng cách hoặc độ tương đồng (ví dụ: [[Cosine similarity]]) giữa vector truy vấn và các vector dữ liệu.

Các [[Vector Database]] là công cụ lý tưởng cho Similarity Search vì chúng được tối ưu hóa để lưu trữ và truy xuất các vector, thường sử dụng các [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Approximate Nearest Neighbor]] (ANN) để tăng tốc độ tìm kiếm trên quy mô lớn.

## Liên quan
- [[SBERT Similarity]]
- [[Embedding Cache]]
- [[Retrieval & Search Performance Metrics]]
- [[Semantic Search]]
- [[Vector Database]]
- [[Approximate Nearest Neighbor]]