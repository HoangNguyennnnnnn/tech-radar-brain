---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-26'
---

# Cơ sở dữ liệu & Hạ tầng tìm kiếm cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu & Hạ tầng tìm kiếm cho AI]] · 5 nguồn · 🗓 2026-08-31

## Tổng hợp đầy đủ

- **Cơ sở dữ liệu Vector chuyên dụng**: [[Radar — Cơ sở dữ liệu & Hạ tầng tìm kiếm cho AI|Chroma]] và Qdrant tiếp tục là những cái tên nổi bật trong hạ tầng dữ liệu AI. Chroma Cloud cung cấp giải pháp serverless giúp đơn giản hóa việc token hóa, tạo embedding và lập chỉ mục. Qdrant (viết bằng Rust) tối ưu hóa cho việc lọc dữ liệu phức tạp và cung cấp các "agent skills" để AI agent tự đưa ra quyết định cấu hình như phân mảnh (sharding), cô lập tenant hay định lượng hóa (quantization).
- **Định dạng dữ liệu thế hệ mới**: Lance được thiết kế riêng cho AI đa phương thức (hình ảnh, video, âm thanh, văn bản). Định dạng này tương thích với Pandas, DuckDB, Polars và hỗ trợ tìm kiếm hybrid (vector + full-text SQL) trực tiếp trên lưu trữ đối tượng ([[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|object storage]]) với tốc độ truy cập ngẫu nhiên vượt trội so với [[Radar — Bộ kiểm thử recall-eval cho công cụ bộ nhớ của Agent lập trình|Parquet]] hay Iceberg.
- **Hạ tầng [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] và [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]]**: Neon tái định nghĩa [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] bằng cách tách biệt compute (stateless) và storage (Pageserver & Safekeepers), cho phép scale-to-zero và tạo nhánh database như git. Apache DataFusion đóng vai trò là một công cụ truy vấn SQL cực nhanh, đa luồng, hỗ trợ xử lý dạng cột (columnar) và được tích hợp vào nhiều dự án lớn như Spark (qua Comet) hay Ballista.

## Nguồn (5)
- [[2026-08-31_radar_chroma-corechroma|chroma-core/chroma]] · [link](https://github.com/chroma-core/chroma)
- [[2026-08-31_radar_neondatabaseneon|neondatabase/neon]] · [link](https://github.com/neondatabase/neon)
- [[2026-08-29_radar_qdrantqdrant|qdrant/qdrant]] · [link](https://github.com/qdrant/qdrant)
- [[2026-08-29_radar_lance-formatlance|lance-format/lance]] · [link](https://github.com/lance-format/lance)
- [[2026-08-29_radar_apachedatafusion|apache/datafusion]] · [link](https://github.com/apache/datafusion)

## Liên quan
- [[Radar — Cơ sở dữ liệu & Hạ tầng tối ưu cho AI]]