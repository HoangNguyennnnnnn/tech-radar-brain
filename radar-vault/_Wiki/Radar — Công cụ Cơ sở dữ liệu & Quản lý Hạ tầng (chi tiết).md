---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-21'
---

# Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng]] · 6 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

- **Công cụ dữ liệu**: `DBX` không yêu cầu Java JRE hay Python venv, chạy dưới dạng một tệp thực thi duy nhất trên macOS, Windows và Linux. Nó tích hợp AI hỗ trợ viết [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] trực tiếp trong trình soạn thảo và cho phép các [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]] agent (như [[Radar — Tối ưu hóa và Công cụ bổ trợ cho AI Coding Agent|Cursor]], Claude Code) truy vấn cơ sở dữ liệu thông qua giao thức [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]. `SQLx` hỗ trợ PostgreSQL, MySQL, MariaDB và SQLite, sử dụng hoàn toàn mã an toàn (safe code) cho các driver Postgres và MySQL.
- **Hạ tầng và Triển khai**: `Openship` cho phép triển khai dự án bằng cách tự động phát hiện stack công nghệ và đóng gói container mà không cần file cấu hình. Người dùng cá nhân có thể dùng ứng dụng desktop để điều khiển server qua SSH. `Kata Containers` hỗ trợ các kiến trúc x86_64, aarch64, ppc64le và s390x. `RustDesk Server` cung cấp các tệp thực thi `hbbs` (ID server) và `hbbr` (relay server) để thiết lập kết nối từ xa an toàn.

## Nguồn (6)
- [[2026-07-23_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-23_radar_transact-rssqlx|transact-rs/sqlx]] · [link](https://github.com/transact-rs/sqlx)
- [[2026-07-23_radar_oblienopenship|oblien/openship]] · [link](https://github.com/oblien/openship)
- [[2026-07-23_radar_likec4likec4|likec4/likec4]] · [link](https://github.com/likec4/likec4)
- [[2026-07-23_radar_kata-containerskata-containers|kata-containers/kata-containers]] · [link](https://github.com/kata-containers/kata-containers)
- [[2026-07-23_radar_rustdeskrustdesk-server|rustdesk/rustdesk-server]] · [link](https://github.com/rustdesk/rustdesk-server)

## Liên quan
- [[Radar — Hạ tầng mạng, Ảo hóa và Công cụ tự lưu trữ]]
- [[Radar — Nền tảng & Công cụ quản trị doanh nghiệp]]
- [[Radar — Cơ sở hạ tầng, Quản trị dữ liệu và Ứng dụng Desktop hiện đại]]
- [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &]]
- [[Radar — Nền tảng và Công cụ Tự host (Self-hosted)]]