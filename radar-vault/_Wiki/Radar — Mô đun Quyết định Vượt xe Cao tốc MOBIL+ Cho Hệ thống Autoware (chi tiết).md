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

# Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Việc quyết định vượt xe trên cao tốc đa làn đòi hỏi xe tự hành phải đánh giá liên tục chuỗi hành động: khi nào nên chuyển làn, có nên tiếp tục vượt khi khoảng cách tốc độ thu hẹp, và khi nào nhập lại làn cũ. Các phương pháp FSM (máy trạng thái) thường quá cứng nhắc, trong khi mô hình MOBIL tiêu chuẩn chỉ đánh giá từng chuyển làn đơn lẻ mà thiếu góc nhìn tổng thể chuỗi thao tác. 
Nghiên cứu giới thiệu mô đun **[[Radar — Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware|Highway Overtaking]] Module** trang bị thuật toán **[[Radar — Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware|MOBIL+]]** cho mã nguồn mở [[Radar — Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware|Autoware]]. [[Radar — Mô đun Quyết định Vượt xe Cao tốc MOBIL+ Cho Hệ thống Autoware|MOBIL+]] bổ sung các điều kiện biên thông minh như duy trì mục tiêu vượt, tính toán độ chênh lệch tốc độ và xử lý tình huống xe bị vượt đột ngột tăng tốc. Thử nghiệm thực tế trên đường cao tốc công cộng chứng minh xe tự hành chạy Autoware có thể tự tin tăng tốc vượt xe tải lớn một cách mượt mà và an toàn tuyệt đối.

---

## Nguồn (1)
- [[2026-12-18_radar_Overtaking_at_Highway_Speed_A_|Overtaking at Highway Speed: A Maneuver-Aware Decision Layer for Autoware]] · [link](https://arxiv.org/abs/2612.26305) · 📅 Thu, 17 Dec 2026 00:00:00 -0500