---
aliases:
- Microsandbox
- Microsoft Execution Container
- MXC
- MicroVM
- Sandboxing
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-10-27'
---

# Môi trường Thực thi An toàn & Cô lập cho AI Agent

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-09-13

## Điểm chính

- `Microsandbox` cung cấp môi trường chạy microVM cục bộ, khởi động dưới 100ms, dùng để cô lập các tác vụ không đáng tin cậy của [[AI Agent]].
- Microsoft giới thiệu `MXC` (Microsoft eXecution Container), hệ thống hộp cát đa nền tảng hỗ trợ chạy mã do AI tạo ra hoặc các plugin không an toàn.
- Cả hai giải pháp đều cung cấp khả năng cách ly ở cấp độ phần cứng hoặc hệ điều hành để bảo vệ máy chủ vật lý.
- Hỗ trợ tích hợp sâu với các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] thông qua giao thức MCP hoặc SDK chuyên dụng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent (chi tiết)|Môi trường Thực thi An toàn & Cô lập cho AI Agent — chi tiết]]

## Nguồn (2)
- [[2026-09-13_radar_superradcompanymicrosandbox|superradcompany/microsandbox]] · [link](https://github.com/superradcompany/microsandbox)
- [[2026-09-10_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)

## Liên quan
- [[Radar — Bảo mật & Kiểm soát AI Agent]]
- [[Radar — Giao thức MCP & Bảo mật cho AI Agent (chi tiết)]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn (chi tiết)]]
- [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]]