---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- WinDroid
- NixBox
- Android Apps
- Arch Linux ARM64
- Windows 10 Mobile
- Non-Root
updated: '2027-01-01'
status: draft
source_count: 2
---

# Giải pháp vận hành hệ điều hành desktop trên Android không cần Root

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- WinDroid (Bài 23): Chạy trực tiếp hệ điều hành Windows 10 Mobile (ARM64) gốc bên trong một ứng dụng Android thông thường, không cần root hay máy ảo (VM).
- NixBox (Bài 24): Mang giao diện desktop Arch Linux ARM64 lên Android với đầy đủ X11, systemd và trình duyệt Chromium hỗ trợ tăng tốc phần cứng WebGL/WebGPU.
- Tốc độ xử lý nguyên bản: Các mã lệnh ARM64 chạy trực tiếp trên vi xử lý của điện thoại như các tiến trình Android chuẩn.
- Đổi mới kỹ thuật: Sử dụng cơ chế bắt system call (seccomp) để xử lý các lệnh bị Android cấm ngay bên trong tiến trình mà không làm giảm hiệu năng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giải pháp vận hành hệ điều hành desktop trên Android không cần Root (chi tiết)|Giải pháp vận hành hệ điều hành desktop trên Android không cần Root — chi tiết]]

## Nguồn (2)
- [[2026-12-30_radar_WindyShaWinDroid|WindySha/WinDroid]] · [link](https://github.com/WindySha/WinDroid) · 📅 2026-12-28T08:46:30Z
- [[2026-12-30_radar_ecooxainixbox|ecooxai/nixbox]] · [link](https://github.com/ecooxai/nixbox) · 📅 2026-12-28T19:35:35Z

## Liên quan
- [[Radar — Công Cụ Lập Trình, UI và Tiện Ích Hệ Thống]]
- [[Radar — Khả năng vận hành HarmonyOS trên Android qua Droidmony]]
- [[Radar — Lớp tương thích ứng dụng Android Tinydroid]]
- [[Radar — Lớp tương thích ứng dụng Android Tinydroid (chi tiết)]]