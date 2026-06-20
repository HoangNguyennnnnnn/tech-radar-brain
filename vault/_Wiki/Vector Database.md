---
type: concept
tags: [domain/ai, type/concept]
sources: ["[[Vector_database|Wikipedia: Vector database]]"]
updated: 2026-06-20
status: review
source_count: 1
---
# Vector Database

Cơ sở dữ liệu lưu **embedding** (vector) của dữ liệu trong không gian vector, dùng thuật toán
**approximate nearest neighbor (ANN)** để tìm bản ghi *gần nghĩa* với truy vấn — khác CSDL
truyền thống chỉ khớp chính xác. Ứng dụng: similarity search, [[Semantic Search]], multi-modal,
recommendation, và là khâu retrieval của [[Retrieval Augmented Generation]].

> ⚠️ Trong dự án này: ở quy mô vừa **không cần** vector DB riêng — `index.md` + cosine local
> (fastembed) qua một [[Embedding Cache]] hash-nội-dung là đủ (search 100% recall@5 @146 trang).

## Nguồn
- [[Vector_database|Wikipedia: Vector database]]
