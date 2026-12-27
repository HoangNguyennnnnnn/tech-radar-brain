---
type: note
aliases:
- GVX
- gVisor
- Linux Containers
- Unprivileged Process
- rungvx
- gvx-desktop
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-27'
---

# GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-08

## Điểm chính

- GVX là công cụ mã nguồn mở cho phép chạy các container Linux bên trong một tiến trình không có đặc quyền (unprivileged process) trên macOS, Windows, Linux và Android.
- Tận dụng kernel ứng dụng gVisor (Sentry) hoạt động hoàn toàn ở không gian người dùng (userspace).
- Hỗ trợ các chuẩn OCI container, Docker-in-Docker (dind), và cụm k3s cục bộ.
- Cung cấp giao diện dòng lệnh standalone (`rungvx`), thư viện nhúng bằng Go và giao diện [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|đồ họa]] [[Radar — Công cụ và Framework phát triển AI|GUI]] cho Mac/[[Radar — Hệ điều hành & Tương tác người dùng|Windows]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor (chi tiết)|GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor — chi tiết]]

## Nguồn (1)
- [[2026-12-08_radar_Show_HNGVX_-_Unprivileged_Linu|Show HN:GVX - Unprivileged Linux Containers via gVisor (macOS, Windows, Android)]] · [link](https://github.com/gfire-sigs/gvx) · 📅 Sat, 05 Dec 2026 15:20:15 +0000

## Liên quan
- [[Radar — Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE]]