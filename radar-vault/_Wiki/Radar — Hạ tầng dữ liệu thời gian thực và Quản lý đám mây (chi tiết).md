---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-16'
---

# Hạ tầng dữ liệu thời gian thực và Quản lý đám mây — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng dữ liệu thời gian thực và Quản lý đám mây]] · 3 nguồn · 🗓 2026-08-06

## Tổng hợp đầy đủ

- **[[Radar — Hạ tầng dữ liệu thời gian thực và Quản lý đám mây|RisingWave]]:** Nền tảng truyền phát sự kiện được thiết kế riêng cho các ứng dụng thời gian thực và AI Agent cần dữ liệu luôn mới với độ trễ truy vấn thấp. RisingWave hợp nhất các công đoạn thu nhận (từ CDC cơ sở dữ liệu, webhook, Kafka), xử lý lũy tiến và lưu trữ phục vụ truy vấn vào một hệ thống duy nhất, loại bỏ sự phức tạp của việc vận hành chuỗi Debezium + Kafka + Flink + DB.
- **Neon:** Nền tảng [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] không máy chủ nguồn mở. Kiến trúc của Neon phân tách lớp tính toán (compute nodes - các node PostgreSQL không trạng thái) và lớp lưu trữ (Neon storage engine bao gồm Pageserver và Safekeepers). Thiết kế này cho phép Neon tự động co giãn quy mô (autoscaling), phân nhánh cơ sở dữ liệu nhanh như phân nhánh code (database branching) và giảm quy mô về 0 khi không sử dụng.
- **Meshery:** Dự án thuộc Cloud Native Computing Foundation (CNCF), cung cấp nền tảng kỹ thuật tự phục vụ (self-service engineering platform) để quản lý hạ tầng đa đám mây và đa cụm Kubernetes. Meshery hỗ trợ GitOps trực quan, cho phép chạy thử nghiệm (dry-run) các cấu hình triển khai để tránh lỗi trước khi áp dụng thực tế.

---

## Nguồn (3)
- [[2026-08-06_radar_risingwavelabsrisingwave|risingwavelabs/risingwave]] · [link](https://github.com/risingwavelabs/risingwave)
- [[2026-08-05_radar_mesherymeshery|meshery/meshery]] · [link](https://github.com/meshery/meshery)
- [[2026-08-05_radar_neondatabaseneon|neondatabase/neon]] · [link](https://github.com/neondatabase/neon)

## Liên quan
- [[Radar — Hạ tầng Blockchain và Giao thức Cầu nối Web3]]