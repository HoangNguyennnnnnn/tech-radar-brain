---
source_count: 13
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-27
---

# Công cụ phát triển Web, Tự động hoá & Quản lý dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ phát triển Web, Tự động hoá & Quản lý dữ liệu]] · 13 nguồn · 🗓 2026-08-27

## Tổng hợp đầy đủ

- **Thu thập dữ liệu và Triển khai ứng dụng**:
  - **Crawl4AI**: Công cụ cào dữ liệu web thân thiện với LLM. Phiên bản v0.9.2 sửa lỗi rò rỉ trang khi đóng luồng thu thập dữ liệu, bảo mật hóa Docker API server (bật xác thực mặc định, coi body yêu cầu là ranh giới không tin cậy để tránh RCE, SSRF). Công cụ này chuyển đổi trang web thành Markdown sạch để phục vụ các đường ống dữ liệu AI.
  - **Openship**: Nền tảng triển khai ứng dụng mã nguồn mở. Người dùng chỉ cần trỏ Openship tới một kho lưu trữ (repository), hệ thống sẽ tự động xây dựng, triển khai, định tuyến và cấu hình chứng chỉ TLS. Đối với cá nhân, Openship có thể chạy trực tiếp từ ứng dụng desktop và điều khiển máy chủ qua SSH mà không cần cài đặt phức tạp.
  - **pi-autoresearch**: Tiện ích mở rộng cho [[AI Agent]] `pi` chạy trong terminal, giúp tự động hóa các vòng lặp thử nghiệm tối ưu hóa (tốc độ kiểm thử, kích thước gói build, thời gian huấn luyện LLM) theo mô hình thử nghiệm - đo lường - giữ lại cải tiến - lặp lại.
- **Hệ điều hành đám mây và Cơ sở dữ liệu**:
  - **Puter**: Nền tảng máy tính ảo chạy trên trình duyệt. Đối với người dùng, Puter cung cấp các ứng dụng như Notepad, Voice Recorder, Spreadsheet. Đối với nhà phát triển, Puter cung cấp hosting, lưu trữ đám mây, cơ sở dữ liệu và serverless workers, cho phép xuất bản ứng dụng lên App Store tích hợp sẵn.
  - **NocoDB**: Giải pháp thay thế Airtable mã nguồn mở và tự lưu trữ. NocoDB hỗ trợ thiết lập nhanh qua Docker với SQLite hoặc PostgreSQL, tự động cấu hình SSL và cổng Traefik thông qua kịch bản cài đặt tự động.
  - **Seerr**: Trình quản lý yêu cầu và khám phá phương tiện truyền thông mã nguồn mở cho Jellyfin, Plex và Emby, tích hợp tốt với Sonarr và Radarr.
- **Framework Web và Công cụ Front-end**:
  - **Astro**: Framework xây dựng trang web tập trung vào nội dung (content-driven), tối ưu hóa hiệu năng đầu ra siêu nhẹ.
  - **Django**: Framework web Python cấp cao nổi tiếng với triết lý phát triển nhanh và thiết kế thực tế.
  - **Astryx**: Hệ thống thiết kế của Meta hỗ trợ hơn 13.000 ứng dụng nội bộ. Astryx cung cấp hơn 150 thành phần (components) có khả năng tùy biến cao, không bị khóa chặt vào thư viện tạo kiểu (styling library) nhờ viết bằng StyleX nhưng cho phép ghi đè bằng Tailwind hoặc CSS thuần.
  - **Biome**: Bộ công cụ hiệu năng cao cho các dự án web, tích hợp trình định dạng (formatter) và trình kiểm tra lỗi (linter) cho JavaScript, TypeScript, JSX, JSON, CSS và GraphQL với tốc độ vượt trội và độ tương thích 97% với Prettier.
  - **Joplin**: Ứng dụng ghi chú bảo mật, ưu tiên ngoại tuyến (offline-first), hỗ trợ định dạng Markdown và đồng bộ hóa mã hóa đầu cuối (E2EE).
  - **Evolution API**: API tích hợp WhatsApp mã nguồn mở, hỗ trợ cả Baileys-based WhatsApp Web API và WhatsApp Cloud API chính thức, kết nối được với Dify, OpenAI, RabbitMQ, Kafka.

---

## Nguồn (13)
- [[2026-08-27_radar_oblienopenship|oblien/openship]] · [link](https://github.com/oblien/openship)
- [[2026-08-27_radar_evolution-foundationevolution-|evolution-foundation/evolution-api]] · [link](https://github.com/evolution-foundation/evolution-api)
- [[2026-08-27_radar_jdxmise|jdx/mise]] · [link](https://github.com/jdx/mise)
- [[2026-08-25_radar_seerr-teamseerr|seerr-team/seerr]] · [link](https://github.com/seerr-team/seerr)
- [[2026-08-25_radar_davebcn87pi-autoresearch|davebcn87/pi-autoresearch]] · [link](https://github.com/davebcn87/pi-autoresearch)
- [[2026-08-25_radar_HeyPuterputer|HeyPuter/puter]] · [link](https://github.com/HeyPuter/puter)
- [[2026-08-24_radar_unclecodecrawl4ai|unclecode/crawl4ai]] · [link](https://github.com/unclecode/crawl4ai)
- [[2026-08-24_radar_withastroastro|withastro/astro]] · [link](https://github.com/withastro/astro)
- [[2026-08-24_radar_nocodbnocodb|nocodb/nocodb]] · [link](https://github.com/nocodb/nocodb)
- [[2026-08-24_radar_facebookastryx|facebook/astryx]] · [link](https://github.com/facebook/astryx)
- [[2026-08-24_radar_laurent22joplin|laurent22/joplin]] · [link](https://github.com/laurent22/joplin)
- [[2026-08-24_radar_djangodjango|django/django]] · [link](https://github.com/django/django)
- [[2026-08-24_radar_biomejsbiome|biomejs/biome]] · [link](https://github.com/biomejs/biome)