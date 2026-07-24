---
aliases:
- memcached
source_count: 1
sources:
- 00_Inbox\2026-06-23_In_praise_of_memcached.md
status: draft
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Memcached

**Memcached** là hệ thống cache phân tán mã nguồn mở, hiệu suất cao, lưu trữ đối tượng trong bộ nhớ (in-memory) — dùng để giảm tải database cho web applications.

## So sánh Memcached vs Redis
| Tiêu chí | Memcached | Redis |
|---------|----------|-------|
| Persistence | Không persist (chỉ RAM) | Có persist (RDB/AOF) |
| Clustering | Client-side hashing | Server-side cluster |
| Downtime | Client tự bỏ qua node chết | Cần cấu hình failover |
| Complexity | Đơn giản, stateless | Phức tạp, nhiều data structure |
| Use case | Pure cache | Cache + database |

## Ưu điểm của Memcached
1. **Downtime dễ xử lý**: Client library bỏ qua connection exception, `get` trả về default value khi server down
2. **Clustering đơn giản**: Không có clustering built-in — client chọn instance dựa vào key hash, tự loại node chết
3. **Không persist**: Giải quyết vấn đề người dùng vô tình dùng cache như database (vấn đề phổ biến với Redis)
4. **Lightweight**: Có thể chạy hàng chục instance với ~64 MB cache size và gần như không overhead

## Lưu ý
Nhiều vấn đề "database chậm" thực chất là "query chậm" hoặc "thiếu index" — nên tối ưu query trước khi thêm cache.

## Xem thêm
- [[Embedding Cache]]

## Liên quan
- [[KV Cache Optimization]]
- [[Nén KV Cache]]
- [[KV Cache Sharing and Disaggregation]]