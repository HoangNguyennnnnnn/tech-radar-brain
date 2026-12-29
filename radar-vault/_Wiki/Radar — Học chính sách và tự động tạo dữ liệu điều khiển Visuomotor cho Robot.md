---
aliases:
- CodeMotion
- Ego-LAM
- MXI-RoboICL
- Canonical Pretraining
- Open-Ended Capability Expansion
- DAPR
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: '2026-12-27'
---

# Học chính sách và tự động tạo dữ liệu điều khiển Visuomotor cho Robot

> 📈 Xu hướng · 6 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- CodeMotion dùng LLM coding agent tự chia nhỏ nhiệm vụ và ghép nối chuyển động người để tạo dữ liệu huấn luyện robot không cần teleoperation.
- Ego-LAM căn chỉnh hành động tiềm ẩn từ video góc nhìn người (egocentric) vào từ vựng hành động thực thi của robot, cải thiện độ tái tạo tới 27 lần.
- MXI-RoboICL đạt điểm số 75.93 trên 34 nhiệm vụ RoboDojo one-shot nhờ kết hợp thông số hình học tư thế robot vào ngữ cảnh VLM.
- Pretraining quan sát chuẩn hóa (Canonical Observation) đưa tính biến đổi góc nhìn camera về khung xoay SO(3) chuẩn, đạt 78% thành công trên LIBERO-Goal ở góc nhìn chưa từng thấy.
- Khung DAPR suy luận mật độ vật thể thời gian thực từ lịch sử tương tác để điều chỉnh chính sách [[Radar — Robot hình người (Humanoid) và Loco-manipulation|loco-manipulation]] toàn thân cho robot hình người.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học chính sách và tự động tạo dữ liệu điều khiển Visuomotor cho Robot (chi tiết)|Học chính sách và tự động tạo dữ liệu điều khiển Visuomotor cho Robot — chi tiết]]

## Nguồn (6)
- [[2026-12-23_radar_MXI-RoboICL_Geometry-Aware_Emb|MXI-RoboICL: Geometry-Aware Embodied In-Context Learning]] · [link](https://arxiv.org/abs/2612.31854) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Ego-LAM_Learning_Action-Ground|Ego-LAM: Learning Action-Grounded Latent Actions from Egocentric Human Videos for Robot Manipulation]] · [link](https://arxiv.org/abs/2612.32128) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_CodeMotion_Agentic_Teleop-Free|CodeMotion: Agentic, Teleop-Free Humanoid Loco-Manipulation Data Generation with Human Motion Priors]] · [link](https://arxiv.org/abs/2612.32134) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Canonical_Observation_Pretrain|Canonical Observation Pretraining for Visuomotor Control]] · [link](https://arxiv.org/abs/2612.31736) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Open-Ended_Capability_Expansio|Open-Ended Capability Expansion for Robots with General-Purpose Agents]] · [link](https://arxiv.org/abs/2612.40243) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Density-Aware_Policy_Adaptatio|Density-Aware Policy Adaptation for Reference-Guided Whole-Body Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.32859) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot Learning & Generalist Policies]]
- [[Radar — Tương tác người - robot và giám sát thực thi mã điều khiển]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]