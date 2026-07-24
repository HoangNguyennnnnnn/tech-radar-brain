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

Tìm kiếm ngữ nghĩa (**Semantic Search**) là một phương pháp tiếp cận trong [[Information Retrieval]] nhằm cải thiện độ chính xác tìm kiếm bằng cách hiểu ý định của người tìm kiếm (searcher's intent) và ý nghĩa ngữ cảnh của các thuật ngữ (contextual meaning of terms) xuất hiện trong không gian dữ liệu có thể tìm kiếm (searchable dataspace), dù trên Web hay trong một hệ thống đóng. 

Phương pháp này khác biệt với tìm kiếm từ khóa truyền thống (lexical search) - nơi công cụ tìm kiếm chỉ tìm kiếm các kết quả khớp chính xác từng từ (literal matches) của truy vấn hoặc các biến thể của chúng mà không hiểu ý nghĩa tổng thể của truy vấn.

Các hệ thống tìm kiếm ngữ nghĩa hiện đại sử dụng vector embeddings để chuyển đổi từ, cụm từ hoặc tài liệu thành các vector số (numerical vectors). Điều này cho phép công cụ tìm kiếm tìm kết quả dựa trên ý nghĩa, không chỉ là khớp từ khóa chính xác.

Trong các hệ thống thực tế, tìm kiếm thường được triển khai dưới dạng lai (hybrid): kết hợp tìm kiếm từ khóa (lexical search) và tìm kiếm ngữ nghĩa (semantic search) sử dụng [[Cosine similarity]] để tối ưu hóa kết quả, bắt được cả khớp từ khóa lẫn gần nghĩa.

## Cách hoạt động
1. **Chuyển đổi thành vector**: Cả truy vấn và các tài liệu trong kho dữ liệu đều được chuyển đổi thành các vector (biểu diễn số học) trong một không gian đa chiều bằng cách sử dụng các kỹ thuật nhúng (embeddings) hoặc các mô hình ngôn ngữ lớn (LLM).
2. **So sánh độ tương đồng**: Hệ thống tính toán độ tương đồng giữa vector truy vấn và các vector tài liệu (thường sử dụng [[Cosine similarity]]). Các tài liệu có độ tương đồng cao nhất sẽ được coi là có liên quan về mặt ngữ nghĩa.
3. **Kỹ thuật bổ trợ**: Sử dụng đồ thị tri thức ([[GraphRAG]]), hiểu ngôn ngữ tự nhiên (NLU) để tối ưu hóa kết quả.

## Ưu điểm
* Hiểu ý định người dùng tốt hơn thay vì chỉ khớp từ khóa.
* Xử lý các truy vấn ngôn ngữ tự nhiên phức tạp.
* Tìm kiếm hiệu quả ngay cả khi có sự khác biệt về từ ngữ (từ đồng nghĩa, cách diễn đạt khác).

## Ứng dụng
* **Tạo sinh tăng cường truy xuất (RAG)**: Là thành phần cốt lõi trong bước truy xuất của RAG (xem thêm [[Bản đồ — RAG và Truy hồi]]), giúp tìm kiếm các đoạn văn bản liên quan để bổ sung ngữ cảnh cho LLM.
* **[[GraphRAG]]**: Kết hợp tìm kiếm ngữ nghĩa với duyệt đồ thị để tăng cường khả năng truy xuất thông tin vĩ mô và phức tạp.
* **Hệ thống khuyến nghị**: Đề xuất các mục dựa trên sự tương đồng ngữ nghĩa.
* **Tìm kiếm đa phương thức (Multi-modal Search)**: Tìm kiếm chéo giữa các loại dữ liệu khác nhau.
* **Phát hiện đối tượng (Object Detection)** và các hệ thống tìm kiếm sản phẩm thương mại điện tử.

## Công nghệ liên quan
* [[Vector Database]]
* [[Information Retrieval]]
* [[GraphRAG]]
* [[Cosine similarity]]