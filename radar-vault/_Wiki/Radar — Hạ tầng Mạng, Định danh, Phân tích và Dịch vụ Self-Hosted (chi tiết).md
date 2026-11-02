---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-02
---

# Hạ tầng Mạng, Định danh, Phân tích và Dịch vụ Self-Hosted — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Mạng, Định danh, Phân tích và Dịch vụ Self-Hosted]] · 7 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Phát triển các công cụ hạ tầng mạng và dịch vụ phân tán ưu tiên bảo mật và tự quản lý dữ liệu:
- **[[Radar — Hạ tầng Mạng, Định danh, Phân tích và Dịch vụ Self-Hosted|Home Assistant MCP]] Server** (Bài 20): Trình chủ MCP (Model Context Protocol) cho phép các trợ lý AI truy vấn trạng thái, điều khiển thiết bị nhà thông minh và quản lý tự động hóa Home Assistant bằng ngôn ngữ tự nhiên. Cài đặt đơn giản qua HACS.
- **Logto** (Bài 47): Hạ tầng xác thực và phân quyền (OIDC, OAuth 2.1) mã nguồn mở cho ứng dụng SaaS và AI. Tích hợp sẵn multi-tenancy, SSO doanh nghiệp, RBAC và hỗ trợ sẵn cho Model Context Protocol (MCP).
- **Umami** (Bài 34): Nền tảng phân tích website/sản phẩm không dùng cookie, bảo vệ quyền riêng tư. Hỗ trợ tự host, cơ sở dữ liệu PostgreSQL và bổ sung endpoint `/mcp` cho [[AI Agent]] kết nối dữ liệu phân tích.
- **AIVPN** (Bài 13): Dự án nghiên cứu kỹ thuật kết hợp đường hầm UDP mã hóa với ngụy trang lưu lượng (traffic masking), sử dụng cơ chế O(1) session lookup qua DashMap để vượt qua các công cụ kiểm tra gói tin sâu (DPI).
- **honk** (Bài 15): Engine proxy trong suốt cho Linux viết bằng Rust. Sử dụng eBPF datapath của `dae` và nhóm outbound của `sing-box`, hỗ trợ nhiều giao thức như SOCKS5, Shadowsocks, Trojan, Hysteria2, TUIC.
- **Mailu** (Bài 42): Hệ thống máy chủ email mã nguồn mở đóng gói dạng Docker images, cung cấp đầy đủ IMAP, SMTP, Webmail, chống spam (DMARC, SPF), mã hóa TLS/DKIM và đăng nhập Passkey.
- **Redlib** (Bài 51): Giao diện front-end riêng tư, siêu nhẹ viết bằng Rust dành cho Reddit (kế thừa Libreddit). Không chứa JavaScript, không quảng cáo, proxy toàn bộ yêu cầu qua server để chống theo dõi.

---

## Nguồn (7)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-26_radar_umami-softwareumami|umami-software/umami]] · [link](https://github.com/umami-software/umami)
- [[2026-10-25_radar_MailuMailu|Mailu/Mailu]] · [link](https://github.com/Mailu/Mailu)
- [[2026-10-25_radar_logto-iologto|logto-io/logto]] · [link](https://github.com/logto-io/logto)
- [[2026-10-24_radar_redlib-orgredlib|redlib-org/redlib]] · [link](https://github.com/redlib-org/redlib)