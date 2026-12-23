---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-23
---

# Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Bộ dữ liệu vận hành tòa nhà kết nối các quan sát không hoàn hảo với các hành động làm thay đổi nhiệt độ tiếp theo. Sự phụ thuộc này gây khó khăn lớn cho việc dự đoán điều kiện thay đổi và đánh giá các hành động thay thế. Bộ benchmark **[[Radar — Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự|ThermoShift]]** giải quyết thách thức này bằng cách xây dựng một mô hình điện trở - điện dung (RC model) cung cấp chuyển trạng thái chính xác, kết hợp kịch bản thời tiết và cảm biến riêng biệt để tạo ra sự lệch phân phối (distribution shift) giữa các nhóm tòa nhà.

Tập dữ liệu thử nghiệm bao gồm 30 bộ dữ liệu với 1 triệu quyết định mỗi bộ, trải dài trên 5 seed, 3 mức độ khám phá và 2 chế độ ghi log. Thử nghiệm đánh giá cho thấy sự đánh đổi giữa các thuật toán: Gradient Boosting đạt độ chính xác rất cao ở điều kiện tiêu chuẩn nhưng nhạy cảm với lỗi cảm biến, trong khi Ridge Regression duy trì độ ổn định cao hơn trong kịch bản thời tiết cực đoan (nắng nóng). Bộ benchmark cung cấp cơ sở quan trọng để đánh giá các thuật toán học tăng cường offline trong điều khiển môi trường thực tế.

---

## Nguồn (1)
- [[2026-12-23_radar_ThermoShift_Cooling_Prediction|ThermoShift: Cooling Prediction and One-Step Policy Evaluation under Distribution Shift]] · [link](https://arxiv.org/abs/2612.31877) · 📅 Tue, 22 Dec 2026 00:00:00 -0500