---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-03
---

# Môi trường thực thi mã an toàn (Sandboxed Code Execution) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]] · 1 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

- **Mục tiêu của [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)|MXC]]**: Giải quyết bài toán thực thi an toàn các đoạn mã do AI tạo ra hoặc các công cụ/plugin của bên thứ ba mà không gây nguy hại cho hệ thống máy chủ.
- **Các backend cô lập hỗ trợ**: MXC tích hợp nhiều giải pháp cô lập tùy thuộc vào nền tảng, bao gồm ProcessContainer, Windows Sandbox, LXC, Bubblewrap, Seatbelt (macOS), MicroVM (NanVix), Hyperlight, IsolationSession và WSLC.
- **Quản lý bằng chính sách (Policy-driven)**: Hệ thống cho phép định nghĩa các tham số thực thi và chính sách bảo mật (như quyền truy cập hệ thống tệp chỉ đọc hoặc đọc-ghi) thông qua một lược đồ JSON có phiên bản.
- **Lưu ý về bảo mật**: Microsoft cảnh báo đây là phiên bản xem trước sớm (early preview), các chính sách do MXC SDK tạo ra hiện tại có thể vẫn còn quá lỏng lẻo và chưa được coi là ranh giới bảo mật tuyệt đối. Hãng đang tiếp tục hoàn thiện trước khi phát hành rộng rãi.

---

## Nguồn (1)
- [[2026-08-02_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)