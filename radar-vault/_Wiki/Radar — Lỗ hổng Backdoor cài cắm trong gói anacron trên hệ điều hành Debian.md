---
type: note
aliases:
- Debian
- Anacron
- Backdoor
- Security Audit
- SHA256 Payload
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-29'
---

# Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-25

## Vấn đề

- Phát hiện lỗ hổng backdoor nghiêm trọng ẩn trong mã nguồn upstream của gói anacron trên [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] Debian (ảnh hưởng từ bản 2.3-46 đến 2.3-53) tồn tại từ tháng 12/2025. · 🗓 2026-12-25
- Kẻ tấn công cố tình ngụy trang mã độc dưới dạng một tính năng sửa lỗi kiểm tra hash file, cho phép thực thi một đoạn payload 4KB tùy chỉnh với quyền quản trị cao nhất (root). · 🗓 2026-12-25

## Điểm chính

- Đội ngũ kiểm toán an ninh của Google phát hiện mã độc chèn ngầm trong tệp `readtab.c` của hệ thống anacron thuộc Debian.
- Đoạn [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] được cài cắm thông qua một bản commit sửa lỗi công khai do chính thủ phạm báo cáo trước đó.
- Khi được kích hoạt bằng mã SHA256 tương thích, hệ thống sẽ thực thi mã độc dưới quyền root mà không để lại cảnh báo.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian (chi tiết)|Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian — chi tiết]]

## Nguồn (1)
- [[2026-12-25_radar_Backdoor_in_upstream_anacron_s|Backdoor in upstream anacron since Dec 2025]] · [link](https://www.openwall.com/lists/oss-security/2026/12/24/12) · 📅 Thu, 24 Dec 2026 19:48:05 +0000

## Liên quan
- [[Radar — Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng]]