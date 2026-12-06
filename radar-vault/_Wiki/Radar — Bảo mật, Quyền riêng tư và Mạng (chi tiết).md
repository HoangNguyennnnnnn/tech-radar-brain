---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Bảo mật, Quyền riêng tư và Mạng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật, Quyền riêng tư và Mạng]] · 10 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Bảo mật và Quyền riêng tư Mạng:** Honk (2) là một engine proxy trong suốt cho Linux, hỗ trợ nhiều giao thức mạng. AIVPN (4) là một dự án nghiên cứu về VPN sử dụng mã hóa và che giấu lưu lượng để tránh bị phát hiện. Ardia (19) là một trình duyệt Chromium mã nguồn mở, tập trung vào quyền riêng tư, chặn quảng cáo và trình theo dõi. Mailu (40) là một máy chủ email mã nguồn mở, tập trung vào bảo mật và quyền riêng tư. Redlib (44) là một giao diện web riêng tư cho Reddit, tương tự Invidious cho YouTube.
- **Sandboxing và Kiểm soát Tiến trình:** Anthropic Sandbox Runtime (srt) (33) là một công cụ nhẹ để áp đặt giới hạn về hệ thống tệp và mạng cho các tiến trình tùy ý, không yêu cầu container.
- **Phân tích Web Bảo mật Quyền riêng tư:** Umami (28) là một nền tảng phân tích web và sản phẩm ưu tiên quyền riêng tư, không sử dụng cookie và không giám sát.
- **Nén Dữ liệu:** Brotli (27) là một thuật toán nén dữ liệu không mất mát, cung cấp tỷ lệ nén cao với tốc độ tương đương deflate.
Phát triển các công cụ hạ tầng mạng và dịch vụ phân tán ưu tiên bảo mật và tự quản lý dữ liệu:
- **[[Radar — Bảo mật, Quyền riêng tư và Mạng|Home Assistant MCP]] Server** (Bài 20): Trình chủ MCP (Model Context Protocol) cho phép các trợ lý AI truy vấn trạng thái, điều khiển thiết bị nhà thông minh và quản lý tự động hóa Home Assistant bằng ngôn ngữ tự nhiên. Cài đặt đơn giản qua HACS.
- **Logto** (Bài 47): Hạ tầng xác thực và phân quyền (OIDC, OAuth 2.1) mã nguồn mở cho ứng dụng SaaS và AI. Tích hợp sẵn multi-tenancy, SSO doanh nghiệp, RBAC và hỗ trợ sẵn cho Model Context Protocol (MCP).
- **Umami** (Bài 34): Nền tảng phân tích website/sản phẩm không dùng cookie, bảo vệ quyền riêng tư. Hỗ trợ tự host, cơ sở dữ liệu PostgreSQL và bổ sung endpoint `/mcp` cho [[AI Agent]] kết nối dữ liệu phân tích.
- **AIVPN** (Bài 13): Dự án nghiên cứu kỹ thuật kết hợp đường hầm UDP mã hóa với ngụy trang lưu lượng (traffic masking), sử dụng cơ chế O(1) session lookup qua DashMap để vượt qua các công cụ kiểm tra gói tin sâu (DPI).
- **honk** (Bài 15): Engine proxy trong suốt cho Linux viết bằng Rust. Sử dụng eBPF datapath của `dae` và nhóm outbound của `sing-box`, hỗ trợ nhiều giao thức như SOCKS5, Shadowsocks, Trojan, Hysteria2, TUIC.
- **Mailu** (Bài 42): Hệ thống máy chủ email mã nguồn mở đóng gói dạng Docker images, cung cấp đầy đủ IMAP, SMTP, Webmail, chống spam (DMARC, SPF), mã hóa TLS/DKIM và đăng nhập Passkey.
- **Redlib** (Bài 51): Giao diện front-end riêng tư, siêu nhẹ viết bằng Rust dành cho Reddit (kế thừa Libreddit). Không chứa [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]], không quảng cáo, proxy toàn bộ yêu cầu qua server để chống theo dõi.
---

## Nguồn (10)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-10-27_radar_mantrakp04ardia|mantrakp04/ardia]] · [link](https://github.com/mantrakp04/ardia)
- [[2026-10-26_radar_googlebrotli|google/brotli]] · [link](https://github.com/google/brotli)
- [[2026-10-26_radar_umami-softwareumami|umami-software/umami]] · [link](https://github.com/umami-software/umami)
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-25_radar_logto-iologto|logto-io/logto]] · [link](https://github.com/logto-io/logto)
- [[2026-10-25_radar_MailuMailu|Mailu/Mailu]] · [link](https://github.com/Mailu/Mailu)
- [[2026-10-24_radar_redlib-orgredlib|redlib-org/redlib]] · [link](https://github.com/redlib-org/redlib)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)