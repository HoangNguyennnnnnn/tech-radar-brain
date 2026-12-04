---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Công cụ Lập trình, Quản lý Mã nguồn & Tài nguyên Phát triển (Developer Tools) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Lập trình, Quản lý Mã nguồn & Tài nguyên Phát triển (Developer Tools)]] · 10 nguồn · 🗓 2026-09-12

## Tổng hợp đầy đủ

- **Phân tích & Đánh giá mã nguồn**:
  - `ast-grep` là công cụ CLI viết bằng Rust cho phép tìm kiếm cấu trúc mã nguồn bằng cách khớp các nút AST thay vì văn bản thuần túy, hỗ trợ viết pattern bằng mã thông thường và sử dụng ký tự đại diện (wildcard) dạng `$MATCH`.
  - `herdr-reviewr` là một bảng review code và xem file tích hợp cho công cụ `herdr`. Khi agent viết mã, người dùng có thể xem diff, bình luận trực tiếp trên từng dòng và gửi phản hồi lại cho agent ngay trong terminal.
- **Hạ tầng giao diện & Workspace**:
  - `navop` là không gian làm việc đa năng (all-in-one) cho cơ sở dữ liệu (MySQL, PostgreSQL, SQLite, [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]], v.v.), SSH, SFTP, terminal và AI agent, được xây dựng bằng Rust và GPUI với khả năng tăng tốc phần cứng bằng GPU (không dùng WebView).
  - `gpuix` cung cấp các React bindings cho GPUI của Zed, cho phép xây dựng ứng dụng desktop native hiệu năng cao, kết xuất trực tiếp qua Metal, DirectX hoặc Vulkan bằng React và TypeScript mà không cần Electron.
- **Bảo mật thực thi mã**: Microsoft giới thiệu `mxc` (eXecution Container), một hệ thống sandbox giúp chạy mã không đáng tin cậy (như code do LLM tạo ra hoặc plugin) trên Windows, Linux và macOS với nhiều backend chứa (OS-native process sandboxes, MicroVM, Hyperlight, v.v.).
- **Tài nguyên & Thư viện**:
  - `Ontology-Playground` của Microsoft là ứng dụng web tĩnh miễn phí để học tập và thiết kế trực quan các bản đồ ontology và Microsoft Fabric IQ.
  - `solid` (SolidJS) là thư viện JS khai báo để xây dựng giao diện người dùng với cơ chế phản ứng tinh gọn (fine-grained reactivity) thay vì Virtual DOM.
  - `rustlings` cung cấp các bài tập nhỏ để làm quen với việc đọc và viết mã nguồn Rust.
  - `system-design-notes` tổng hợp ghi chú chi tiết từ cuốn sách nổi tiếng "System Design Interview" của Alex Xu (Tập 1 và 2).
  - `awesome-python` là danh sách tuyển chọn các framework, thư viện và công cụ tốt nhất trong hệ sinh thái Python.

## Nguồn (10)
- [[2026-09-12_radar_microsoftOntology-Playground|microsoft/Ontology-Playground]] · [link](https://github.com/microsoft/Ontology-Playground)
- [[2026-09-12_radar_persiyanovherdr-reviewr|persiyanov/herdr-reviewr]] · [link](https://github.com/persiyanov/herdr-reviewr)
- [[2026-09-12_radar_ast-grepast-grep|ast-grep/ast-grep]] · [link](https://github.com/ast-grep/ast-grep)
- [[2026-09-12_radar_feigeCodenavop|feigeCode/navop]] · [link](https://github.com/feigeCode/navop)
- [[2026-09-11_radar_liquidslrsystem-design-notes|liquidslr/system-design-notes]] · [link](https://github.com/liquidslr/system-design-notes)
- [[2026-09-11_radar_solidjssolid|solidjs/solid]] · [link](https://github.com/solidjs/solid)
- [[2026-09-10_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)
- [[2026-09-10_radar_rust-langrustlings|rust-lang/rustlings]] · [link](https://github.com/rust-lang/rustlings)
- [[2026-09-09_radar_vintaawesome-python|vinta/awesome-python]] · [link](https://github.com/vinta/awesome-python)
- [[2026-09-09_radar_remorsesgpuix|remorses/gpuix]] · [link](https://github.com/remorses/gpuix)

## Liên quan
- [[Radar — Công cụ và Nền tảng Phân tích Mã nguồn]]