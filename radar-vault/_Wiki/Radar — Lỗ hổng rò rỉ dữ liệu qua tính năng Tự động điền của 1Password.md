---
aliases:
- 1Password
- Autofill
- Rò rỉ dữ liệu
- Browser Extension
- Oren Yomtov
- Security Leak
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-18'
---

# Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Các trang web độc hại có thể đo chiều cao menu tự động điền (autofill menu) ẩn của tiện ích 1Password để đoán từng ký tự và trích xuất dữ liệu cá nhân ngầm. · 🗓 2026-12-18
- Thông tin bị rò rỉ bao gồm họ tên, địa chỉ email và 4 số đầu/cuối của tất cả các thẻ tín dụng lưu trong két (vault) khi kho dữ liệu ở trạng thái mở khóa. · 🗓 2026-12-18

## Điểm chính

- Nghiên cứu bảo mật từ Oren Yomtov phát hiện tiện ích [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|1Password]] rò rỉ thông tin cá nhân cho bất kỳ trang web nào người dùng truy cập.
- Cuộc tấn công diễn ra ngầm trong nền, không cần người dùng click hay tương tác với menu tự động điền.
- Trang web độc hại ghi từng ký tự đoán vào ô nhập liệu ẩn và đo phản ứng thay đổi chiều cao menu của [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|1Password]] để dò tìm dữ liệu.
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|1Password]] đã phát hành các bản vá 8.12.48.25 và 8.12.50.20 để khắc phục rò rỉ số thẻ và họ tên, nhưng email vẫn có nguy cơ rò rỉ ở cài đặt mặc định.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password (chi tiết)|Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_1Password_autofill_leaked_name|1Password autofill leaked name, email and partial card numbers]] · [link](https://www.terra.security/blog/1leak-1password-autofill-leak) · 📅 Thu, 17 Dec 2026 17:43:42 +0000

## Liên quan
- [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản]]