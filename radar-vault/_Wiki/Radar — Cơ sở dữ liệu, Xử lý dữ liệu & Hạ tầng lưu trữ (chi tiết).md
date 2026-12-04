---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-30
---

# Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ]] · 6 nguồn · 🗓 2026-08-30

## Tổng hợp đầy đủ

- **[[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ|dbt Core]] v2.0**: Bước chuyển dịch lớn từ Python sang Rust giúp cải thiện đáng kể thời gian parse và compile trên các dự án dbt lớn. Phiên bản mới áp dụng đặc tả ngôn ngữ chặt chẽ hơn và xuất ra các artifact định dạng Parquet dễ dàng truy vấn.
- **Lance**: Định dạng tối ưu cho hồ dữ liệu (lakehouse) phục vụ AI đa phương tiện (multimodal). Hỗ trợ lưu trữ đồng thời hình ảnh, video, âm thanh, văn bản và vector embeddings trong một định dạng thống nhất. Tương thích tốt với Pandas, [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]], Polars và PyTorch.
- **[[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ|Apache OpenDAL]]**: Lớp trừu tượng hóa dữ liệu viết bằng Rust (zero-cost core), giúp ứng dụng truy cập đồng nhất vào object storage, file storage, cloud SaaS và database mà chỉ cần bật các tính năng thực sự sử dụng.
- **Directus**: Nền tảng backend bọc ngoài các cơ sở dữ liệu SQL ([[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]], MySQL, SQLite...), tự động tạo REST/GraphQL API và cung cấp giao diện quản lý trực quan. Tích hợp sẵn AI Assistant và máy chủ MCP để Agent (Claude, Cursor) tương tác trực tiếp với dữ liệu dưới quyền hạn được phân tách chi tiết (RBAC).
- **Qdrant**: Cơ sở dữ liệu và công cụ tìm kiếm tương tự vector (vector similarity search) viết bằng Rust, tối ưu cho các ứng dụng AI thế hệ mới.
- **Apache DataFusion**: Công cụ truy vấn SQL có khả năng mở rộng cao viết bằng Rust, sử dụng định dạng bộ nhớ Apache Arrow, hỗ trợ lập kế hoạch truy vấn và thực thi đa luồng.

---

## Nguồn (6)
- [[2026-08-29_radar_qdrantqdrant|qdrant/qdrant]] · [link](https://github.com/qdrant/qdrant)
- [[2026-08-29_radar_lance-formatlance|lance-format/lance]] · [link](https://github.com/lance-format/lance)
- [[2026-08-29_radar_dbt-labsdbt-core|dbt-labs/dbt-core]] · [link](https://github.com/dbt-labs/dbt-core)
- [[2026-08-29_radar_apachedatafusion|apache/datafusion]] · [link](https://github.com/apache/datafusion)
- [[2026-08-28_radar_apacheopendal|apache/opendal]] · [link](https://github.com/apache/opendal)
- [[2026-08-28_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)