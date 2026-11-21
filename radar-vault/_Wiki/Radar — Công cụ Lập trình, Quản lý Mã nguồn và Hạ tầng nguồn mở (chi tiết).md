---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-06'
---

# Công cụ Lập trình, Quản lý Mã nguồn và Hạ tầng nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Lập trình, Quản lý Mã nguồn và Hạ tầng nguồn mở]] · 10 nguồn · 🗓 2026-08-25

## Tổng hợp đầy đủ

- **Quản lý mã nguồn**:
  - `GitButler` là một client Git thế hệ mới (viết bằng Tauri/Rust/Svelte) hỗ trợ các tính năng nâng cao như nhánh xếp chồng (stacked branches), nhánh song song (parallel branches) và quản lý commit trực quan bằng kéo thả, được thiết kế tối ưu cho cả lập trình viên và các AI Agent làm việc trên cùng một kho mã nguồn.
  - `Gitoxide` tiếp tục phát triển bản thực thi Git thuần bằng Rust an toàn, nhanh chóng và chính xác để thay thế cho các thư viện cũ như git2.
- **Nền tảng phát triển & Tự động hóa**:
  - `Puter` là một hệ điều hành đám mây/máy tính internet nguồn mở, tự host. Nó cung cấp đầy đủ các ứng dụng văn phòng cho người dùng và các dịch vụ lưu trữ, cơ sở dữ liệu, serverless workers cho nhà phát triển.
  - `Windmill` là nền tảng nhà phát triển nguồn mở thay thế cho Retool và Temporal, hỗ trợ chuyển đổi các đoạn script (Python, TypeScript, Go, Rust...) thành webhook, quy trình tự động hóa và giao diện người dùng một cách nhanh nhất (tốc độ chạy workflow nhanh gấp 13 lần Airflow).
  - `NocoBase` kết hợp AI và no-code để xây dựng nhanh các hệ thống quản trị doanh nghiệp trên nền tảng hạ tầng đã được kiểm chứng, thay vì phải tạo lại mọi thứ từ đầu.
- **Hạ tầng & Tiện ích khác**:
  - `Sub2API` cung cấp giải pháp gateway API nguồn mở giúp người dùng gộp chung các gói đăng ký trả phí của Claude, OpenAI, Gemini, Grok để chia sẻ hạn mức (pinn car) nhằm tối ưu hóa chi phí sử dụng.
  - `NocoDB` (thay thế Airtable nguồn mở), `Vaultwarden` (máy chủ Bitwarden gọn nhẹ bằng Rust), `Anchor` (khung phát triển hợp đồng thông minh Solana bằng Rust), và `usage` (định nghĩa giao diện dòng lệnh CLI bằng đặc tả KDL di động).

---

## Nguồn (10)
- [[2026-08-25_radar_HeyPuterputer|HeyPuter/puter]] · [link](https://github.com/HeyPuter/puter)
- [[2026-08-25_radar_otter-secanchor|otter-sec/anchor]] · [link](https://github.com/otter-sec/anchor)
- [[2026-08-25_radar_jdxusage|jdx/usage]] · [link](https://github.com/jdx/usage)
- [[2026-08-25_radar_GitoxideLabsgitoxide|GitoxideLabs/gitoxide]] · [link](https://github.com/GitoxideLabs/gitoxide)
- [[2026-08-24_radar_gitbutlerappgitbutler|gitbutlerapp/gitbutler]] · [link](https://github.com/gitbutlerapp/gitbutler)
- [[2026-08-24_radar_nocodbnocodb|nocodb/nocodb]] · [link](https://github.com/nocodb/nocodb)
- [[2026-08-23_radar_windmill-labswindmill|windmill-labs/windmill]] · [link](https://github.com/windmill-labs/windmill)
- [[2026-08-23_radar_Wei-Shawsub2api|Wei-Shaw/sub2api]] · [link](https://github.com/Wei-Shaw/sub2api)
- [[2026-08-23_radar_dani-garciavaultwarden|dani-garcia/vaultwarden]] · [link](https://github.com/dani-garcia/vaultwarden)
- [[2026-08-23_radar_nocobasenocobase|nocobase/nocobase]] · [link](https://github.com/nocobase/nocobase)

## Liên quan
- [[Radar — Quản lý và Tối ưu hóa Mã nguồn và Môi trường Phát triển]]