---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Discrete Diffusion
- DiffusionPOND
- CHARM
- Hilbert Order
- Inpainting
- Generative AI
updated: '2026-12-22'
status: draft
source_count: 4
---

# Mô hình Sinh Ảnh/Video Dựa trên Diffusion & Autoregressive

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- IRD đưa cơ chế tự điều kiện hóa (self-conditioning) vào Discrete Diffusion, đạt chỉ số FID 1,17 trên ImageNet 256x256.
- DiffusionPOND áp dụng học tăng cường trực tuyến (online RL) trên mô hình sinh ít bước (few-step), giúp nâng cao chất lượng video Wan2.1 và MiniMax-H3.
- Mô hình tự hồi quy CHARM sử dụng đường mòn Hilbert (Hilbert order) để tối ưu tính cục bộ không gian, giảm độ phức tạp chú ý xuống $\mathcal{O}(n^2\log n)$.
- Stable Diffusion 2 tinh chỉnh U-Net trên 433 ảnh cảnh quan đạt khả năng sửa đổi sân vườn theo mặt nạ (inpainting) với PSNR vùng ngoài edit đạt 56,3 dB.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive (chi tiết)|Mô hình Sinh Ảnh/Video Dựa trên Diffusion & Autoregressive — chi tiết]]

## Nguồn (4)
- [[2026-12-04_radar_Harnessing_Intact_Semantic_Rep|Harnessing Intact Semantic Representation for Discrete Visual Generation]] · [link](https://arxiv.org/abs/2612.03282) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Domain-Adapted_Stable_Diffusio|Domain-Adapted Stable Diffusion for Mask-Guided Residential Landscape Inpainting: A Small-Data Case Study]] · [link](https://arxiv.org/abs/2612.03083) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DiffusionPOND_Scalable_and_Onl|DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models]] · [link](https://arxiv.org/abs/2612.03900) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CHARM_Compressible_Hilbert_Ord|CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation]] · [link](https://arxiv.org/abs/2612.03308) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)]]
- [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling]]
- [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng]]
- [[Radar — Nhận diện Ảnh Sinh bởi AI (chi tiết)]]
- [[Radar — Nhận diện Ảnh Sinh bởi AI]]