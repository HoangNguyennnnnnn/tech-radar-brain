---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-17'
status: draft
source_count: 2
---

# Định vị xe tự hành và mô phỏng lái xe — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Định vị xe tự hành và mô phỏng lái xe]] · 2 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Tăng cường độ chính xác định vị và hiệu suất tính toán cho các hệ thống xe tự lái:
- WOLF (Monocular Visual-Wheel Odometry): Các cảm biến mã hóa vòng quay bánh xe thường chỉ đo được chuyển động tịnh tiến tiến và góc quay yaw (không gian SE(2)), dẫn đến sai số tích lũy chiều cao (roll/pitch) khi địa hình thay đổi. WOLF sử dụng một mô hình nền tảng ước lượng độ sâu để xây dựng trường vectơ pháp tuyến mặt đường dọc theo quỹ đạo, từ đó nâng chuyển động bánh xe lên không gian SE(3). WOLF đạt độ chính xác tịnh tiến cao nhất trên các tập dữ liệu đô thị phức tạp.
- Speculative Rendering: Các mô hình mô phỏng lái xe sinh dạng sinh (generative driving simulators) thường bị nghẽn do phụ thuộc tuần tự: mô phỏng chờ xe phát lệnh tư thế mới, trong khi xe chờ render ảnh mới để lập kế hoạch. Speculative Rendering cho phép render trước các trạng thái mô phỏng tương lai song song với quá trình tính toán của planner, kết hợp với một verifier để xác nhận độ lệch. Nếu độ lệch nằm trong ngưỡng, dữ liệu render được sử dụng ngay, giúp tăng tốc vượt bậc quá trình hậu huấn luyện GRPO.

---

## Nguồn (2)
- [[2026-12-10_radar_WOLF_Monocular_Visual-Wheel_Od|WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation]] · [link](https://arxiv.org/abs/2612.14306) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Scalable_Rollout_Generation_fo|Scalable Rollout Generation for Generative Driving Simulators]] · [link](https://arxiv.org/abs/2612.13933) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình dự báo và điều khiển xe tự hành]]