---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Portal
- EfficientJev
- FitKV
- Speculative Decoding
- KV-cache
updated: '2026-12-16'
status: draft
source_count: 10
---

# Tối ưu hóa suy luận và Hiệu năng mô hình

> 📄 Thông tin · 10 nguồn · 🗓 🆕 Mới 2026-12-16

## Điểm chính

- Portal giới thiệu hệ thống quản lý ngữ cảnh mới, giúp tăng tốc độ phục vụ bằng cách tách biệt việc tái sử dụng prefix khỏi nhận thức của tác nhân.
- EfficientJev tối ưu hóa các quyết định dựa trên loại (typed decisions) với độ trễ thấp hơn 1.3–156 lần.
- FitKV điều chỉnh ngân sách KV-cache linh hoạt theo từng đầu vào, giúp tiết kiệm bộ nhớ đáng kể.
- Các nghiên cứu về suy luận suy đoán (speculative decoding) cho thấy việc hợp nhất các drafter chuyên biệt có thể tối ưu hóa tài nguyên phần cứng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình (chi tiết)|Tối ưu hóa suy luận và Hiệu năng mô hình — chi tiết]]

## Nguồn (10)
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
- [[Radar — Đánh giá quyết định đa phương thức và phân tích kỹ năng đa góc nhìn]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding) (chi tiết)]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]