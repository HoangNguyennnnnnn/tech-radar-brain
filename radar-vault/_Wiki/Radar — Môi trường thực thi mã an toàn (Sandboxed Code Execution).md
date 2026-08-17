---
aliases:
- Microsoft Execution Container
- MXC
- Sandboxed Execution
- JSON Policy
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-08-03'
---

# Môi trường thực thi mã an toàn (Sandboxed Code Execution)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-08-03

## Điểm chính

- Microsoft giới thiệu bản xem trước của Microsoft eXecution Container (MXC), hệ thống thực thi mã cô lập đa nền tảng.
- Thiết kế để chạy các đoạn mã không đáng tin cậy (đầu ra của mô hình AI, plugin, công cụ) trên Windows, Linux và macOS.
- Cung cấp nhiều backend cô lập từ sandbox tiến trình gốc của hệ điều hành đến máy ảo toàn phần (VM).
- Quản lý chính sách bảo mật và tham số thực thi thông qua cấu hình [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]] thống nhất và [[Radar — Công cụ Lập trình, Tối ưu hóa và Đóng gói Ứng dụng|TypeScript]] SDK.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution) (chi tiết)|Môi trường thực thi mã an toàn (Sandboxed Code Execution) — chi tiết]]

## Nguồn (1)
- [[2026-08-02_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)

## Liên quan
- [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent]]
- [[Radar — Giao thức MCP & Bảo mật cho AI Agent (chi tiết)]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn (chi tiết)]]