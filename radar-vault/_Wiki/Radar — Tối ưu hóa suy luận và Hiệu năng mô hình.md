---
type: note
aliases:
- Portal
- EfficientJev
- FitKV
- Speculative Decoding
- KV-cache
- ReBasis
- SelfLoop-RL
- Renoise Consistency
- ODFuse
- LEAP
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-28'
---

# Tối ưu hóa suy luận và hiệu năng mô hình

> 📄 Thông tin · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-19

## Điểm chính

- **ReBasis**: Phương pháp không cần huấn luyện giúp giảm 4-6x bộ nhớ trạng thái tái phát (recurrent state) trong các mô hình Hybrid LLM.
- **SelfLoop-RL**: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI|Kỹ thuật tối ưu hóa]] độ dài chuỗi suy luận, giúp tiết kiệm token đáng kể mà vẫn duy trì độ chính xác.
- **Renoise Consistency**: Phương pháp hậu xử lý cho Diffusion LLM giúp giảm 25,85% bước tính toán.
- **ODFuse**: Kỹ thuật gợi ý (prompt-only) giúp giảm 27-78% số bước thực thi cho các tác nhân (agent) sử dụng công cụ.
- **LEAP**: Sử dụng MCTS để tối ưu hóa cấu trúc mô hình dự thảo (draft model) trong suy luận suy đoán (speculative decoding), tăng tốc 1,7-2x.

## Nguồn (15)
- [[2026-12-19_radar_Tracking_Evolving_Subspaces_On|Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs]] · [link](https://arxiv.org/abs/2612.27979) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_SelfLoop-RL_Separating_Accurac|SelfLoop-RL: Separating Accuracy Gains from Token Savings in Looped Language Models]] · [link](https://arxiv.org/abs/2612.28220) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Renoise_Consistency_Unlocking_|Renoise Consistency: Unlocking Efficient Self-Correction for Diffusion Large Language Models]] · [link](https://arxiv.org/abs/2612.28231) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_ODFuse_Observation-Dependency-|ODFuse: Observation-Dependency-Guided Step Fusion for Efficient Tool-Use Agents]] · [link](https://arxiv.org/abs/2612.28010) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_LEAP_Zone-Aware_MCTS_for_LLM_S|LEAP: Zone-Aware MCTS for LLM Self-Speculative Decoding]] · [link](https://arxiv.org/abs/2612.28261) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_The_Commitment_Tail_Do_In-Flig|The Commitment Tail: Do In-Flight LLM Requests Need Rescue When an Edge Digital Twin Goes Stale?]] · [link](https://arxiv.org/abs/2612.19471) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_LLM_Memory_Calculator_estimate|LLM Memory Calculator estimates GPU usage]] · [link](https://digestai.news/story/llm-memory-calculator-estimates-gpu-usage?utm_source=rss) · 📅 Mon, 14 Dec 2026 16:01:18 GMT
- [[2026-12-16_radar_LLM_Memory_Calculator|LLM Memory Calculator]] · [link](https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/) · 📅 Mon, 14 Dec 2026 16:01:18 +0000
- [[2026-12-16_radar_Just_Redefine_the_Portal_Freei|Just Redefine the Portal: Freeing Agent Context Management from Prefix-Cache Awareness]] · [link](https://arxiv.org/abs/2612.19499) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Dynamic_Model_Placement_for_Ed|Dynamic Model Placement for Edge LLM Inference: Benefits and Operating Limits]] · [link](https://arxiv.org/abs/2612.19725) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Beyond_the_Reward_Curve_Profil|Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training]] · [link](https://arxiv.org/abs/2612.19411) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_EfficientJev_Data-Free_Typed_D|EfficientJev: Data-Free Typed Decision Acceleration with Binary Balanced Permutations]] · [link](https://arxiv.org/abs/2612.17597) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_When_Step-Level_Gains_Vanish_S|When Step-Level Gains Vanish: Serving Limits of Self-Speculative Decoding and Conditional Recurrence in a Hybrid Block-Diffusion MoE]] · [link](https://arxiv.org/abs/2612.19754) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Consolidating_Specialized_Draf|Consolidating Specialized Drafters for Multi-Domain Speculative Decoding]] · [link](https://arxiv.org/abs/2612.19412) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_FitKV_Fitting_the_KV_Cache_Bud|FitKV: Fitting the KV Cache Budget to Each Inputfor Long Context Inference]] · [link](https://arxiv.org/abs/2612.17470) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM)]]
- [[Radar — Tối ưu hóa hiệu năng phần cứng và bộ nhớ cho LLM]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]
- [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt]]