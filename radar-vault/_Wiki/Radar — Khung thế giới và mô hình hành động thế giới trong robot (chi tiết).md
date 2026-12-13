---
type: note
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-13'
---

# Khung thế giới và mô hình hành động thế giới trong robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung thế giới và mô hình hành động thế giới trong robot]] · 6 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Các mô hình thế giới và mô hình hành động thế giới ([[World-Action Models|WAM]]) đang phát triển mạnh mẽ nhằm giúp robot dự đoán tương lai và lập kế hoạch chính xác hơn. Benchmark *WorldTruth* giải quyết hạn chế lớn hiện nay: mô hình thế giới thường "ảo tưởng" ra kết quả thành công ngay cả khi robot thao tác thất bại, thông qua 506 mẫu kịch bản phân loại lỗi chi tiết từ tiếp cận, gắp nắm đến phối hợp hai tay.

Về mặt kiến trúc, *StateWAM* giải quyết thách thức quan sát một phần bằng cách nâng các đặc trưng thị giác lên lưới 3D voxel liên tục và lưu trữ các ảnh chụp trạng thái lịch sử, giúp tăng tỷ lệ thành công trong các tác vụ dài hạn lên 42.5 điểm phần trăm so với X-WAM. *RoT-WAM* cải tiến bằng cách gắn kết trạng thái chuyển giao ngay trong từng lớp chú ý của mô hình thay vì tách rời việc dự đoán video. Trong khi đó, *RoboKata* giúp robot học bắt chước theo mẫu (in-context imitation) chính xác hơn nhờ cơ chế chú ý chéo đến video mẫu và định vị tương lai. Ở quy mô phần cứng, nghiên cứu trên robot Unitree Go2 cho thấy việc mở rộng mô hình thế giới lên 120 triệu tham số giúp dự báo chính xác trạng thái động học 30 kênh trong môi trường thực tế.

---

## Nguồn (6)
- [[2026-12-09_radar_WorldTruth_Benchmarking_Failur|WorldTruth: Benchmarking Failure Fidelity in Robotic World Models]] · [link](https://arxiv.org/abs/2612.11851) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Watching_the_Demo_or_Ignoring_|Watching the Demo, or Ignoring It? Demonstration-Faithful In-Context Imitation for World Action Models]] · [link](https://arxiv.org/abs/2612.11911) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_StateWAM_Persistent_World_Stat|StateWAM: Persistent World State for World Action Models]] · [link](https://arxiv.org/abs/2612.11841) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RoT-WAM_Refinement_of_Transiti|RoT-WAM: Refinement of Transitions for World-Action Models]] · [link](https://arxiv.org/abs/2612.11791) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Scaling_Quadruped_World_Models|Scaling Quadruped World Models: A 120-Million-Parameter Predictive Model of the Unitree Go2]] · [link](https://arxiv.org/abs/2612.11790) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Sensorimotor_World_Models_Perc|Sensorimotor World Models: Perception for Action via Inverse Dynamics]] · [link](https://arxiv.org/abs/2606.20104) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]
- [[Radar — Mô hình thế giới trong dự đoán động lực học robot]]