---
aliases:
- Qdrant
- Lance
- dbt Core
- Apache DataFusion
- Apache OpenDAL
- Directus
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-09-06'
---

# Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-08-30

## Điểm chính

- Các công nghệ lưu trữ và truy vấn dữ liệu đang dịch chuyển mạnh mẽ sang ngôn ngữ Rust để tối ưu hóa hiệu năng cho các tác vụ AI và dữ liệu lớn.
- dbt Core v2.0 (Beta) được viết lại hoàn toàn bằng Rust, đóng vai trò là nền tảng cho Fusion engine giúp tăng tốc độ phân tích và biên dịch dự án.
- Lance giới thiệu định dạng file/table mã nguồn mở cho Multimodal AI, hỗ trợ truy cập ngẫu nhiên nhanh gấp 100 lần so với Parquet.
- Apache OpenDAL cung cấp một lớp truy cập dữ liệu thống nhất (One Layer, All Storage) cho nhiều ngôn ngữ lập trình đến mọi dịch vụ lưu trữ.
- Directus tích hợp sẵn máy chủ MCP gốc (native MCP server), cho phép các [[AI Agent]] kết nối trực tiếp và thao tác an toàn với cơ sở dữ liệu [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ (chi tiết)|Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ — chi tiết]]

## Nguồn (6)
- [[2026-08-29_radar_qdrantqdrant|qdrant/qdrant]] · [link](https://github.com/qdrant/qdrant)
- [[2026-08-29_radar_lance-formatlance|lance-format/lance]] · [link](https://github.com/lance-format/lance)
- [[2026-08-29_radar_dbt-labsdbt-core|dbt-labs/dbt-core]] · [link](https://github.com/dbt-labs/dbt-core)
- [[2026-08-29_radar_apachedatafusion|apache/datafusion]] · [link](https://github.com/apache/datafusion)
- [[2026-08-28_radar_apacheopendal|apache/opendal]] · [link](https://github.com/apache/opendal)
- [[2026-08-28_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)

## Liên quan
- [[Radar — AI và Tối ưu hóa Dữ liệu-Lưu trữ]]
- [[Radar — Cơ sở dữ liệu & Hạ tầng tìm kiếm cho AI]]
- [[Radar — Công cụ phát triển và Cơ sở dữ liệu hiệu năng cao]]
- [[Radar — Hạ tầng dữ liệu & AI Inference]]
- [[Radar — Công cụ Lập trình & Phát triển Phần mềm bằng Rust (chi tiết)]]