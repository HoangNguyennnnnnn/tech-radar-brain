---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- KV Cache
- MoE
- StaVER
- TMT
- Diffusion Model
updated: '2026-12-26'
status: draft
source_count: 7
---

# Tối ưu hóa hiệu năng và Nén mô hình

> 📄 Thông tin · 7 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Ps$^2$P (5) cắt giảm 70.6% FLOPs và 73.5% bộ nhớ KV-cache cho VLM thông qua cắt tỉa token hình ảnh.
- StaVER (7) giải quyết sự bất ổn trong định tuyến của mô hình Mixture-of-Experts (MoE) bằng khung xác suất Bayesian.
- CASK (10) nén KV cache cho video bằng cách tối đa hóa độ bao phủ (coverage) thay vì chỉ dựa vào độ tương đồng tính năng.
- TMT (12) giới thiệu phương pháp lượng tử hóa sau huấn luyện cho các mạng giá trị kép (dual-valued networks).
- Thuật toán mới (19) đạt độ phức tạp truy vấn $\widetilde{O}(\sqrt{d})$, đóng khoảng cách lý thuyết trong lấy mẫu mô hình khuếch tán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa hiệu năng và Nén mô hình (chi tiết)|Tối ưu hóa hiệu năng và Nén mô hình — chi tiết]]

## Nguồn (7)
- [[2026-12-23_radar_Progressive_Spatial-to-Semanti|Progressive Spatial-to-Semantic Visual Token Pruning for Efficient VLM Inference]] · [link](https://arxiv.org/abs/2612.32007) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_StaVER_A_Probabilistic_Formula|StaVER: A Probabilistic Formulation for Stable Routing in Mixture-of-Experts]] · [link](https://arxiv.org/abs/2612.31670) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Video_KV_Cache_Compression_via|Video KV Cache Compression via Coverage-Aware Selection]] · [link](https://arxiv.org/abs/2612.31482) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Two-Matrix_Transformation_Post|Two-Matrix Transformation: Post-Training Quantization for Dual-Valued Networks]] · [link](https://arxiv.org/abs/2612.31600) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Student_Anchoring_for_Few-Step|Student Anchoring for Few-Step Distillation of Unified Masked Diffusion Models]] · [link](https://arxiv.org/abs/2612.32009) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Settling_the_query_complexity_|Settling the query complexity of diffusion model sampling]] · [link](https://arxiv.org/abs/2612.31494) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_StrandLift_Real-Time_Hair_Simu|StrandLift: Real-Time Hair Simulation with Sparse Neural Prediction and Contact Correction]] · [link](https://arxiv.org/abs/2612.31944) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa Hiệu năng và Tài nguyên AI]]
- [[Radar — Tối ưu hóa suy luận và kiến trúc mô hình]]
- [[Radar — Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding (chi tiết)]]
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn]]