---
aliases:
- Vector DB
- Vector Database
- Cơ sở dữ liệu vector
source_count: 1
sources:
- '[[Vector_database|Wikipedia: Vector database]]'
status: review
summary: CSDL lưu embedding (vector) + tìm bằng approximate nearest neighbor (ANN)
  để lấy bản ghi gần nghĩa.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-23'
---

# Vector Database

Cơ sở dữ liệu lưu **embedding** (vector) của dữ liệu trong không gian vector, dùng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]]
**approximate nearest neighbor (ANN)** để tìm bản ghi *gần nghĩa* với truy vấn — khác CSDL
truyền thống chỉ khớp chính xác. Ứng dụng: similarity search, [[Semantic Search]], multi-modal,
recommendation, và là khâu retrieval của [[Retrieval Augmented Generation]].

> ⚠️ Trong dự án này: ở quy mô vừa **không cần** vector DB riêng — `index.md` + [[Cosine similarity|cosine]] local
> (fastembed) qua một [[Embedding Cache]] hash-nội-dung là đủ (search 100% recall@5 @146 trang).

## Nguồn
- [[Vector_database|Wikipedia: Vector database]]