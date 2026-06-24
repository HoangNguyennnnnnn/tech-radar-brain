---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-06-25'
---

# Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🆕 Mới 2026-06-25

## Điểm chính

- Nghiên cứu AsyncOPD chỉ ra ảnh hưởng của dữ liệu cũ (stale data) trong quá trình chưng cất chính sách trực tuyến (On-Policy Distillation) không đồng bộ của LLM.
- Trình làng bộ lấy mẫu TR-CIE giúp nâng cao chất lượng lấy mẫu cho mô hình Discrete Flow Matching (DFM) khi số lượng đánh giá hàm (NFE) bị giới hạn.
- SGPO (Strategy-Guided Policy Optimization) thay thế việc bắt chước quỹ đạo lời giải bằng cách chưng cất chiến lược tái sử dụng để cải thiện khả năng lập luận của LLM.
- Blockwise Policy-Drift Gating là bộ kiểm soát độ lệch chính sách cũ-hiện tại giúp ổn định quá trình chưng cất chính sách trực tuyến (OPD) khi tái sử dụng dữ liệu rollout.
- CompressKV nén bộ nhớ KV-Cache cho LLM ngữ cảnh dài bằng cách xác định các đầu truy xuất ngữ nghĩa (Semantic Retrieval Heads).
- Khung phân tích Fourier chứng minh việc tăng cường dữ liệu một phần (partial data augmentation) vẫn đạt tỷ lệ minimax tối ưu tương đương tăng cường toàn phần.
- Khung Differential Unfolding (DU) tối ưu hóa mạng mở rộng sâu (DUNs) trong nén ảnh video bằng cách phân chia vai trò neo cấu trúc và tiến hóa vi phân.
- Nghiên cứu quy mô lớn về hình phạt DREG (Derivative Regularization) khẳng định hiệu quả vượt trội của nó dưới dạng một bộ điều hòa Jacobian cấp lớp độc lập.
- Thuật toán giảm chiều Schur-Sylvester giúp tăng tốc độ lấy mẫu đa diện cho các bộ ước lượng không trơn (như Lasso) lên hơn 14.100 lần.
- MEDIC đề xuất chiến lược học siêu cấp (meta-learning) song song để cải thiện khả năng tổng quát hóa miền mở (open set domain generalization).
- Trình làng bộ tối ưu hóa CoVON (Continual IVON) dựa trên cơ chế thích ứng nhanh-chậm để giải quyết bài toán học liên tục (continual learning).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn (chi tiết)|Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn — chi tiết]]

## Nguồn (11)
- [[2026-06-24_radar_AsyncOPD_How_Stale_Can_On-Poli|AsyncOPD: How Stale Can On-Policy Distillation Be?]] · [link](https://arxiv.org/abs/2606.24143) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Time-Reparameterized_Cumulat|A Time-Reparameterized Cumulative Intensity Extrapolation Sampler for Discrete Flow Matching]] · [link](https://arxiv.org/abs/2606.24140) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Trajectory_Imitation_St|Beyond Trajectory Imitation: Strategy-Guided Policy Optimization for LLM Reasoning]] · [link](https://arxiv.org/abs/2606.24064) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Blockwise_Policy-Drift_Gating_|Blockwise Policy-Drift Gating for On-Policy Distillation]] · [link](https://arxiv.org/abs/2606.24084) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_CompressKV_Semantic-Retrieval-|CompressKV: Semantic-Retrieval-Guided KV-Cache Compression for Resource-Efficient Long-Context LLM Inference]] · [link](https://arxiv.org/abs/2606.24467) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Data_Augmentation_A_Fourier_An|Data Augmentation: A Fourier Analysis Perspective]] · [link](https://arxiv.org/abs/2606.24418) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Differential_Unfolding_Efficie|Differential Unfolding: Efficient Unfolding Reconstruction for Video Snapshot Compressive Imaging]] · [link](https://arxiv.org/abs/2606.24153) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DREG_A_Layer-Wise_Jacobian_Reg|DREG: A Layer-Wise Jacobian Regularization as a General-Purpose Penalty]] · [link](https://arxiv.org/abs/2606.23942) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Exact_Schur-Sylvester_Dimensio|Exact Schur-Sylvester Dimensionality Reductions for Non-Smooth Stochastic Complexity and Manifold Sampling]] · [link](https://arxiv.org/abs/2606.23867) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Exploring_Dualistic_Meta-Learn|Exploring Dualistic Meta-Learning to Enhance Domain Generalization in Open Set Scenarios]] · [link](https://arxiv.org/abs/2606.23758) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Fast_and_Slow_Variational_Cont|Fast and Slow Variational Continual Learning]] · [link](https://arxiv.org/abs/2606.24007) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy]]
- [[Radar — Ứng dụng AI trong Công nghiệp, Truyền thông và Phân tích Học thuật]]
- [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy (chi tiết)]]