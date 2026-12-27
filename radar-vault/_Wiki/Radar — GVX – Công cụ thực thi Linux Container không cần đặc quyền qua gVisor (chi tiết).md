---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
---

# GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor]] · 1 nguồn · 🗓 2026-12-08

## Tổng hợp đầy đủ

Tác giả dự án [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor|GVX]] công bố giải pháp ảo hóa nhẹ cho phép khởi chạy các container [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] chuẩn OCI mà không đòi hỏi quyền root hay đặc quyền hệ thống cao cấp. [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor|GVX]] đạt được điều này nhờ chạy kernel Sentry của [[Radar — GVX – Công cụ thực thi Linux Container không cần đặc quyền qua gVisor|gVisor]] ngay trong môi trường userspace. Công cụ tương thích đa nền tảng gồm macOS, Windows, Linux và cả Android. Hệ thống hỗ trợ đầy đủ các kịch bản phức tạp như chạy Docker trong Docker (dind) hay khởi tạo cụm Kubernetes siêu nhẹ k3s cục bộ. Người dùng có thể thao tác thông qua bộ công cụ CLI `rungvx`, tích hợp mã nguồn thông qua thư viện Go, hoặc cài đặt ứng dụng GUI trên hệ điều hành desktop.

---

## Nguồn (1)
- [[2026-12-08_radar_Show_HNGVX_-_Unprivileged_Linu|Show HN:GVX - Unprivileged Linux Containers via gVisor (macOS, Windows, Android)]] · [link](https://github.com/gfire-sigs/gvx) · 📅 Sat, 05 Dec 2026 15:20:15 +0000

## Liên quan
- [[Radar — Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE]]