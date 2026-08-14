---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-13'
---

# Công nghệ & Công cụ hệ thống viết bằng Rust — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ & Công cụ hệ thống viết bằng Rust]] · 6 nguồn · 🗓 2026-08-11

## Tổng hợp đầy đủ

- **pgrust**: Dự án viết lại Postgres bằng Rust nhằm tận dụng các kiến trúc hiện đại của năm 2026. pgrust sở hữu bộ thực thi vector hóa biên dịch JIT, mô hình đồng thì dựa trên luồng (thread-based), bộ điều phối truy vấn an toàn và cơ chế tự hủy khi thiếu bộ nhớ (OOM killer) để tránh sập toàn bộ DB. Dự án đã vượt qua toàn bộ 46.066 bài kiểm tra hồi quy của Postgres.
- **SurrealDB**: Kết hợp tài liệu (document), đồ thị (graph), quan hệ (relational) và tìm kiếm vector trong một công cụ duy nhất. Có thể chạy nhúng, trên trình duyệt qua WASM hoặc phân cụm trên đám mây.
- **OpenCADStudio (OCS)**: Hỗ trợ các định dạng DWG/DXF (R13 đến R2018), xuất STL/STEP, và các lệnh vẽ 2D/3D nâng cao với khả năng tăng tốc phần cứng bằng GPU.
- **RustPython**: Trình thông dịch tương thích với CPython >= 3.14.0, yêu cầu phiên bản Rust ổn định gần đây để biên dịch cục bộ hoặc chạy bản demo trực tuyến.
- **Blitz**: Dự án của DioxusLabs nhằm loại bỏ sự cồng kềnh của các trình duyệt truyền thống khi chỉ cần kết xuất HTML/CSS. Blitz hỗ trợ bố cục hiện đại (flexbox, grid) và tích hợp trực tiếp với WGPU.
- **GR00T-WholeBodyControl (WBC)**: Nền tảng của NVIDIA dùng để phát triển và triển khai các bộ điều khiển toàn thân cho robot nhân hình (humanoid), hỗ trợ các mô hình GR00T N1.5, N1.6 và dòng [[Radar — Điều khiển Robot và Mô phỏng chuyển động|GEAR-SONIC]].

---

## Nguồn (6)
- [[2026-08-11_radar_NVlabsGR00T-WholeBodyControl|NVlabs/GR00T-WholeBodyControl]] · [link](https://github.com/NVlabs/GR00T-WholeBodyControl)
- [[2026-08-09_radar_malisperpgrust|malisper/pgrust]] · [link](https://github.com/malisper/pgrust)
- [[2026-08-09_radar_surrealdbsurrealdb|surrealdb/surrealdb]] · [link](https://github.com/surrealdb/surrealdb)
- [[2026-08-09_radar_HakanSeven12OpenCADStudio|HakanSeven12/OpenCADStudio]] · [link](https://github.com/HakanSeven12/OpenCADStudio)
- [[2026-08-09_radar_RustPythonRustPython|RustPython/RustPython]] · [link](https://github.com/RustPython/RustPython)
- [[2026-08-09_radar_DioxusLabsblitz|DioxusLabs/blitz]] · [link](https://github.com/DioxusLabs/blitz)

## Liên quan
- [[Radar — Cơ sở dữ liệu và Công cụ lập trình thế hệ mới]]