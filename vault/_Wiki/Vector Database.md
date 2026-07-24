---
aliases:
- Vector DB
- Vector Database
- Cơ sở dữ liệu vector
source_count: 2
sources:
- '[[Vector_database|Wikipedia: Vector database]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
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

Cơ sở dữ liệu lưu **embedding** (vector) của dữ liệu trong không gian vector, dùng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]]
**approximate nearest neighbor (ANN)** để tìm bản ghi *gần nghĩa* với truy vấn — khác CSDL
truyền thống chỉ khớp chính xác. Ứng dụng: similarity search, [[Semantic Search]], multi-modal,
recommendation, và là khâu retrieval của [[Retrieval Augmented Generation]].

> ⚠️ Trong dự án này: ở quy mô vừa **không cần** vector DB riêng — `index.md` + [[Cosine similarity|cosine]] local
> (fastembed) qua một [[Embedding Cache]] hash-nội-dung là đủ (search 100% recall@5 @146 trang).

## Nguồn
- [[Vector_database|Wikipedia: Vector database]]

## Cập nhật [2026-07-24]

[[Vector Database]] là một loại cơ sở dữ liệu được thiết kế đặc biệt để lưu trữ, quản lý và tìm kiếm các [[vector]] (biểu diễn số học của dữ liệu). Các vector này thường là kết quả của quá trình nhúng (embedding) dữ liệu phi cấu trúc (như văn bản, hình ảnh, âm thanh) thành một không gian đa chiều, nơi các mục có ý nghĩa tương tự sẽ có các vector gần nhau.

**Cách hoạt động:**
1.  **Tạo Embeddings**: Dữ liệu được chuyển đổi thành các vector số học bằng cách sử dụng các mô hình nhúng (embedding models) như [[Sentence-BERT]] hoặc các [[Large Language Model]] (LLM).
2.  **Lưu trữ**: Các vector này được lưu trữ trong [[Vector Database]] cùng với siêu dữ liệu liên quan.
3.  **Tìm kiếm tương tự (Similarity Search)**: Khi có một truy vấn (cũng được chuyển đổi thành vector), cơ sở dữ liệu sẽ tìm kiếm các vector gần nhất trong không gian đa chiều, thường sử dụng các thuật toán như [[Cosine similarity]].

**Ứng dụng chính:**
*   **[[Semantic Search]]**: Cho phép tìm kiếm dựa trên ý nghĩa ngữ nghĩa thay vì từ khóa chính xác, cải thiện đáng kể chất lượng tìm kiếm.
*   **[[Retrieval Augmented Generation]] (RAG)**: Là thành phần cốt lõi trong bước truy xuất của RAG. [[Vector Database]] lưu trữ các đoạn văn bản đã được nhúng, giúp LLM truy xuất thông tin liên quan để tạo ra câu trả lời.
*   **Hệ thống khuyến nghị**: Đề xuất các mục tương tự dựa trên sở thích của người dùng hoặc đặc điểm của sản phẩm.
*   **Phát hiện dị thường**: Tìm kiếm các điểm dữ liệu có vector khác biệt đáng kể so với phần còn lại.

**Vai trò trong GraphRAG:**
Mặc dù [[GraphRAG]] tập trung vào [[Đồ thị tri thức (Knowledge Graphs)]], [[Vector Database]] vẫn có vai trò gián tiếp thông qua [[Semantic Search]]. Trong bước [[Hybrid Retrieval (GraphRAG)]], tìm kiếm vector ngữ nghĩa được kết hợp với duyệt đồ thị để truy xuất thông tin, tận dụng cả ưu điểm của vector và cấu trúc đồ thị.

[[Vector Database]] là một công nghệ nền tảng cho nhiều ứng dụng [[AI]] hiện đại, đặc biệt là những ứng dụng liên quan đến xử lý ngôn ngữ tự nhiên và tìm kiếm thông tin thông minh.

## Liên quan
- [[Multimodal AI]]
- [[Knowledge Graph]]
- [[Knowledge base]]
- [[Neo4j]]