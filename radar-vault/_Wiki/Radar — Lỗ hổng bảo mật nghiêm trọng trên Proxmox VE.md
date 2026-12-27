---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Proxmox VE
- CVE-2026-157312
- spiceterm
- Root Privilege Escalation
- Container Security
updated: '2026-12-27'
status: draft
source_count: 1
---

# Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Lỗ hổng tràn số nguyên (integer overflow) trong `spiceterm` cho phép người dùng chỉ có quyền truy cập console của một container có thể chiếm quyền điều khiển và thực thi lệnh dưới quyền `root` trên máy chủ host. · 🗓 2026-12-27
- Tiến trình `spiceterm` mặc định chạy với đặc quyền `root` trên host, khi nhận thông số kích thước màn hình bất thường sẽ gây hư hỏng bộ nhớ (memory corruption). · 🗓 2026-12-27
- Tất cả các hệ thống Proxmox VE 9.3 chưa cập nhật bản vá đều có rủi ro bị khai thác triệt để. · 🗓 2026-12-27

## Điểm chính

- Proxmox phát hành gấp các bản vá `spiceterm 3.4.3` và `vncterm 1.9.3` để sửa 5 lỗ hổng bảo mật nghiêm trọng.
- Lỗ hổng CVE-2026-157312 cho phép nâng quyền từ console của 1 LXC container lên root của máy chủ Proxmox VE host.
- Chuyên gia John Jean (Wargan) đã phát hiện và báo cáo lỗ hổng cho Proxmox từ ngày 17/12/2026.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE (chi tiết)|Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Proxmox_VE_flaw_lets_container|Proxmox VE flaw lets container console users run commands as root on the host]] · [link](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) · 📅 Sat, 26 Dec 2026 17:35:31 +0000

## Liên quan
- [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor]]
- [[Radar — Lỗ hổng thực thi lệnh từ xa nghiêm trọng CVE-2026-128988 trong PHP]]
- [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor (chi tiết)]]