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

# Vector Database

Cơ sở dữ liệu vector (Vector Database, còn gọi là vector store hoặc vector search engine) là loại cơ sở dữ liệu chuyên biệt được thiết kế để lưu trữ, quản lý và truy xuất các vector cao chiều (high-dimensional vectors / [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) trong không gian vector. 

Khác với [[Traditional Database]] chủ yếu tìm kiếm các bản ghi bằng cách khớp chính xác (exact match), Vector Database sử dụng các thuật toán [[Approximate Nearest Neighbor]] (ANN) để tìm kiếm các bản ghi có ngữ nghĩa tương tự (similarity search) với một truy vấn đầu vào.

> ⚠️ Trong dự án này: ở quy mô vừa **không cần** vector DB riêng — `index.md` + [[Cosine similarity|cosine]] local (fastembed) qua một [[Embedding Cache]] hash-nội-dung là đủ (search 100% recall@5 @146 trang).

## Cách hoạt động
1. **Tạo [[Thuật toán — Embeddings (EmbeddingGemma)|Embeddings]]**: Dữ liệu phi cấu trúc (như văn bản, hình ảnh, âm thanh) được chuyển đổi thành các vector số học bằng cách sử dụng các mô hình nhúng (embedding models) như [[Sentence-BERT]] hoặc các [[Large Language Model]] (LLM).
2. **Lưu trữ & Đánh chỉ mục (Indexing)**: Các vector này được lưu trữ trong Vector Database cùng với siêu dữ liệu (metadata) liên quan. Các phương pháp lập chỉ mục phổ biến bao gồm HNSW, IVF, và PQ.
3. **Tìm kiếm tương tự (Similarity Search)**: Khi có một truy vấn (cũng được chuyển đổi thành vector), cơ sở dữ liệu sẽ tìm kiếm các vector gần nhất trong không gian đa chiều, thường sử dụng các thuật toán đo khoảng cách như [[Cosine similarity]].

## Ứng dụng chính
* **[[Semantic Search]]**: Cho phép tìm kiếm dựa trên ý nghĩa ngữ nghĩa thay vì từ khóa chính xác, cải thiện đáng kể chất lượng tìm kiếm.
* **[[Retrieval Augmented Generation]] (RAG)**: Là thành phần cốt lõi trong bước truy xuất của RAG. Vector Database lưu trữ các đoạn văn bản đã được nhúng, giúp LLM truy xuất thông tin liên quan để tạo ra câu trả lời.
* **[[Multi-modal Search]]** / [[Multimodal AI]]: Tìm kiếm chéo giữa các loại dữ liệu khác nhau (ví dụ: dùng văn bản tìm hình ảnh).
* **[[Recommendations Engines]]** (Hệ thống khuyến nghị): Đề xuất các mục tương tự dựa trên sở thích của người dùng hoặc đặc điểm của sản phẩm.
* **[[Object Detection]]**: Nhận diện đối tượng trong xử lý ảnh.
* **Phát hiện dị thường (Anomaly Detection)**: Tìm kiếm các điểm dữ liệu có vector khác biệt đáng kể so với phần còn lại.

## Vai trò trong [[GraphRAG]]
Mặc dù [[GraphRAG]] tập trung vào [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs), Vector Database vẫn có vai trò gián tiếp thông qua [[Semantic Search]]. Trong bước [[Hybrid Retrieval (GraphRAG)]], tìm kiếm vector ngữ nghĩa được kết hợp với duyệt đồ thị để truy xuất thông tin, tận dụng cả ưu điểm của vector và cấu trúc đồ thị.

## Các sản phẩm phổ biến
Các hệ quản trị cơ sở dữ liệu vector nổi bật bao gồm: Pinecone, Weaviate, Qdrant, Milvus, Chroma, và pgvector (extension của PostgreSQL).

## Nguồn
- Wikipedia: Vector database

## Liên quan
- [[Traditional Database]]
- [[Graph database]]
- [[Information retrieval]]
- [[Thuật toán — BM25]]
- [[FalkorDB]]
- [[Knowledge Graph]]
- [[Knowledge base]]
- [[Neo4j]]