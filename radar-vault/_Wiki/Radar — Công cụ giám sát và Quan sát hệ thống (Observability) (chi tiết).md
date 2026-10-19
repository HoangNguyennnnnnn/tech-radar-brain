---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-19
---

# Công cụ giám sát và Quan sát hệ thống (Observability) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ giám sát và Quan sát hệ thống (Observability)]] · 3 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Đường ống dữ liệu hiệu năng cao**: `Vector` hoạt động như một agent hoặc aggregator, cho phép thu thập, chuyển đổi và định tuyến log cũng như chỉ số (metrics) đến bất kỳ nhà cung cấp dịch vụ nào. Được xây dựng bằng Rust, Vector hướng tới sự tin cậy và tốc độ (nhanh hơn tới 10 lần so với các giải pháp thay thế), giúp doanh nghiệp giảm chi phí giám sát và tránh bị khóa chặt vào một nhà cung cấp (vendor lock-in).
- **Trực quan hóa và Giám sát**: `Grafana` hỗ trợ kết nối đa nguồn dữ liệu (Prometheus, Loki, Elasticsearch, Postgres...) trên cùng một biểu đồ. Nền tảng cung cấp các bảng điều khiển động (dynamic dashboards), khả năng khám phá log/metrics liền mạch và hệ thống cảnh báo trực quan gửi đến Slack, PagerDuty. `Kibana` đóng vai trò là giao diện hiển thị của Elasticsearch, hỗ trợ người dùng phân tích sâu dữ liệu, quản lý cấu hình Elastic Stack và cung cấp cả phiên bản tự vận hành lẫn dịch vụ đám mây (hosted cloud).

## Nguồn (3)
- [[2026-08-19_radar_vectordotdevvector|vectordotdev/vector]] · [link](https://github.com/vectordotdev/vector)
- [[2026-08-16_radar_elastickibana|elastic/kibana]] · [link](https://github.com/elastic/kibana)
- [[2026-08-16_radar_grafanagrafana|grafana/grafana]] · [link](https://github.com/grafana/grafana)