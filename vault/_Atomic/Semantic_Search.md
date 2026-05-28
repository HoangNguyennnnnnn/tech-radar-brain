---
created: 2026-05-28
tags: [type/concept, domain/ai-retrieval]
status: evergreen
confidence: high
related: ["[[Vector_Embedding]]", "[[RAG]]", "[[GraphRAG]]"]
last_reviewed: 2026-05-28
---
# Semantic Search (Tìm kiếm ngữ nghĩa)

## Định nghĩa
Phương pháp tìm kiếm dựa trên việc thấu hiểu ý nghĩa ngữ cảnh, ý định của người dùng và mối quan hệ giữa các khái niệm, thay vì chỉ so khớp từ khóa (keyword matching) thông thường.

## Các cách tiếp cận chính (4 phương pháp phổ biến)

### 1. Dense Retrieval (Tìm kiếm Vector dày đặc)
- **Cơ chế**: Sử dụng các mô hình Embedding để biểu diễn câu/đoạn văn dưới dạng các vector số thực nhiều chiều (dense vectors). So khớp độ tương đồng ngữ nghĩa bằng các độ đo khoảng cách như Cosine Similarity, L2 Distance, hay Dot Product.
- **Ưu điểm**: Hiểu rất tốt ngữ cảnh và từ đồng nghĩa, nắm bắt được các ý tưởng phức tạp.
- **Liên kết**: Dựa trên [[Vector_Embedding]] làm nền tảng.

### 2. Sparse Retrieval (Tìm kiếm Vector thưa thớt học máy)
- **Cơ chế**: Sử dụng các mô hình như **SPLADE** hay học máy để tạo ra các vector có số chiều bằng từ điển nhưng hầu hết giá trị bằng 0. Mỗi chiều biểu thị trọng số tầm quan trọng của một từ (bao gồm cả các từ đồng nghĩa được mô hình tự mở rộng).
- **Ưu điểm**: Vừa giữ được độ chính xác tuyệt đối của từ khóa vừa có khả năng mở rộng ngữ nghĩa, khắc phục điểm yếu của BM25.

### 3. Hybrid Search (Tìm kiếm kết hợp)
- **Cơ chế**: Kết hợp **Dense Retrieval** (hiểu ngữ nghĩa) và **Keyword Search truyền thống / Sparse** (BM25 - khớp từ khóa chính xác như mã số, tên riêng) sau đó gom kết quả bằng các thuật toán như **RRF (Reciprocal Rank Fusion)** hoặc mô hình **Cross-Encoder Reranker**.
- **Ưu điểm**: Hiện là giải pháp tối ưu và thực tiễn nhất cho các hệ thống Production RAG nhờ tận dụng ưu điểm của cả hai thế giới.

### 4. Graph-based Semantic Search (Tìm kiếm dựa trên Đồ thị)
- **Cơ chế**: Sử dụng **Knowledge Graph** để biểu diễn thực thể và mối liên kết. Truy vấn ngữ nghĩa bằng cách duyệt đồ thị, phân tích cấu trúc liên kết và ngữ cảnh liên đới giữa các khái niệm.
- **Ưu điểm**: Rất mạnh cho việc suy luận đa-hop (multi-hop reasoning) và phát hiện các quan hệ gián tiếp.
- **Liên kết**: Là cốt lõi của [[GraphRAG]].

## Liên kết
- Trọng tâm trong bước retrieval của [[RAG]]
- Định hướng nâng cấp tiếp theo trong tối ưu hóa truy hồi tri thức.
