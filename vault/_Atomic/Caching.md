---
created: 2026-05-28
tags: [type/concept, domain/backend-engineering]
status: evergreen
confidence: high
related: ["[[Backend_Engineering]]"]
last_reviewed: 2026-05-28
---
# Caching

## Định nghĩa
Lưu trữ tạm thời dữ liệu thường xuyên truy cập hoặc tốn nhiều tài nguyên tính toán để giảm độ trễ (latency) và tải cho hệ thống phía sau (database, API).

## Phân loại chính
1. **Redis Caching (Distributed / Shared)**
   - **Đặc điểm**: Nhanh, hỗ trợ lưu trữ phân tán, chia sẻ được giữa nhiều instances của server, hỗ trợ các cấu trúc dữ liệu phức tạp.
   - **Ứng dụng**: Thích hợp cho hệ thống phân tán cần đồng bộ trạng thái cache giữa các nodes.
2. **Local Caching (In-Memory / Private)**
   - **Đặc điểm**: Tốc độ cực nhanh (truy xuất RAM nội bộ của tiến trình), không tốn chi phí truyền tải qua mạng (network overhead), mang tính chất riêng tư (private) cho từng instance.
   - **Ứng dụng**: Phù hợp cho cấu hình hệ thống, dữ liệu tĩnh ít biến động hoặc dữ liệu đặc thù của riêng instance đó.

## Liên kết
- Cải thiện hiệu năng trong [[Backend_Engineering]]
