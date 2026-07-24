---
source_count: 2
sources:
- '[[Embedding Cache|Embedding Cache]]'
- 00_Inbox\Embedding Cache.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Embedding Cache

Embedding Cache là một cơ chế lưu trữ và tái sử dụng các embedding đã được tính toán trước cho các điểm dữ liệu khác nhau (ví dụ: đoạn văn bản, tài liệu, truy vấn). Mục tiêu chính của nó là tránh việc phải tính toán lại embedding mỗi khi chúng cần thiết, từ đó giúp tăng tốc độ truy xuất, giảm chi phí tính toán và cải thiện hiệu quả tổng thể của hệ thống.

**Cách hoạt động:**
Khi một embedding được yêu cầu bởi một [[Large Language Model]] (LLM) hoặc một hệ thống khác, hệ thống sẽ kiểm tra Embedding Cache trước.
*   Nếu embedding đã có sẵn trong cache (cache hit), nó sẽ được sử dụng trực tiếp, tiết kiệm thời gian và tài nguyên tính toán.
*   Nếu embedding chưa có trong cache (cache miss), nó sẽ được tính toán bởi một mô hình embedding, sau đó được lưu vào cache và cuối cùng được sử dụng.

**Tương tự và khác biệt:**
Embedding Cache có thể được xem là một dạng cache tương tự như [[KV Cache]] được sử dụng trong [[Kiến trúc Transformer]] để lưu trữ các cặp key-value của cơ chế attention. Tuy nhiên, Embedding Cache tập trung vào việc lưu trữ các biểu diễn vector ([[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) của dữ liệu đầu vào, trong khi [[KV Cache]] lưu trữ các trạng thái nội bộ của mô hình trong quá trình tạo sinh.

**Ứng dụng và lợi ích:**
Embedding Cache đóng vai trò quan trọng trong việc tối ưu hóa hiệu suất của nhiều hệ thống dựa trên LLM, bao gồm:
*   **[[Retrieval Augmented Generation]] (RAG):** Giúp tăng tốc độ truy xuất các tài liệu liên quan bằng cách lưu trữ và tái sử dụng embedding của các đoạn văn bản trong kho tri thức.
*   **[[Semantic Search]]:** Cải thiện tốc độ phản hồi của các truy vấn [[Semantic Search|tìm kiếm ngữ nghĩa]] bằng cách tránh tính toán lại embedding cho các truy vấn hoặc tài liệu thường xuyên được truy cập.
*   **[[LLM Serving]]:** Giảm tải cho các máy chủ [[LLM Serving|phục vụ LLM]] bằng cách giảm số lượng phép tính embedding cần thiết, đặc biệt khi xử lý lượng lớn truy vấn hoặc dữ liệu.
*   **Giảm chi phí:** Đặc biệt hữu ích khi sử dụng các mô hình embedding bên ngoài có tính phí theo lượt gọi API.

Embedding Cache thường được triển khai cùng với [[Vector Database]] hoặc các kho lưu trữ trong bộ nhớ để quản lý hiệu quả các embedding đã lưu trữ.

## Liên quan
- [[Nén ngữ cảnh end-to-end]]
- [[Thuật toán — Embeddings (EmbeddingGemma)]]
- [[Cache-Augmented Generation (CAG)]]
- [[Cosine similarity]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Nén KV Cache]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]

## Cập nhật [2026-07-24]

Nguồn bổ sung: Embedding Cache là cơ chế lưu trữ embedding đã tính toán để tái sử dụng, tránh gọi API embedding nhiều lần. Thường dùng: SQLite, Redis, hoặc in-memory dict. Key = hash của text, value = embedding vector. Giảm chi phí và latency đáng kể trong pipeline RAG.