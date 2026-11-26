---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-26'
---

# Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI]] · 3 nguồn · 🗓 2026-09-24

## Tổng hợp đầy đủ

- **[[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|HydraDB]]**: Thiết kế tách biệt hoàn toàn giữa tính toán và lưu trữ (disaggregated). Dữ liệu đồ thị, WAL và chỉ mục được lưu trữ bền vững trên S3. Các nút tính toán (data nodes và indexers) chạy độc lập, chỉ lưu trữ trạng thái tạm thời trên bộ nhớ hoặc SSD cục bộ, giúp dễ dàng mở rộng quy mô mà không cần di chuyển dữ liệu đồ thị gốc.
- **HelixDB**: Cơ sở dữ liệu OLTP graph-vector viết bằng Rust trên nền tảng Object Storage. HelixDB loại bỏ sự cần thiết của việc sử dụng nhiều loại cơ sở dữ liệu riêng biệt (quan hệ, vector, đồ thị) bằng cách cung cấp một nền tảng hợp nhất cho phép các [[AI Agent]] truy cập dữ liệu doanh nghiệp làm bộ nhớ và tri thức dùng chung.
- **Mem0 (Thuật toán bộ nhớ mới - 04/2026)**: Cải tiến lớn giúp tăng điểm đánh giá hiệu năng (từ 71.4 lên 92.5 trên LoCoMo) đồng thời giảm lượng token tiêu thụ và giữ độ trễ ở mức ~1 giây. Thuật toán mới sử dụng cơ chế trích xuất một lần (ADD-only), coi các sự kiện do agent xác nhận là dữ liệu ưu tiên, liên kết thực thể (entity linking) và tích hợp suy luận thời gian (temporal reasoning) để xếp hạng thông tin chính xác theo mốc thời gian.

---

## Nguồn (3)
- [[2026-09-24_radar_hydra-dbhydradb|hydra-db/hydradb]] · [link](https://github.com/hydra-db/hydradb)
- [[2026-09-22_radar_HelixDBhelix-db|HelixDB/helix-db]] · [link](https://github.com/HelixDB/helix-db)
- [[2026-09-21_radar_mem0aimem0|mem0ai/mem0]] · [link](https://github.com/mem0ai/mem0)

## Liên quan
- [[Radar — Cơ sở dữ liệu & Hạ tầng tối ưu cho AI]]