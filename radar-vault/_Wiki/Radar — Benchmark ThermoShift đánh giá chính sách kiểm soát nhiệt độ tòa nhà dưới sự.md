---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["ThermoShift", "Building Control", "Policy Evaluation", "Distribution Shift", "Gradient Boosting", "Importance-Weighted Estimation"]
updated: 2026-12-23
status: draft
source_count: 1
---

# Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- ThermoShift là bộ benchmark tổng hợp kết hợp quỹ đạo làm mát tòa nhà theo giờ với xác suất hành động được ghi lại và kết quả một bước tương ứng cho 3 mức làm mát.
- Cung cấp môi trường kiểm thử chính xác (Oracle) cho việc đánh giá chính sách tại các trạng thái mà hệ thống ghi log đã truy cập.
- Mô hình Gradient Boosting đạt độ sai lệch nhiệt độ tuyệt đối trung bình (MAE) 0,271°C ở bài kiểm tra thông thường, nhưng tăng lên 1,766°C khi gặp sự lệch cảm biến (sensor shift).
- Mô hình Ridge Regression thể hiện khả năng chống chịu đợt nắng nóng (heatwave) tốt hơn Gradient Boosting với MAE 0,355°C so với 0,619°C.
- Sai số ước tính IPS trung bình tuyệt đối lần lượt là 0,0021; 0,0280 và 0,0122 đơn vị phần thưởng trên các bài kiểm tra thông thường, nắng nóng và cảm biến.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự (chi tiết)|Benchmark ThermoShift đánh giá chính sách kiểm soát nhiệt độ tòa nhà dưới sự — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_ThermoShift_Cooling_Prediction|ThermoShift: Cooling Prediction and One-Step Policy Evaluation under Distribution Shift]] · [link](https://arxiv.org/abs/2612.31877) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
