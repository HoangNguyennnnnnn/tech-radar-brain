---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- FlowGuide
- CARLA
- CROSS 2
- Multi-Session Mapping
- Optical Flow
- Robot Relocalization
- H2MTP
updated: '2026-12-21'
status: draft
source_count: 3
---

# Mô hình AI Tự lái và Lập bản đồ Xe tự hành

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- FlowGuide là mô hình tự lái end-to-end từ camera đơn đầu tiên biết dự đoán dòng quang học (optical flow) tương lai để điều hướng sự chú ý và cảnh báo nguy cơ.
- FlowGuide giúp giảm 57% số vụ va chạm với vật thể chuyển động và 63% va chạm với người đi xe đạp trong môi trường mô phỏng CARLA.
- Hệ thống CROSS 2 sử dụng mô hình nền tảng hình học VGGT-X giúp robot định vị lại và lập bản đồ đa phiên ổn định trong điều kiện ánh sáng thay đổi cực đoan.
- Mô hình H2MTP ứng dụng không gian Hyperbolic bậc thang để dự báo quỹ đạo di chuyển đô thị từ vết GPS thưa thớt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình AI Tự lái và Lập bản đồ Xe tự hành (chi tiết)|Mô hình AI Tự lái và Lập bản đồ Xe tự hành — chi tiết]]

## Nguồn (3)
- [[2026-12-17_radar_H2MTP_Hierarchical_Hyperbolic_|H2MTP: Hierarchical Hyperbolic Learning with Predictive Route Contrast for Trajectory Prediction]] · [link](https://arxiv.org/abs/2612.23073) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_FlowGuide_Future_Motion-Aware_|FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving]] · [link](https://arxiv.org/abs/2612.27577) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CROSS_2_Multi-Session_Mapping_|CROSS 2: Multi-Session Mapping with Change-Robust Relocalization]] · [link](https://arxiv.org/abs/2612.23926) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Autonomous Driving & Navigation]]
- [[Radar — Xe tự hành và Mô phỏng Giao thông thông minh]]
- [[Radar — Mô hình dự báo và điều khiển xe tự hành]]
- [[Radar — Giả lập môi trường và đánh giá an toàn xe tự hành]]