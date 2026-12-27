---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- StateWAM
- RoT-WAM
- RoboKata
- WorldTruth
- SMWM
updated: '2026-12-27'
status: draft
source_count: 6
---

# Khung thế giới và mô hình hành động thế giới trong robot

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Khung đánh giá WorldTruth thiết lập 506 kịch bản lỗi nhằm kiểm tra tính trung thực của mô hình thế giới (World Models), khắc phục hiện tượng mô phỏng sai hành động thất bại thành thành công.
- StateWAM duy trì trạng thái thế giới 3D lâu dài thông qua lưới voxel và cơ chế gợi nhớ trạng thái lịch sử, giúp tăng tỷ lệ thành công trên tác vụ chuỗi dài lên 68.5%.
- RoT-WAM kết hợp dự đoán chuyển giao không gian trực tiếp vào cơ chế chú ý của agent, giúp cải thiện hiệu suất từ 4.3 đến 5.4 điểm trên các benchmark LIBERO-Plus và RoboTwin 2.0.
- RoboKata giới thiệu cơ chế Demo Cross-Attention giúp hành động của robot bám sát chuyển động mẫu thay vì chỉ quan sát hình ảnh tĩnh.
- Mô hình SMWM (Sensorimotor World Model) áp dụng ràng buộc động học ngược (inverse dynamics) giúp ngăn chặn hiện tượng suy biến biểu diễn khi huấn luyện end-to-end.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung thế giới và mô hình hành động thế giới trong robot (chi tiết)|Khung thế giới và mô hình hành động thế giới trong robot — chi tiết]]

## Nguồn (6)
- [[2026-12-09_radar_WorldTruth_Benchmarking_Failur|WorldTruth: Benchmarking Failure Fidelity in Robotic World Models]] · [link](https://arxiv.org/abs/2612.11851) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Watching_the_Demo_or_Ignoring_|Watching the Demo, or Ignoring It? Demonstration-Faithful In-Context Imitation for World Action Models]] · [link](https://arxiv.org/abs/2612.11911) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_StateWAM_Persistent_World_Stat|StateWAM: Persistent World State for World Action Models]] · [link](https://arxiv.org/abs/2612.11841) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RoT-WAM_Refinement_of_Transiti|RoT-WAM: Refinement of Transitions for World-Action Models]] · [link](https://arxiv.org/abs/2612.11791) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Scaling_Quadruped_World_Models|Scaling Quadruped World Models: A 120-Million-Parameter Predictive Model of the Unitree Go2]] · [link](https://arxiv.org/abs/2612.11790) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Sensorimotor_World_Models_Perc|Sensorimotor World Models: Perception for Action via Inverse Dynamics]] · [link](https://arxiv.org/abs/2606.20104) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phát triển và tối ưu hóa World Model cho Robot và Video]]
- [[Radar — Robot Manipulation & World Models]]
- [[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot]]
- [[Radar — World model — video dài hạn, 3D thời gian thực, lập kế hoạch, xã hội ảo]]
- [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot]]
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]