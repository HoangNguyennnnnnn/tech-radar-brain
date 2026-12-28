---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-28
status: draft
source_count: 11
---

# Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM)]] · 11 nguồn · 🗓 2026-12-28

## Tổng hợp đầy đủ

Các nghiên cứu tập trung vào việc tối ưu hóa vòng đời của mô hình. Baton và SurroKV giải quyết vấn đề tái sử dụng KV Cache giữa các mô hình khác nhau, giúp tiết kiệm tài nguyên tính toán. Về mặt kiến trúc, các cải tiến như ReZero giúp ổn định việc cập nhật tham số trong các mô hình đệ quy. Đáng chú ý, nghiên cứu về lỗi làm tròn trong bf16 cho thấy việc sử dụng định dạng này có thể làm giảm độ chính xác của các mô hình suy luận toán học, đòi hỏi các giải pháp như làm tròn ngẫu nhiên (stochastic rounding).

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
