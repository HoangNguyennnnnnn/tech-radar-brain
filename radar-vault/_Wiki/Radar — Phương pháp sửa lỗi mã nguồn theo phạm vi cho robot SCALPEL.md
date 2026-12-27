---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SCALPEL
- Robot Code Policies
- LIBERO Benchmark
- Policy Patching
updated: '2026-12-27'
status: draft
source_count: 1
---

# Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- SCALPEL là vòng lặp sửa lỗi và đánh giá chính xác theo phạm vi cho các chính sách mã nguồn robot (Robot Code Policies).
- Phân tích trên môi trường mô phỏng LIBERO cho thấy 73,3% các lần sửa đổi mã trước đây làm thay đổi cả các hàm không bị lỗi, và 46,7% làm hỏng các trường hợp vốn đã chạy đúng.
- Quá trình xác minh chiếm tới 73,1% tổng thời gian tinh chỉnh chính sách robot.
- SCALPEL chỉ sửa đúng hàm gây ra lỗi, giới hạn bản vá trong điều kiện áp dụng vật lý rõ ràng và chỉ kiểm tra hàm được sửa đổi cùng 1/3 số trường hợp thành công trước đó.
- Giảm 12,0% đến 58,1% thời gian lặp lại tinh chỉnh và tăng tỷ lệ thành công của tác vụ lên tới 9,3 điểm phần trăm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL (chi tiết)|Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_SCALPEL_a_SCoped_Action-Level_|SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies]] · [link](https://arxiv.org/abs/2612.23648) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — CODE- Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy]]
- [[Radar — Suy luận đặc tả phần mềm ẩn bằng phương pháp Neuro-symbolic]]