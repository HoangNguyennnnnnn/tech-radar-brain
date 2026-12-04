---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-04'
---

# Gộp mô hình và fine-tune tiết kiệm tham số — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

7 bài arXiv về gộp mô hình và [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] tiết kiệm tham số.

- 'The Marauder's Map': đa tạp Bézier làm lộ các bề mặt ẩn giúp gộp và ensemble mô hình. [[2026-11-27_radar_The_Marauders_Map_Bezier_Manif|nguồn]]
- CONTLORA: định tuyến theo mật độ nhiệm vụ cho LoRA học liên tục — đóng băng adapter cũ không đảm bảo chọn đúng adapter lúc suy luận. [[2026-11-27_radar_The_Geometry_Is_the_Memory_Tas|nguồn]]
- Gộp mô hình quy mô lớn với trọng số nhiệm vụ có nhận biết khả năng phục hồi — gộp thường giữ năng lực của các chuyên gia không đều. [[2026-11-27_radar_Large-scale_Model_Merging_via_|nguồn]]
- KiRA: thích ứng hạng có cổng theo đầu vào kiểu Kronecker cho [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] tiết kiệm tham số. [[2026-11-27_radar_KiRA_Kronecker_Input-Gated_Ran|nguồn]]
- Đổi cặp ở mỗi lớp: tái nhóm ngẫu nhiên cân bằng giữa các lớp khi gộp mô hình. [[2026-11-27_radar_Change_Partners_at_Every_Layer|nguồn]]
- Khấu hao trực giao chính xác: chỉ khôi phục tính trực giao khi độ trôi vượt ngưỡng trong [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số|fine-tune trực giao]] (OFT), thay vì tính lại mỗi bước. [[2026-11-27_radar_Amortizing_Exact_Orthogonality|nguồn]]
- Dự đoán và sửa nhiễu giao thoa khi gộp mô hình bằng tuyến tính hoá có hướng bậc một, tránh phải thử gộp rồi mới đánh giá. [[2026-11-21_radar_Watch_Where_You_Linearize_Pred|nguồn]]

## Nguồn (7)
- [[2026-11-27_radar_The_Marauders_Map_Bezier_Manif|The Marauder's Map: B\'{e}zier Manifolds Reveal Hidden Surfaces for Model Merging and Ensembling]] · [link](https://arxiv.org/abs/2611.33353) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Geometry_Is_the_Memory_Tas|The Geometry Is the Memory: Task-Density Routing for Continual LoRA]] · [link](https://arxiv.org/abs/2611.33487) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Large-scale_Model_Merging_via_|Large-scale Model Merging via Recovery-aware Task Weighting]] · [link](https://arxiv.org/abs/2611.33315) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_KiRA_Kronecker_Input-Gated_Ran|KiRA: Kronecker Input-Gated Rank Adaptation for Parameter-Efficient Fine-Tuning of Pretrained Models]] · [link](https://arxiv.org/abs/2611.33236) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Change_Partners_at_Every_Layer|Change Partners at Every Layer: Balanced Random Regrouping for Model Merging]] · [link](https://arxiv.org/abs/2611.33308) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Amortizing_Exact_Orthogonality|Amortizing Exact Orthogonality: Drift-Triggered Restoration for Orthogonal Fine-Tuning]] · [link](https://arxiv.org/abs/2611.33589) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Watch_Where_You_Linearize_Pred|Watch Where You Linearize: Predicting and Correcting Model-Merging Interference]] · [link](https://arxiv.org/abs/2611.25000) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình]]