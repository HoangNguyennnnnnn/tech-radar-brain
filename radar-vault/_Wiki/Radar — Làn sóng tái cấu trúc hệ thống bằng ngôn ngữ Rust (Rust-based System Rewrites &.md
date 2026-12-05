---
aliases:
- pgrust
- SurrealDB
- LanceDB
- RustPython
- uutils coreutils
- Cloud Hypervisor
- OpenCADStudio
- rhwp
- Blitz
- GR00T WBC
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: 2026-09-19
---

# Làn sóng tái cấu trúc hệ thống bằng ngôn ngữ Rust (Rust-based System Rewrites &

> 📈 Xu hướng · 11 nguồn · 🗓 🔄 Cập nhật 2026-09-19

## Điểm chính

- pgrust tái triển khai PostgreSQL bằng Rust, đạt tốc độ xử lý phân tích nhanh hơn cả [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] nguyên bản và ClickHouse nhờ cơ chế JIT và SIMD.
- SurrealDB tận dụng Rust để hợp nhất nhiều mô hình dữ liệu (tài liệu, đồ thị, quan hệ, [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]]) vào một công cụ duy nhất chạy được từ trình duyệt đến đám mây.
- [[Radar — Làn sóng Viết lại Công cụ Hệ thống và Hạ tầng bằng Ngôn ngữ Rust|uutils coreutils]] và [[Radar — Ứng dụng người dùng & Tiện ích nguồn mở|RustPython]] tiếp tục mục tiêu thay thế các công cụ GNU cơ bản và trình thông dịch CPython bằng các phiên bản viết hoàn toàn bằng Rust.
- OpenCADStudio và rhwp đưa các ứng dụng CAD 2D/3D và trình soạn thảo tài liệu văn phòng HWP lên môi trường web thông qua WebAssembly ([[Radar — Ứng dụng mã nguồn mở thú vị trên Show HN — desktop, bản đồ, giả lập|WASM]]).
- pgrust tái triển khai cơ sở dữ liệu [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] bằng Rust, hướng tới hiệu năng phân tích nhanh hơn cả [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] gốc và ClickHouse.
- SurrealDB là cơ sở dữ liệu đa mô hình (multi-model) viết bằng Rust, tối ưu làm lớp dữ liệu cho AI Agent và đồ thị tri thức.
- OpenCADStudio mang đến ứng dụng CAD 2D/3D hiệu năng cao viết bằng Rust, hỗ trợ đọc/ghi DWG/DXF trực tiếp và có bản chạy trên web.
- RustPython phát triển trình thông dịch Python 3 viết hoàn toàn bằng Rust, hỗ trợ chạy trên WebAssembly.
- Blitz là công cụ kết xuất [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|đồ họa]] HTML/CSS dạng mô-đun cực kỳ gọn nhẹ, sử dụng Stylo và WGPU.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Làn sóng tái cấu trúc hệ thống bằng ngôn ngữ Rust (Rust-based System Rewrites & (chi tiết)|Làn sóng tái cấu trúc hệ thống bằng ngôn ngữ Rust (Rust-based System Rewrites & — chi tiết]]

## Nguồn (11)
- [[2026-08-09_radar_surrealdbsurrealdb|surrealdb/surrealdb]] · [link](https://github.com/surrealdb/surrealdb)
- [[2026-08-09_radar_malisperpgrust|malisper/pgrust]] · [link](https://github.com/malisper/pgrust)
- [[2026-08-09_radar_RustPythonRustPython|RustPython/RustPython]] · [link](https://github.com/RustPython/RustPython)
- [[2026-08-08_radar_uutilscoreutils|uutils/coreutils]] · [link](https://github.com/uutils/coreutils)
- [[2026-08-09_radar_HakanSeven12OpenCADStudio|HakanSeven12/OpenCADStudio]] · [link](https://github.com/HakanSeven12/OpenCADStudio)
- [[2026-08-09_radar_DioxusLabsblitz|DioxusLabs/blitz]] · [link](https://github.com/DioxusLabs/blitz)
- [[2026-08-08_radar_edwardkimrhwp|edwardkim/rhwp]] · [link](https://github.com/edwardkim/rhwp)
- [[2026-08-08_radar_cloud-hypervisorcloud-hypervis|cloud-hypervisor/cloud-hypervisor]] · [link](https://github.com/cloud-hypervisor/cloud-hypervisor)
- [[2026-08-09_radar_lancedblancedb|lancedb/lancedb]] · [link](https://github.com/lancedb/lancedb)
- [[2026-08-08_radar_pimalayahimalaya|pimalaya/himalaya]] · [link](https://github.com/pimalaya/himalaya)
- [[2026-08-11_radar_NVlabsGR00T-WholeBodyControl|NVlabs/GR00T-WholeBodyControl]] · [link](https://github.com/NVlabs/GR00T-WholeBodyControl)

## Liên quan
- [[Radar — Cơ sở dữ liệu và Công cụ lập trình thế hệ mới]]
- [[Radar — Hệ sinh thái lập trình và Thư viện hiệu năng cao bằng Rust]]
- [[Radar — Hệ sinh thái lập trình và Thư viện hiệu năng cao bằng Rust (chi tiết)]]
- [[Radar — Lập trình Hệ thống & Web bằng Ngôn ngữ Rust (chi tiết)]]
- [[Radar — Công cụ phát triển và Cơ sở dữ liệu hiệu năng cao]]
- [[Radar — Công nghệ Lập trình Hệ thống và Công cụ Mã nguồn mở bằng Rust (chi tiết)]]
- [[Radar — Công nghệ Lập trình Hệ thống và Công cụ Mã nguồn mở bằng Rust]]