---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Recursive Transformers
- Baton
- Delta Steering
- KV Cache
- DAMG
- Gordian
updated: '2026-12-28'
status: draft
source_count: 11
---

# Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM)

> 📄 Thông tin · 11 nguồn · 🗓 🆕 Mới 2026-12-28

## Điểm chính

- Cải tiến kiến trúc Transformer thông qua các cổng residual (ReZero) và kỹ thuật tái sử dụng cache (Baton, SurroKV) giúp tăng hiệu suất và giảm độ trễ.
- Kỹ thuật "Delta Steering" và "ECS" cho phép tinh chỉnh hành vi mô hình sau đào tạo mà không cần huấn luyện lại toàn bộ tham số.
- Phương pháp "DAMG" giúp tăng quy mô mô hình hiệu quả hơn bằng cách lập lịch dữ liệu theo độ khó.
- Cảnh báo về rủi ro khi sử dụng định dạng bf16 trong các mô hình lai (hybrid models) gây lỗi làm tròn (rounding errors).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM) (chi tiết)|Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM) — chi tiết]]

## Nguồn (11)
- [[2026-12-23_radar_Beyond_Recursion_Depth_Underst|Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers]] · [link](https://arxiv.org/abs/2612.32628) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_A_Shared_Causal_Interface_for_|A Shared Causal Interface for Variable Binding Across Language Model Architectures]] · [link](https://arxiv.org/abs/2612.32943) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Baton_Cross-Model_Cache_Reuse_|Baton: Cross-Model Cache Reuse for Hybrid Language Models]] · [link](https://arxiv.org/abs/2612.30710) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Delta_Steering_Can_RLVR_Math_R|Delta Steering: Can RLVR Math Reasoning Transfer Across Models?]] · [link](https://arxiv.org/abs/2612.29747) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Cannot_Forget_Cannot_Stop_Roun|Cannot Forget, Cannot Stop: Rounding to Nearest Stalls the Recurrent State of Hybrid Reasoning Models]] · [link](https://arxiv.org/abs/2612.29580) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_AsOf-theta_Compiling_Time_into|AsOf-$\theta$: Compiling Time into Language Model Weights]] · [link](https://arxiv.org/abs/2612.31803) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Construct_Before_You_Repair_Su|Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse]] · [link](https://arxiv.org/abs/2612.32638) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_DAMG_Difficulty-Aware_Model_Gr|DAMG: Difficulty-Aware Model Growth for Efficient Large Language Model Pre-Training]] · [link](https://arxiv.org/abs/2612.30244) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Gordian_Cutting_the_Knot_to_Up|Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids]] · [link](https://arxiv.org/abs/2612.18111) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ECS_Error-Clustered_Steering_f|ECS: Error-Clustered Steering for Post-Training Correction of Language Models]] · [link](https://arxiv.org/abs/2612.17915) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_A_Universal_Sweep-Ratio_Ceilin|A Universal Sweep-Ratio Ceiling for Activation Patching: Cache-Replay Restoration and Circuit Discovery in Persistent Computational Graphs]] · [link](https://arxiv.org/abs/2612.31863) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình]]
- [[Radar — Mô hình ngôn ngữ lớn & Kỹ thuật tối ưu (chi tiết)]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]