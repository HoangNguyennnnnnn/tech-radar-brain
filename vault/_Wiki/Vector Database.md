---
aliases:
- Vector DB
- Vector Database
- Cơ sở dữ liệu vector
source_count: 4
sources:
- '[[Vector_database|Wikipedia: Vector database]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[Vector_database|Vector database]]'
- 00_Inbox\Vector_database.md
status: review
summary: CSDL lưu embedding (vector) + tìm bằng approximate nearest neighbor (ANN)
  để lấy bản ghi gần nghĩa.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-24'
---

Cơ sở dữ liệu vector (Vector Database, vector store hoặc vector search engine) là loại cơ sở dữ liệu chuyên biệt được thiết kế để lưu trữ, quản lý và truy xuất các embeddings của dữ liệu trong không gian vector. 

Khác với các cơ sở dữ liệu truyền thống chủ yếu tìm kiếm các bản ghi bằng cách khớp chính xác (exact match), Vector Database thường thực hiện các thuật toán [[Approximate Nearest Neighbor]] (ANN) để cho phép người dùng tìm kiếm các bản ghi có ngữ nghĩa tương tự với một đầu vào cho trước.

> ⚠️ Trong dự án này: ở quy mô vừa **không cần** vector DB riêng — `index.md` + [[Cosine similarity|cosine]] local (fastembed) qua một [[Embedding Cache]] hash-nội-dung là đủ (search 100% recall@5 @146 trang).

## Cách hoạt động
1. **Tạo Embeddings**: Dữ liệu phi cấu trúc (như văn bản, hình ảnh, âm thanh) được chuyển đổi thành các vector số học.
2. **Lưu trữ & Đánh chỉ mục (Indexing)**: Các vector này được lưu trữ cùng với siêu dữ liệu (metadata) liên quan. Các phương pháp lập chỉ mục phổ biến bao gồm HNSW, IVF, và PQ.
3. **Tìm kiếm tương tự (Similarity Search)**: Khi có truy vấn được chuyển đổi thành vector, cơ sở dữ liệu sẽ tìm kiếm các vector gần nhất trong không gian đa chiều, thường sử dụng các thuật toán đo khoảng cách như [[Cosine similarity]].

## Ứng dụng chính
* **[[Semantic Search]]**: Cho phép tìm kiếm dựa trên ý nghĩa ngữ nghĩa thay vì từ khóa chính xác.
* **[[Retrieval Augmented Generation]] (RAG)**: Lưu trữ các đoạn văn bản đã được nhúng, giúp LLM truy xuất thông tin liên quan.
* **Multi-modal Search**: Tìm kiếm đa phương thức.
* **Recommendations Engines**: Hệ thống khuyến nghị.
* **Object Detection**: Nhận diện đối tượng.
* **Phát hiện dị thường (Anomaly Detection)** và tìm kiếm các điểm dữ liệu tương tự.

## Vai trò liên quan đến GraphRAG
- GraphRAG kết hợp [[Knowledge Graph|Đồ thị tri thức]] và RAG truyền thống. 
- GraphRAG sử dụng LLM để trích xuất thông tin từ tài liệu dưới dạng các Thực thể (Nodes).
- GraphRAG sử dụng LLM để trích xuất thông tin từ tài liệu dưới dạng các Mối quan hệ (Edges).
- Trong bước truy vấn kết hợp (Hybrid Retrieval), tìm kiếm vector ngữ nghĩa được kết hợp với duyệt đồ thị để nâng cao khả năng truy xuất dữ liệu. Xem chi tiết tại [[GraphRAG]].

## Các sản phẩm phổ biến
Pinecone, Weaviate, Qdrant, Milvus, Chroma, và pgvector (extension của PostgreSQL).

## Nguồn
- Wikipedia: Vector database

## Liên quan
- [[GraphRAG]]
- [[Traditional Database]]
- [[Graph database]]
- [[Information retrieval]]
- [[Thuật toán — BM25]]
- [[FalkorDB]]
- [[Knowledge Graph]]
- [[Knowledge base]]
- [[Neo4j]]