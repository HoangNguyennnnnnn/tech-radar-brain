---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-26'
---

# Môi trường Thực thi An toàn & Cô lập cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent]] · 2 nguồn · 🗓 2026-09-13

## Tổng hợp đầy đủ

- **Microsandbox**: Đây là một môi trường chạy microVM cục bộ, gọn nhẹ, hỗ trợ chạy các hình ảnh container tiêu chuẩn OCI từ Docker Hub hoặc GHCR. Microsandbox có thể nhúng trực tiếp vào mã nguồn (TypeScript, Rust, Python, Go) mà không cần máy chủ thiết lập hay tiến trình daemon chạy ngầm. Nó hỗ trợ các kỹ năng của [[AI Agent]] và máy chủ MCP, cho phép tác nhân tự tạo ra các hộp cát bảo mật để thực thi mã của người dùng hoặc các trình thu thập dữ liệu (scrapers).
- **Microsoft eXecution Container (MXC)**: Hệ thống này cung cấp một cơ chế cô lập và ngăn chặn phân lớp dựa trên chính sách. MXC hỗ trợ nhiều backend cô lập khác nhau tùy thuộc vào nền tảng (như ProcessContainer, Windows Sandbox, LXC, Bubblewrap, Seatbelt trên macOS, MicroVM NanVix, Hyperlight). Toàn bộ tham số thực thi và chính sách bảo mật được định nghĩa qua lược đồ JSON thống nhất. Microsoft lưu ý đây là phiên bản xem trước sớm và chưa nên coi các cấu hình hiện tại là ranh giới bảo mật tuyệt đối.

## Nguồn (2)
- [[2026-09-13_radar_superradcompanymicrosandbox|superradcompany/microsandbox]] · [link](https://github.com/superradcompany/microsandbox)
- [[2026-09-10_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)

## Liên quan
- [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent]]