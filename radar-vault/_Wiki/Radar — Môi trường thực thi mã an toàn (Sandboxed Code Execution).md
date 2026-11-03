---
type: note
aliases:
- Microsoft Execution Container
- MXC
- Sandboxed Execution
- JSON Policy
- Sandboxed Code
- Untrusted Code
- MicroVM
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-11-03'
---

# Môi trường thực thi mã an toàn (Sandboxed Code Execution)

> 📄 Thông tin · 2 nguồn · 🗓 🔄 Cập nhật 2026-09-11

## Điểm chính

- Microsoft giới thiệu MXC (Microsoft eXecution Container), hệ thống sandbox đa nền tảng để chạy mã không đáng tin cậy (như đầu ra của LLM, plugin, công cụ).
- MXC hỗ trợ nhiều backend cô lập khác nhau bao gồm Windows Sandbox, LXC, Bubblewrap, Seatbelt (macOS) và MicroVM (NanVix).
- Hệ thống sử dụng cấu hình JSON thống nhất và SDK TypeScript để thiết lập các chính sách bảo mật nghiêm ngặt về hệ thống tệp và mạng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution) (chi tiết)|Môi trường thực thi mã an toàn (Sandboxed Code Execution) — chi tiết]]

## Nguồn (2)
- [[2026-09-10_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)
- [[2026-08-02_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)

## Liên quan
- [[Radar — Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox]]
- [[Radar — Môi trường phát triển và Huấn luyện Agentic]]
- [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent]]
- [[Radar — Hạ tầng và Công cụ Quản lý Container, Kubernetes]]
- [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent (chi tiết)]]
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]]