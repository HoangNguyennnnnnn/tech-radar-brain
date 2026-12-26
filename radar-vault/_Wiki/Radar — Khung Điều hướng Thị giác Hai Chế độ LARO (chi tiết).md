---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Khung Điều hướng Thị giác Hai Chế độ LARO — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Điều hướng bằng thị giác tới mục tiêu ảnh (Image-goal visual navigation) đòi hỏi sự dung hòa giữa phản hồi tức thời và lập kế hoạch tương lai. Các chính sách end-to-end thường thiếu bước kiểm tra hành động, trong khi các mô hình thế giới tạo ảnh (generative world models) lại có độ trễ quá cao do phải giải mã từng pixel. 
Khung **[[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO|LARO]] ([[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO|Look-Ahead]] and [[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO|Roll-Out]])** khắc phục nhược điểm này bằng cách vận hành trên một không gian ẩn (latent space) nén. Chế độ *[[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO|Look-Ahead]]* dự đoán các trạng thái tương lai để hướng dẫn lấy mẫu quỹ đạo; trong khi chế độ *Roll-Out* che ảnh mục tiêu và dự đoán đầu ra thị giác của tất cả ứng viên cùng lúc để xếp hạng. Sự kết hợp này giúp robot 4 chân né vật cản mượt mà, đạt tần số phản hồi 10 Hz ngay trên phần cứng tích hợp của robot mà không bị trễ.

---

## Nguồn (1)
- [[2026-12-18_radar_LARO_Look-Ahead_and_Roll-Out_w|LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation]] · [link](https://arxiv.org/abs/2612.26008) · 📅 Thu, 17 Dec 2026 00:00:00 -0500