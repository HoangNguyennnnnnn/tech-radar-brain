---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-18
---

# Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Một [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|môi trường mô phỏng]] chỉ nhìn giống thực tế là chưa đủ, nó phải phục vụ được chu trình "[[Radar — Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot|Real-to-Sim]] cho Sim-to-Real" — nghĩa là dùng dữ liệu thực tế để tạo [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|môi trường mô phỏng]] chuẩn xác, từ đó huấn luyện robot rồi đưa trở lại phần cứng. **[[Radar — Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot|Narcissus]]** là một khung công nghệ mở thực hiện trọn vẹn chu trình này. 
[[Radar — Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot|Narcissus]] tự động trích xuất các thuộc tính vật lý từ video và nhật ký phần cứng, mô phỏng mượt mà cả vật thể cứng lẫn vật thể mềm phức tạp. Mô hình đánh giá thị giác-ngôn ngữ gần như không thể phân biệt được ảnh dựng từ Narcissus và ảnh thực tế. Nhờ môi trường mô phỏng này, các agent lập trình có thể tự phát hiện lỗi sai và điều chỉnh chính sách điều khiển trong mô phỏng, giúp robot bimanual (hai tay) thực hiện các tác vụ lắp ráp phức tạp ngoài đời thực mà không cần thêm bất kỳ lượt cập nhật trọng số nào.

---

## Nguồn (1)
- [[2026-12-18_radar_Narcissus_Any-Video_Any-Robot_|Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution]] · [link](https://arxiv.org/abs/2612.26114) · 📅 Thu, 17 Dec 2026 00:00:00 -0500