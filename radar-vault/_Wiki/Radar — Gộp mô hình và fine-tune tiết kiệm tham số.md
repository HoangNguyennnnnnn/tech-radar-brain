---
type: note
aliases:
- model merging
- LoRA
- PEFT
- fine-tune trực giao
- học liên tục
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Gộp mô hình và fine-tune tiết kiệm tham số

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Gộp mô hình: dự đoán nhiễu giao thoa trước khi gộp [[2026-11-21_radar_Watch_Where_You_Linearize_Pred|nguồn]]; trọng số nhiệm vụ nhận biết phục hồi cho gộp quy mô lớn [[2026-11-27_radar_Large-scale_Model_Merging_via_|nguồn]]; tái nhóm ngẫu nhiên giữa các lớp [[2026-11-27_radar_Change_Partners_at_Every_Layer|nguồn]]; đa tạp Bézier lộ bề mặt ẩn [[2026-11-27_radar_The_Marauders_Map_Bezier_Manif|nguồn]].
- [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|Fine-tune]] hiệu quả: KiRA thích ứng hạng theo đầu vào [[2026-11-27_radar_KiRA_Kronecker_Input-Gated_Ran|nguồn]]; khôi phục trực giao chỉ khi trôi quá ngưỡng trong OFT [[2026-11-27_radar_Amortizing_Exact_Orthogonality|nguồn]]; định tuyến LoRA cho [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|học liên tục]] [[2026-11-27_radar_The_Geometry_Is_the_Memory_Tas|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số (chi tiết)|Gộp mô hình và fine-tune tiết kiệm tham số — chi tiết]]

## Nguồn (7)
- [[2026-11-27_radar_The_Marauders_Map_Bezier_Manif|The Marauder's Map: B\'{e}zier Manifolds Reveal Hidden Surfaces for Model Merging and Ensembling]] · [link](https://arxiv.org/abs/2611.33353) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Geometry_Is_the_Memory_Tas|The Geometry Is the Memory: Task-Density Routing for Continual LoRA]] · [link](https://arxiv.org/abs/2611.33487) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Large-scale_Model_Merging_via_|Large-scale Model Merging via Recovery-aware Task Weighting]] · [link](https://arxiv.org/abs/2611.33315) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_KiRA_Kronecker_Input-Gated_Ran|KiRA: Kronecker Input-Gated Rank Adaptation for Parameter-Efficient Fine-Tuning of Pretrained Models]] · [link](https://arxiv.org/abs/2611.33236) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Change_Partners_at_Every_Layer|Change Partners at Every Layer: Balanced Random Regrouping for Model Merging]] · [link](https://arxiv.org/abs/2611.33308) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Amortizing_Exact_Orthogonality|Amortizing Exact Orthogonality: Drift-Triggered Restoration for Orthogonal Fine-Tuning]] · [link](https://arxiv.org/abs/2611.33589) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Watch_Where_You_Linearize_Pred|Watch Where You Linearize: Predicting and Correcting Model-Merging Interference]] · [link](https://arxiv.org/abs/2611.25000) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phân tích hiệu năng và hạn chế của các phương pháp sinh tham số LoRA]]
- [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM]]
- [[Radar — Định tuyến tối ưu hóa trong tinh chỉnh mô hình ngôn ngữ lớn]]
- [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình]]