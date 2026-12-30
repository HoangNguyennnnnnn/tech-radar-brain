---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- MoEAD
- AnchorGrad
- Tự lái end-to-end
- Mixture-of-Experts
- NAVSIM
- Diffusion Driving
updated: '2026-12-30'
status: draft
source_count: 1
---

# Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Đề xuất MoEAD, khung Mixture-of-Experts (MoE) cho tự lái end-to-end với chỉ 12,56 triệu tham số huấn luyện trên backbone ResNet-34 đóng nát.
- Kết hợp nền tảng diffusion dùng chung với 4 chuyên gia (experts) theo hành vi, định tuyến Top-2 để tạo đa dạng quỹ đạo trong 2 bước khử nhiễu.
- Giới thiệu AnchorGrad, giải pháp phối hợp độ dốc bất đối xứng giúp giải quyết xung đột hướng và mất cân bằng độ dốc giữa các nhánh expert.
- Đạt điểm số Predictive Driver Model Score 89,98 (đỉnh 90,04) trên 12.146 cảnh thử nghiệm của NAVSIM mà không cần RL online.
- Đạt tốc độ 39,2 FPS (FP32 thô) và 110,4 FPS (FP32 CUDA Graph) trên GPU NVIDIA RTX PRO 6000, tiêu tốn chỉ 322 MB VRAM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán (chi tiết)|Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_MoEAD_Efficient_Heterogeneous_|MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving]] · [link](https://arxiv.org/abs/2612.43201) · 📅 Tue, 29 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control)]]
- [[Radar — Định vị 3D tầm xa trong game bằng bộ nhớ toàn cục AnchorNav (chi tiết)]]
- [[Radar — Định vị 3D tầm xa trong game bằng bộ nhớ toàn cục AnchorNav]]