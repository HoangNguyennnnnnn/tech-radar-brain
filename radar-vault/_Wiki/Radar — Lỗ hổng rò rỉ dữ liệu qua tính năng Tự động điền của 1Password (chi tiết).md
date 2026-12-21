---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Nhà nghiên cứu bảo mật [[Radar — Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password|Oren Yomtov]] đã công bố một phương thức tấn công mới nhắm vào tiện ích mở rộng trên trình duyệt của phần mềm quản lý mật khẩu 1Password. Mặc dù trình duyệt áp dụng cơ chế Shadow Root đóng để ngăn trang web đọc trực tiếp nội dung giao diện menu tự động điền (inline menu) của 1Password, kịch bản tấn công vẫn có thể đo được chiều cao thực tế của khung menu này.

Do 1Password áp dụng cơ chế lọc danh sách gợi ý theo thời gian thực khi người dùng gõ phím, trang web độc hại chỉ cần chèn ngầm các ký tự đoán vào ô nhập liệu của mình và đo xem chiều cao menu 1Password có thay đổi hay không. Bằng cách lặp lại quy trình thử-sai này với tốc độ cao trong nền, trang web có thể trích xuất thành công tên người dùng, địa chỉ email và 4 số đầu/cuối của toàn bộ thẻ thanh toán được lưu trong két dữ liệu (khi két đang mở khóa). 1Password đã phát hành bản cập nhật 8.12.48.25 (sửa lỗi rò rỉ thẻ) và 8.12.50.20 (sửa lỗi rò rỉ tên). Tuy nhiên, địa chỉ email vẫn có thể bị rò rỉ nếu người dùng không tắt thủ công tùy chọn "Show emails and usernames in [[Radar — Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password|autofill]] suggestions" trong cài đặt tiện ích.

---

## Nguồn (1)
- [[2026-12-18_radar_1Password_autofill_leaked_name|1Password autofill leaked name, email and partial card numbers]] · [link](https://www.terra.security/blog/1leak-1password-autofill-leak) · 📅 Thu, 17 Dec 2026 17:43:42 +0000