---
type: concept
aliases:
- Nexus RAG Framework
- Nexus Dynamic Architecture
source_count: 1
sources:
- '2026-07-26'
status: draft
summary: Kiến trúc truy hồi tích hợp DynamicRouter cho phép hệ thống tự động chuyển
  đổi linh hoạt giữa GraphRAG và VectorSearch để tối ưu hóa truy vấn.
tags:
- type/concept
updated: '2026-10-03'
---

# NexusFramework

NexusFramework là kiến trúc truy hồi thế hệ mới tích hợp [[DynamicRouter]] cho phép chuyển đổi linh hoạt giữa [[GraphRAG]] và VectorSearch.

## Kiến trúc và Cơ chế Định tuyến Động

NexusFramework là một kiến trúc hệ thống mới được thiết kế để nâng cao hiệu quả truy hồi ngữ cảnh cho các [[Large Language Model|mô hình ngôn ngữ lớn]]. Điểm cải tiến trung tâm của NexusFramework nằm ở sự xuất hiện của thành phần [[DynamicRouter]].

Thành phần [[DynamicRouter]] đóng vai trò là bộ điều hướng thông minh, cho phép hệ thống tự động và linh hoạt chuyển đổi giữa hai phương pháp truy tìm tri thức chủ đạo:
- [[GraphRAG]]: Phương pháp truy hồi dựa trên [[Knowledge Graph|đồ thị tri thức]], phù hợp cho các truy vấn phức tạp cần liên kết ngữ nghĩa đa tầng.
- VectorSearch: Phương pháp tìm kiếm không gian vector (vector search), tối ưu cho việc truy xuất nhanh các đoạn văn bản có độ tương đồng ngữ nghĩa cao.

Sự linh hoạt này giúp NexusFramework tận dụng tối đa ưu điểm của cả hai phương pháp, đảm bảo vừa giữ được tốc độ xử lý vừa đạt độ chính xác tri thức tối ưu.

## Liên quan
- [[Vector Database]]
- [[Microsoft GraphRAG]]
- [[Hybrid Retrieval (GraphRAG)]]