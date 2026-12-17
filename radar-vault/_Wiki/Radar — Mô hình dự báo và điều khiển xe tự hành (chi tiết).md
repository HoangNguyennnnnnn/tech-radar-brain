---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-17
status: draft
source_count: 4
---

# Mô hình dự báo và điều khiển xe tự hành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình dự báo và điều khiển xe tự hành]] · 4 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Nghiên cứu xe tự hành và robot di chuyển tập trung giải quyết các bài toán điều khiển chính xác trongKhông không gian hẹp và mô phỏng chính xác sai số cảm biến. Khung đỗ xe ParkFlow sử dụng phương pháp Rectified Flow dựa trên phương trình vi phân thông thường (ODE) để mô hình hóa phân phối điều khiển. ParkFlow giải quyết triệt để yếu điểm của các mô hình sinh (generative) thông thường là tạo ra các lệnh điều khiển continuous bị rung giật hoặc thay đổi số (gear transition) thiếu ổn định trong không gian hẹp.

Trong mảng mô phỏng hạ tầng, nghiên cứu phát hành bộ mã nguồn mở Perception Error Models (PEMs) giúp mô hình hóa thống kê xác suất phát hiện vật thể, độ tin cậy và sai số vị trí/góc quay của 3 dòng cảm biến LiDAR thực tế mà không cần chạy lại toàn bộ tiến trình dựng hình tốn kém. Trong khi đó, NavDATA giải bài toán học lái xe từ video bằng cách dựng lại hình học không gian và dự báo chuyển động chướng ngại vật từ 31,41 giờ video RGB tĩnh trên mạng, tổng hợp nên 1,376 triệu quỹ đạo chuyển động đáp ứng động học phần cứng cho cả xe tự hành Nova Carter và robot bốn chân Unitree Go2.

---

## Nguồn (4)
- [[2026-12-17_radar_ParkFlow_Stabilization-Aware_F|ParkFlow: Stabilization-Aware Flow Matching for End-to-End Autonomous Parking]] · [link](https://arxiv.org/abs/2612.23959) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Open_Perception_Error_Models_f|Open Perception Error Models for Connected and Autonomous Driving]] · [link](https://arxiv.org/abs/2612.23484) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Observation-Driven_Overtaking_|Observation-Driven Overtaking in Autonomous Racing Using Engagement Zones]] · [link](https://arxiv.org/abs/2612.23337) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_NavDATA_Dynamic-Aware_Trajecto|NavDATA: Dynamic-Aware Trajectory Augmentation from Action-Free RGB Videos for Navigation Learning]] · [link](https://arxiv.org/abs/2612.24029) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
