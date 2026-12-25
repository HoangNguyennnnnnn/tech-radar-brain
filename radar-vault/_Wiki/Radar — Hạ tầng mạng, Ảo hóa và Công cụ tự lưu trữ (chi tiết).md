---
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-19'
---

# Hạ tầng mạng, Ảo hóa và Công cụ tự lưu trữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng mạng, Ảo hóa và Công cụ tự lưu trữ]] · 14 nguồn · 🗓 2026-08-21

## Tổng hợp đầy đủ

- **Ảo hóa & Hạ tầng AI cục bộ**:
  - *Firecracker*: Trình giám sát máy ảo (VMM) sử dụng KVM của Linux để tạo ra các microVMs kết hợp tính bảo mật của ảo hóa phần cứng với tốc độ của container, phục vụ các dịch vụ như AWS Lambda và AWS Fargate.
  - *Osmantic ODS*: Hệ thống triển khai giúp người dùng dễ dàng thiết lập homelab AI mà không cần tự cấu hình thủ công các công cụ suy luận, giao diện chat, quy trình tự động hóa hay tạo ảnh cục bộ.
- **Quản lý dữ liệu & Tiện ích**:
  - *DBX*: Client database đa nền tảng không chứa runtime cồng kềnh (không Java, không Python, không Chromium). DBX cho phép AI viết SQL trực tiếp trong editor và hỗ trợ các agent truy vấn dữ liệu qua giao thức MCP.
  - *BookOrbit*: Nền tảng đọc sách và quản lý thư viện tự lưu trữ ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]), hỗ trợ đồng bộ hóa tiến trình đọc và ghi chú 3 chiều giữa thiết bị Kobo, KOReader và trình duyệt web.
  - *OpenLogi*: Công cụ viết bằng Rust giúp cấu hình chuột, bàn phím Logitech qua giao thức HID++ mà không cần tài khoản hay gửi dữ liệu telemetry như phần mềm Options+ chính hãng.
  - *Scrapy*: Khung cào và trích xuất dữ liệu web cấu trúc cao nổi tiếng dành cho Python (yêu cầu Python 3.10+).
  - *Prettymaps*: Thư viện Python vẽ bản đồ nghệ thuật từ dữ liệu [[Radar — Ứng dụng mã nguồn mở thú vị trên Show HN — desktop, bản đồ, giả lập|OpenStreetMap]]. Tác giả bày tỏ quan điểm phản đối NFT và ngừng mở nguồn các dự án nghệ thuật tạo sinh khác để tránh bị lạm dụng.
  - *Amadeus Node & GenLayer*: Amadeus là node giao thức chạy hợp đồng thông minh AssemblyScript. GenLayer cung cấp boilerplate cho các "hợp đồng thông minh thông minh" (intelligent contracts) tích hợp trực tiếp khả năng kết nối web và LLM.
- **Mạng & Proxy**:
  - *Neko Master*: Giao diện trực quan hóa và phân tích lưu lượng mạng thời gian thực cho môi trường gateway cục bộ.
  - *AdGuard Home*: Máy chủ DNS chặn quảng cáo và trình theo dõi trên toàn bộ mạng gia đình mà không cần cài đặt phần mềm phía client.
  - *TG WS Proxy*: Proxy MTProto cục bộ cho Telegram Desktop giúp tăng tốc độ tải bằng cách chuyển hướng lưu lượng qua kết nối WebSocket.
  - *[[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|BPB Worker Panel]]*: Bảng điều khiển [[Radar — Công cụ và Framework phát triển AI|GUI]] cung cấp cấu hình [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|proxy]] miễn phí (VLESS, Trojan, Warp) chạy trên [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|Cloudflare]] Workers/Pages, tích hợp máy chủ DoH riêng và các quy tắc định tuyến thông minh để vượt chặn.

## Nguồn (14)
- [[2026-08-21_radar_foru17neko-master|foru17/neko-master]] · [link](https://github.com/foru17/neko-master)
- [[2026-08-21_radar_bookorbitbookorbit|bookorbit/bookorbit]] · [link](https://github.com/bookorbit/bookorbit)
- [[2026-08-21_radar_AdguardTeamAdGuardHome|AdguardTeam/AdGuardHome]] · [link](https://github.com/AdguardTeam/AdGuardHome)
- [[2026-08-21_radar_firecracker-microvmfirecracker|firecracker-microvm/firecracker]] · [link](https://github.com/firecracker-microvm/firecracker)
- [[2026-08-21_radar_OsmanticODS|Osmantic/ODS]] · [link](https://github.com/Osmantic/ODS)
- [[2026-08-21_radar_AprilNEAOpenLogi|AprilNEA/OpenLogi]] · [link](https://github.com/AprilNEA/OpenLogi)
- [[2026-08-20_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-08-20_radar_fluxerappfluxer|fluxerapp/fluxer]] · [link](https://github.com/fluxerapp/fluxer)
- [[2026-08-20_radar_marcelopratesprettymaps|marceloprates/prettymaps]] · [link](https://github.com/marceloprates/prettymaps)
- [[2026-08-20_radar_amadeusprotocolnode|amadeusprotocol/node]] · [link](https://github.com/amadeusprotocol/node)
- [[2026-08-20_radar_Flowsealtg-ws-proxy|Flowseal/tg-ws-proxy]] · [link](https://github.com/Flowseal/tg-ws-proxy)
- [[2026-08-19_radar_scrapyscrapy|scrapy/scrapy]] · [link](https://github.com/scrapy/scrapy)
- [[2026-08-19_radar_genlayerlabsgenlayer-project-b|genlayerlabs/genlayer-project-boilerplate]] · [link](https://github.com/genlayerlabs/genlayer-project-boilerplate)
- [[2026-08-19_radar_bia-pain-bacheBPB-Worker-Panel|bia-pain-bache/BPB-Worker-Panel]] · [link](https://github.com/bia-pain-bache/BPB-Worker-Panel)

## Liên quan
- [[Radar — Hạ tầng mạng, Giám sát & Bảo mật doanh nghiệp]]