---
type: note
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-17'
---

# Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản]] · 1 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Nhà mạng viễn thông Nhật Bản [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản|KDDI]] đã chính thức thừa nhận một sự cố bảo mật nghiêm trọng liên quan đến hệ thống dịch vụ email do hãng quản lý cho chính mình và các ISP đối tác. Vụ việc có thể đã làm rò rỉ thông tin của tối đa 14,2 triệu tài khoản người dùng.

Theo báo cáo của [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản|KDDI]], hệ thống phát hiện truy cập trái phép vào ngày 17/6. Kết quả điều tra cho thấy kẻ tấn công đã khai thác một lỗ hổng bảo mật trong phần mềm của bên thứ ba tích hợp trên hệ thống email. [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản|KDDI]] không công bố chi tiết về [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] này cũng như lý do tại sao phần mềm chưa được vá lỗi vẫn được vận hành. Dù vậy, hãng đã kịp thời ngăn chặn đợt tấn công ngay trong ngày phát hiện và tiến hành tăng cường các biện pháp phòng thủ.

Mối lo ngại lớn nhất hiện nay là việc rò rỉ 14,2 triệu địa chỉ email và mật khẩu. May mắn là các mật khẩu này đã được băm và mã hóa từ trước, giúp giảm thiểu nguy cơ bị bẻ khóa trực tiếp. Tuy nhiên, người dùng vẫn được cảnh báo về nguy cơ bị tấn công giả mạo (phishing) và đánh cắp danh tính. Một số dữ liệu bị rò rỉ thuộc về các tài khoản đã ngừng hoạt động hoặc đã bị hủy, khiến việc liên lạc để cảnh báo nạn nhân gặp nhiều khó khăn. Ngoài [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản|KDDI]], các ISP Nhật Bản khác sử dụng chung nền tảng bị hack này bao gồm STNet, JCOM và Chubu Telecommunications Co. cũng bị ảnh hưởng.

---

## Nguồn (1)
- [[2026-06-24_radar_You_have_got_to_be_KDDI-ng_Jap|You have got to be KDDI-ng – Japanese telco exposes 14.2 million managed email credentials]] · [link](https://www.theregister.com/cyber-crime/2026/06/24/you-have-got-to-be-kddi-ng-japanese-telco-exposes-142-million-managed-email-credentials/5260555) · 📅 Wed, 24 Jun 2026 06:56:48 +0200

## Liên quan
- [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis]]
- [[Radar — An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu]]
- [[Radar — Thị trường Bán dẫn, Hạ tầng Phần cứng & Tản nhiệt AI]]