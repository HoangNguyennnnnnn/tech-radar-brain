---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-07-24'
---

# Khung phát triển Web & Ứng dụng di động nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển Web & Ứng dụng di động nguồn mở]] · 5 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

- **Hệ sinh thái Rust cho Web**: `Dioxus` cho phép xây dựng ứng dụng đa nền tảng từ một cơ sở mã duy nhất, tích hợp quản lý trạng thái dựa trên signal và tính năng `dx serve --hotpatch` để cập nhật mã Rust trong thời gian thực. `Topcoat` render toàn bộ markup trên server nhưng dịch các biểu thức `$(...)` thành [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]] chạy trực tiếp trên trình duyệt, loại bỏ nhu cầu về bundle WASM hoặc bước build phía client.
- **Hệ thống thiết kế & Mẫu dự án**: `Astryx` là hệ thống thiết kế lớn nhất của Meta (được sử dụng trong hơn 13.000 ứng dụng nội bộ) nay được mở mã nguồn. Nó cung cấp hơn 150 thành phần có thể truy cập, hỗ trợ ghi đè lớp CSS bằng Tailwind hoặc CSS modules. Mẫu dự án `full-stack-fastapi-template` tích hợp sẵn xác thực JWT, kiểm thử Playwright, Traefik làm reverse proxy và quy trình CI/CD qua GitHub Actions.

## Nguồn (5)
- [[2026-07-23_radar_tokio-rstopcoat|tokio-rs/topcoat]] · [link](https://github.com/tokio-rs/topcoat)
- [[2026-07-23_radar_fastapifull-stack-fastapi-temp|fastapi/full-stack-fastapi-template]] · [link](https://github.com/fastapi/full-stack-fastapi-template)
- [[2026-07-23_radar_expoexpo|expo/expo]] · [link](https://github.com/expo/expo)
- [[2026-07-23_radar_facebookastryx|facebook/astryx]] · [link](https://github.com/facebook/astryx)
- [[2026-07-23_radar_DioxusLabsdioxus|DioxusLabs/dioxus]] · [link](https://github.com/DioxusLabs/dioxus)

## Liên quan
- [[Radar — Nền tảng và Công cụ Tự host (Self-hosted)]]