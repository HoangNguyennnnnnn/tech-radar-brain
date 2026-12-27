---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Dynamic Linker
- C Library
- Unix
- glibc
- Operating Systems
updated: '2026-12-27'
status: draft
source_count: 1
---

# Tách rời trình liên kết động Unix khỏi thư viện C

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- Nghiên cứu đề xuất phương pháp tách trình liên kết động (dynamic linker/loader) khỏi thư viện C (libc) trên hệ điều hành kiểu Unix.
- Định nghĩa một giao diện công khai nhỏ gọn: loader quản lý tải, liên kết và bộ nhớ cục bộ theo luồng (TLS); libc quản lý các phần còn lại.
- Tái cấu trúc thành công glibc, musl và FreeBSD libc mà không làm thay đổi ABI.
- Xây dựng một loader mới từ đầu có khả năng tương thích với cả 3 thư viện C kể trên.
- Hỗ trợ phân tích toàn bộ chương trình tại thời điểm tải (load-time) để tăng cường bảo vệ luồng điều khiển (control-flow protection).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tách rời trình liên kết động Unix khỏi thư viện C (chi tiết)|Tách rời trình liên kết động Unix khỏi thư viện C — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_Decoupling_the_Unix_Dynamic_Li|Decoupling the Unix Dynamic Linker from the C Library]] · [link](https://arxiv.org/abs/2612.23815) · 📅 Wed, 16 Dec 2026 14:01:47 +0000

## Liên quan
- [[Radar — Hệ thống biên dịch và tăng tốc thực thi mã nguồn]]