---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-03
---

# Trích xuất dữ liệu & Lớp ngữ nghĩa cho AI/BI (Data Extraction & Semantic Layer) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trích xuất dữ liệu & Lớp ngữ nghĩa cho AI-BI (Data Extraction & Semantic Layer)]] · 2 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

- **Trích xuất dữ liệu phi cấu trúc**:
  - *[[Radar — Trích xuất dữ liệu & Lớp ngữ nghĩa cho AI-BI (Data Extraction & Semantic Layer)|Unstract]]*: Nền tảng cho phép định nghĩa lược đồ trích xuất tài liệu bằng ngôn ngữ tự nhiên thông qua Prompt Studio, sau đó triển khai dưới dạng API REST hoặc luồng công việc ETL. Hệ thống hỗ trợ kết nối với các [[AI Agent]] qua giao thức MCP và tích hợp sẵn nút n8n cho các quy trình tự động hóa.
- **Lớp ngữ nghĩa thống nhất**:
  - *Cube Core*: Lớp ngữ nghĩa không đầu (headless semantic layer) cho phép định nghĩa các chỉ số (metrics), chiều dữ liệu (dimensions), liên kết (joins) và quy tắc truy cập một lần duy nhất trong mã nguồn. Sau đó, Cube Core cung cấp dữ liệu này qua các API SQL, REST và GraphQL cho các công cụ BI hạ nguồn hoặc các AI Agent mà không cần triển khai lại mô hình dữ liệu ở từng nơi. Hỗ trợ kết nối với nhiều kho dữ liệu lớn như Snowflake, Databricks, BigQuery và [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]].

---

## Nguồn (2)
- [[2026-08-03_radar_Zipstackunstract|Zipstack/unstract]] · [link](https://github.com/Zipstack/unstract)
- [[2026-08-02_radar_cube-jscube|cube-js/cube]] · [link](https://github.com/cube-js/cube)