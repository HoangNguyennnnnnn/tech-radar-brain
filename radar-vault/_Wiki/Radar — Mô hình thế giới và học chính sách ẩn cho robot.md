---
type: note
aliases:
- Cosmos-Latent-Policy
- KeyTree
- Robotic Reward-R1
- TP-WM
- Deletion Tuning
- JEPA
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-12-27'
---

# Mô hình thế giới và học chính sách ẩn cho robot

> 📈 Xu hướng · 5 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Cosmos-Latent-Policy tận dụng trạng thái ẩn của mô hình sinh video Cosmos3-Nano để huấn luyện chính sách hành động mà không cần tạo video tốn tốn kém.
- KeyTree tăng tốc huấn luyện RL cho mô hình thế giới autoregressive lên tới 9.0 lần nhờ cấu trúc cây tiền tố nhận biết vật lý.
- Robotic Reward-R1 ứng dụng suy luận Chain-of-Thought và GRPO để làm mô hình thưởng dạng video-ngôn ngữ, đạt độ chính xác 87.5–93.8% trên tác vụ chưa từng gặp.
- Trajectory Prior World Model (TP-WM) cho phép lập kế hoạch tầm xa bằng cách dự đoán mục tiêu phụ ngắn hạn.
- Deletion Tuning giúp thắt chặt thích ứng cho mô hình thế giới JEPA 4B bằng cách xóa dưới 1% trọng số MLP, giảm 5.5 lần hiện tượng [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] tri thức cũ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình thế giới và học chính sách ẩn cho robot (chi tiết)|Mô hình thế giới và học chính sách ẩn cho robot — chi tiết]]

## Nguồn (5)
- [[2026-12-17_radar_Cosmos-Latent-Policy_Video_Fou|Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space]] · [link](https://arxiv.org/abs/2612.23913) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_KeyTree_Efficient_RL_Post-Trai|KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees]] · [link](https://arxiv.org/abs/2612.19717) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Robotic_Reward-R1_RL-Based_Rew|Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy]] · [link](https://arxiv.org/abs/2612.19314) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Planning_Far_by_Imagining_Near|Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models]] · [link](https://arxiv.org/abs/2612.20149) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Deletion_Tuning_for_JEPA_World|Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control]] · [link](https://arxiv.org/abs/2612.20225) · 📅 Tue, 15 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phát triển và tối ưu hóa World Model cho Robot và Video]]
- [[Radar — Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu]]
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real]]
- [[Radar — Mô hình thế giới trong dự đoán động lực học robot]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]