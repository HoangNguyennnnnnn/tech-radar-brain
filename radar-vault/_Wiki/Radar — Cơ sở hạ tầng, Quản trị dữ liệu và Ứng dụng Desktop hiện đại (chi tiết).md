---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-05'
---

# Cơ sở hạ tầng, Quản trị dữ liệu và Ứng dụng Desktop hiện đại — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở hạ tầng, Quản trị dữ liệu và Ứng dụng Desktop hiện đại]] · 15 nguồn · 🗓 2026-07-27

## Tổng hợp đầy đủ

- **Hạ tầng tính toán và Quản lý dữ liệu**:
  - **SkyPilot (Bài 52)**: Nền tảng điều phối tính toán AI, giúp các đội ngũ tối ưu hóa việc sử dụng GPU. Tính năng mới *SkyPilot Sandboxes* cho phép chạy mã độc hại do LLM tạo ra một cách an toàn trên Kubernetes.
  - **Windmill (Bài 37)**: Nền tảng nhà phát triển mã nguồn mở thay thế cho Retool và Temporal, tự động chuyển đổi các đoạn script thành webhook, workflow và giao diện người dùng với hiệu năng cao.
  - **Crawl4AI (Bài 38)**: Công cụ cào và trích xuất dữ liệu web tối ưu cho LLM, chuyển đổi trang web thành định dạng [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] sạch. Phiên bản mới nâng cao tính bảo mật cho [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]] API và tối ưu hóa bộ nhớ.
  - **[[Radar — Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways|LLM Gateway]] (Bài 45)**: Cổng API mã nguồn mở giúp định tuyến, quản lý khóa API và phân tích chi phí/token trên nhiều nhà cung cấp LLM.
  - **Apache Superset (Bài 26)**: Nền tảng khám phá và trực quan hóa dữ liệu cấp doanh nghiệp, hỗ trợ truy vấn SQL nâng cao và tích hợp nhiều nguồn dữ liệu.
- **Ứng dụng Desktop và Tiện ích hệ thống**:
  - **Tauri (Bài 40)**: Khung phát triển ứng dụng sử dụng Rust cho backend và HTML/JS/CSS cho frontend, giúp tạo ra các file thực thi cực nhỏ và bảo mật.
  - **DBX (Bài 48)**: Trình quản lý DB chỉ 20 MB (không cần Java hay Python), hỗ trợ 70+ cơ sở dữ liệu (MySQL, [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]], [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]], MongoDB...), tích hợp AI viết [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] trực tiếp và hỗ trợ giao thức [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]] cho các AI Agent truy vấn.
  - **[[Radar — Quản lý luồng công việc song song và kiểm soát phiên bản cho AI|GitButler]] (Bài 17)**: Giao diện quản lý Git hiện đại hỗ trợ các nhánh xếp chồng (stacked branches) và làm việc song song, tối ưu cho quy trình làm việc của con người và AI Agent.
  - **OmniGet (Bài 41)**: Ứng dụng desktop tải và quản lý tài liệu/media từ hơn 1800 trang web (tích hợp yt-dlp, đọc PDF/EPUB, ghi chú mốc thời gian).
  - **World Monitor (Bài 56)**: Bảng điều khiển thông tin địa chính trị, tin tức toàn cầu thời gian thực sử dụng bản đồ 3D/WebGL, đóng gói bằng Tauri 2.
  - **Superfile (Bài 36)**: Trình quản lý tệp tin giao diện terminal (TUI) hiện đại và đẹp mắt.
  - **inshellisense (Bài 8)**: Công cụ tự động hoàn thành lệnh (autocomplete) kiểu IDE cho terminal, hỗ trợ hơn 600 công cụ CLI từ Microsoft.
  - **Paperless-ngx (Bài 42)**: Hệ thống quản lý tài liệu giúp số hóa, lập chỉ mục và lưu trữ tài liệu giấy thành kho lưu trữ trực tuyến có thể tìm kiếm.
- **Công nghệ mạng và Cảm biến đặc biệt**:
  - **RuView (Bài 53)**: Nền tảng cảm biến WiFi biến sóng vô tuyến từ router thành thông tin không gian, cho phép phát hiện người, đo nhịp thở/nhịp tim xuyên tường mà không cần camera, tích hợp trực tiếp với Home Assistant và Apple Home.
  - **BitChat (Bài 32)**: Ứng dụng nhắn tin phi tập trung sử dụng mạng lưới Bluetooth mesh cho ngoại tuyến và giao thức Nostr cho trực tuyến, không cần tài khoản hay số điện thoại.
- **Đào tạo và Mô hình hóa**:
  - **AI Engineering from Scratch (Bài 44)**: Giáo trình kỹ thuật AI mã nguồn mở gồm 503 bài học (~320 giờ) giúp tự xây dựng các thuật toán AI từ toán học cơ bản bằng Python, TS, Rust, Julia.
  - **[[Radar — Thư viện và Mô hình AI chuyên biệt cho Tính toán Hiệu năng cao (Specialized AI|PyTorch Geometric]] (Bài 54)**: Thư viện mạng thần kinh đồ thị (GNN) phổ biến xây dựng trên [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)|PyTorch]] dành cho dữ liệu cấu trúc phức tạp.
  - **LikeC4 (Bài 57)**: Ngôn ngữ mô hình hóa giúp tự động vẽ sơ đồ [[Radar — Công cụ Phát triển Phần mềm và Ngôn ngữ|kiến trúc phần mềm]] trực tiếp từ mã nguồn.
  - **TorBot (Bài 25)**: Công cụ tình báo nguồn mở (OSINT) dành cho Dark Web, hỗ trợ thu thập liên kết (.onion) và trực quan hóa cấu trúc liên kết.

## Nguồn (15)
- [[2026-07-27_radar_microsoftinshellisense|microsoft/inshellisense]] · [link](https://github.com/microsoft/inshellisense)
- [[2026-07-27_radar_gitbutlerappgitbutler|gitbutlerapp/gitbutler]] · [link](https://github.com/gitbutlerapp/gitbutler)
- [[2026-07-27_radar_DedSecInsideTorBot|DedSecInside/TorBot]] · [link](https://github.com/DedSecInside/TorBot)
- [[2026-07-27_radar_apachesuperset|apache/superset]] · [link](https://github.com/apache/superset)
- [[2026-07-27_radar_permissionlesstechbitchat|permissionlesstech/bitchat]] · [link](https://github.com/permissionlesstech/bitchat)
- [[2026-07-26_radar_yorukotsuperfile|yorukot/superfile]] · [link](https://github.com/yorukot/superfile)
- [[2026-07-26_radar_windmill-labswindmill|windmill-labs/windmill]] · [link](https://github.com/windmill-labs/windmill)
- [[2026-07-26_radar_unclecodecrawl4ai|unclecode/crawl4ai]] · [link](https://github.com/unclecode/crawl4ai)
- [[2026-07-26_radar_tauri-appstauri|tauri-apps/tauri]] · [link](https://github.com/tauri-apps/tauri)
- [[2026-07-26_radar_tonhowtfomniget|tonhowtf/omniget]] · [link](https://github.com/tonhowtf/omniget)
- [[2026-07-26_radar_paperless-ngxpaperless-ngx|paperless-ngx/paperless-ngx]] · [link](https://github.com/paperless-ngx/paperless-ngx)
- [[2026-07-26_radar_rohitg00ai-engineering-from-sc|rohitg00/ai-engineering-from-scratch]] · [link](https://github.com/rohitg00/ai-engineering-from-scratch)
- [[2026-07-26_radar_theopencollmgateway|theopenco/llmgateway]] · [link](https://github.com/theopenco/llmgateway)
- [[2026-07-26_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-26_radar_skypilot-orgskypilot|skypilot-org/skypilot]] · [link](https://github.com/skypilot-org/skypilot)

## Liên quan
- [[Radar — DevOps, Cơ sở dữ liệu & Điều phối quy trình]]
- [[Radar — Hạ tầng và Công cụ Quản lý Container, Kubernetes]]
- [[Radar — Nền tảng & Công cụ quản trị doanh nghiệp]]