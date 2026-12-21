---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Tách rời trình liên kết động Unix khỏi thư viện C — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tách rời trình liên kết động Unix khỏi thư viện C]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Trình liên kết động (loader) trên các hệ điều hành [[Radar — Tách rời trình liên kết động Unix khỏi thư viện C|Unix]]-like từ trước đến nay luôn gắn kết chặt chẽ với thư viện C (libc), khiến việc đổi mới hoặc thay thế loader gặp rào cản lớn do gánh nặng bảo trì. Bài báo nghiên cứu chỉ ra rằng hai thành phần này hoàn toàn có thể tách rời thông qua một giao diện công khai nhỏ gọn. Trong giao diện này, loader chịu trách nhiệm nạp bộ nhớ, giải quyết ký hiệu và TLS, trong khi libc đảm nhận toàn bộ chức năng hệ thống còn lại.

Các tác giả đã tái cấu trúc ba thư viện C phổ biến là glibc, musl và FreeBSD libc theo giao diện mới mà vẫn vượt qua các bộ kiểm thử gốc và giữ nguyên ABI. Để minh chứng tính hiệu quả, nhóm nghiên cứu đã phát triển một loader độc lập hoàn chỉnh chạy được trên cả ba thư viện C và tích hợp tính năng phân tích toàn bộ chương trình lúc nạp để cải thiện an ninh luồng điều khiển (CFI) mà không cần chỉnh sửa libc.

---

## Nguồn (1)
- [[2026-12-17_radar_Decoupling_the_Unix_Dynamic_Li|Decoupling the Unix Dynamic Linker from the C Library]] · [link](https://arxiv.org/abs/2612.23815) · 📅 Wed, 16 Dec 2026 14:01:47 +0000