---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-01'
---

# Công cụ Lập trình và Hạ tầng Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Lập trình và Hạ tầng Hệ thống]] · 12 nguồn · 🗓 2026-09-04

## Tổng hợp đầy đủ

- **Hạ tầng và Triển khai**:
  - **Dokploy**: Nền tảng PaaS tự lưu trữ miễn phí hỗ trợ triển khai ứng dụng (Node.js, PHP, Python, Go...) và quản lý cơ sở dữ liệu (MySQL, PostgreSQL, MongoDB...), tích hợp sẵn sao lưu tự động, Docker Compose, Docker Swarm và định tuyến Traefik.
  - **portless**: Công cụ proxy cục bộ tự động chuyển đổi các cổng phát triển (ví dụ `localhost:3000`) thành các URL dạng `https://myapp.localhost` ổn định.
  - **workmux**: Công cụ quản lý quy trình làm việc song song, kết hợp Git Worktrees và các cửa sổ tmux (hoặc kitty, WezTerm, Zellij) để chạy nhiều tác vụ hoặc AI Agent song song mà không bị xung đột nhánh.
- **Xử lý tệp và Định dạng**:
  - **ConvertX**: Công cụ chuyển đổi tệp trực tuyến tự lưu trữ viết bằng TypeScript, Bun và Elysia, hỗ trợ hơn 1000 định dạng thông qua các thư viện như FFmpeg, LibreOffice, Pandoc.
  - **pdf-inspector**: Thư viện Rust tốc độ cao của Firecrawl giúp phân loại [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] (quét hay văn bản gốc) trong 10-50ms và trích xuất văn bản sang định dạng [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] sạch mà không cần OCR cho khoảng 54% tài liệu không cần thiết.
  - **{fmt}**: Thư viện định dạng mã nguồn mở cho C++ cung cấp giải pháp thay thế nhanh và an toàn cho C stdio và C++ iostreams.
- **Hệ sinh thái Rust**:
  - **wgpu**: API đồ họa đa nền tảng, an toàn viết bằng Rust thuần, đóng vai trò cốt lõi cho tích hợp WebGPU trong Firefox, Servo và Deno.
  - **egui**: Thư viện GUI chế độ tức thời (immediate mode) dễ sử dụng bằng Rust, chạy được cả trên web (WebAssembly) và ứng dụng bản địa.
  - **servo**: Dự án động cơ trình duyệt web song song nguyên mẫu viết bằng Rust, hướng tới mục tiêu nhẹ và hiệu năng cao.
  - **stalwart**: Máy chủ email và cộng tác tất cả trong một viết bằng Rust, hỗ trợ đầy đủ các giao thức IMAP, JMAP, SMTP, CalDAV, CardDAV, WebDAV.
- **Công cụ mạng và Quản lý gói**:
  - **pnpm**: Trình quản lý gói Node.js nhanh và tiết kiệm dung lượng đĩa nhờ cơ chế lưu trữ nội dung địa chỉ (content-addressable).
  - **trippy**: Công cụ chẩn đoán mạng kết hợp tính năng của traceroute và ping, chạy trên nhiều hệ điều hành.

---

## Nguồn (12)
- [[2026-09-04_radar_C4illinConvertX|C4illin/ConvertX]] · [link](https://github.com/C4illin/ConvertX)
- [[2026-09-04_radar_pnpmpnpm|pnpm/pnpm]] · [link](https://github.com/pnpm/pnpm)
- [[2026-09-04_radar_gfx-rswgpu|gfx-rs/wgpu]] · [link](https://github.com/gfx-rs/wgpu)
- [[2026-09-04_radar_fujiapple852trippy|fujiapple852/trippy]] · [link](https://github.com/fujiapple852/trippy)
- [[2026-09-04_radar_emilkegui|emilk/egui]] · [link](https://github.com/emilk/egui)
- [[2026-09-04_radar_vercel-labsportless|vercel-labs/portless]] · [link](https://github.com/vercel-labs/portless)
- [[2026-09-04_radar_fmtlibfmt|fmtlib/fmt]] · [link](https://github.com/fmtlib/fmt)
- [[2026-09-03_radar_raineworkmux|raine/workmux]] · [link](https://github.com/raine/workmux)
- [[2026-09-03_radar_servoservo|servo/servo]] · [link](https://github.com/servo/servo)
- [[2026-09-03_radar_stalwartlabsstalwart|stalwartlabs/stalwart]] · [link](https://github.com/stalwartlabs/stalwart)
- [[2026-09-03_radar_firecrawlpdf-inspector|firecrawl/pdf-inspector]] · [link](https://github.com/firecrawl/pdf-inspector)
- [[2026-09-03_radar_Dokploydokploy|Dokploy/dokploy]] · [link](https://github.com/Dokploy/dokploy)

## Liên quan
- [[Radar — Công cụ Phát triển và Triển khai Ứng dụng]]