---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-14
---

# An ninh mạng, OSINT & Quản trị Hệ thống (Cybersecurity, OSINT & System Admin) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng, OSINT & Quản trị Hệ thống (Cybersecurity, OSINT & System Admin)]] · 7 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

- **Tình báo nguồn mở (OSINT)**: `smicallef/spiderfoot` tích hợp với hầu hết các nguồn dữ liệu có sẵn, sử dụng công cụ tương quan dựa trên YAML với 37 quy tắc xác định trước để phân tích dữ liệu bảo mật. Công cụ hỗ trợ giao diện web nhúng, CLI, tích hợp mạng TOR và xuất dữ liệu dưới dạng CSV/[[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]]/GEXF.
- **Xác thực email không gửi thư**: `reacherhq/check-if-email-exists` cung cấp một backend HTTP chạy qua Docker. Để xử lý khối lượng lớn, công cụ hỗ trợ cấu hình máy chủ proxy SOCKS5 qua cổng SMTP 25.
- **Workspace quản trị hệ thống**: `feigeCode/navop` là ứng dụng native không sử dụng WebView, hỗ trợ kết nối hàng loạt cơ sở dữ liệu (MySQL, PostgreSQL, SQLite, DuckDB, Redis, MongoDB, MQTT, v.v.) và quản lý file từ xa qua SFTP, SSH với khả năng chia tách khung hình linh hoạt.
- **Quản lý hạ tầng dạng GitOps**: `polarsquad/krops` lưu trữ trạng thái mong muốn của hạ tầng dưới dạng các tài nguyên Kubernetes trong Git thay vì sử dụng file trạng thái (.tfstate) của Terraform. Flux sẽ phân phối các tài nguyên này và các bộ điều khiển (controllers) liên tục điều hòa hạ tầng để khớp với cấu hình trong Git.
- **Công cụ mạng và tự động hóa**:
  - `p1neappleXpress/OpenFlux`: Công cụ nghiên cứu ngăn xếp mạng, thiết lập đường hầm TCP với các phương thức vận chuyển có thể cắm (pluggable transports), hỗ trợ VPN hệ thống trên iOS và Android.
  - `Flowseal/zapret-discord-youtube`: Công cụ hỗ trợ tăng tốc và vượt rào chặn cho Telegram Desktop, Discord và YouTube trên Windows (sử dụng WinDivert).
  - `wechaty/wechaty`: SDK tự động hóa quy trình bằng robot hội thoại (Conversational RPA) giúp xây dựng chatbot đa nền tảng (WhatsApp, WeChat) chỉ với vài dòng code.

---

## Nguồn (7)
- [[2026-09-14_radar_wechatywechaty|wechaty/wechaty]] · [link](https://github.com/wechaty/wechaty)
- [[2026-09-14_radar_reacherhqcheck-if-email-exists|reacherhq/check-if-email-exists]] · [link](https://github.com/reacherhq/check-if-email-exists)
- [[2026-09-14_radar_Flowsealzapret-discord-youtube|Flowseal/zapret-discord-youtube]] · [link](https://github.com/Flowseal/zapret-discord-youtube)
- [[2026-09-13_radar_p1neappleXpressOpenFlux|p1neappleXpress/OpenFlux]] · [link](https://github.com/p1neappleXpress/OpenFlux)
- [[2026-09-12_radar_feigeCodenavop|feigeCode/navop]] · [link](https://github.com/feigeCode/navop)
- [[2026-09-11_radar_smicallefspiderfoot|smicallef/spiderfoot]] · [link](https://github.com/smicallef/spiderfoot)
- [[2026-09-11_radar_polarsquadkrops|polarsquad/krops]] · [link](https://github.com/polarsquad/krops)