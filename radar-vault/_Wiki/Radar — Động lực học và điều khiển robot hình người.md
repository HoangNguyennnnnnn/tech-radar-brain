---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- PaiByTwo
- XRetarget
- Super Visual Mimic
- $\Sigma_0$
- SMASH
- PRED
- Human Meta-Human Humanoid
updated: '2026-12-17'
status: draft
source_count: 7
---

# Động lực học và điều khiển robot hình người

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- Robot hình người SMASH (Đại học Hồng Kông & Kinetix) đánh bóng bàn thành công ngoài trời chỉ dựa trên camera gắn sẵn trên thân (onboard camera).
- Khung Super Visual Mimic huấn luyện chính sách điều khiển thị giác đa năng cho robot vượt địa hình phức tạp chỉ mất 7 giờ trên 1 GPU đơn lẻ.
- Pipeline PaiByTwo tự động chuyển đổi file lắp ráp CAD cơ khí thành chính sách bước đi tự chủ (PPO) qua môi trường MuJoCo MJX trong 10,4 phút.
- Khung $\Sigma_0$ giải quyết bài toán thao tác toàn thân (loco-manipulation) bằng cách tách biệt và kết hợp học hỏi từ video góc nhìn người (egocentric video).
- Thuật toán PRED tận dụng cảm biến bản thể (proprioception) lọc nhiễu chuyển động bản thân, giảm 6 lần tỷ lệ nhận diện nhầm vật thể di chuyển trên robot thật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Động lực học và điều khiển robot hình người (chi tiết)|Động lực học và điều khiển robot hình người — chi tiết]]

## Nguồn (7)
- [[2026-12-17_radar_Learning_to_Walk_from_CAD_PPO-|Learning to Walk from CAD: PPO-Based Locomotion Control for the PaiByTwo Biped]] · [link](https://arxiv.org/abs/2612.23809) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_XRetarget_Cross-Robot_Humanoid|XRetarget: Cross-Robot Humanoid Motion Retargeting via Transfer of Link Orientations and Foot-Contact Timing]] · [link](https://arxiv.org/abs/2612.23821) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Super_Visual_Mimic_Learning_Pe|Super Visual Mimic: Learning Perceptive Humanoid Control in Hours]] · [link](https://arxiv.org/abs/2612.23596) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Sigma_0_From_Human_Interaction|$\Sigma_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.23701) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Ping-Pong_Robot_Is_a_Breakthro|Ping-Pong Robot Is a Breakthrough for Humanoids]] · [link](https://spectrum.ieee.org/ping-pong-humanoid-robot) · 📅 Wed, 16 Dec 2026 15:00:02 +0000
- [[2026-12-17_radar_PRED_Proprioception-Aware_Even|PRED: Proprioception-Aware Event-Stream Decomposition for Independently Moving Objects Segmentation and Forecasting on Humanoids]] · [link](https://arxiv.org/abs/2612.23708) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Human_Meta-Human_Humanoid_One_|Human, Meta-Human, Humanoid: One Small Step Toward Scaling Whole-Body Dexterous Humanoid Data from Third-Person Videos]] · [link](https://arxiv.org/abs/2612.23185) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều khiển di chuyển robot bốn chân vượt địa hình]]
- [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot]]
- [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người]]