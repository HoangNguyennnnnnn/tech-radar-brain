---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Closed-Book Thinking
- AstralCache
- DA-ITS
- On-Device LLM
- KV Cache
updated: '2026-12-27'
status: draft
source_count: 4
---

# Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- Closed-book thinking ẩn KV cache của tài liệu sau khi ghi chép dữ liệu chính, giảm thời gian decode xuống còn 0.17 lần trên Qwen3.6-27B.
- AstralCache ứng dụng Shapley values để đánh giá sự đồng thuận/xung đột giữa các câu trả lời cache, tăng tỷ lệ tái sử dụng đúng thêm 24.47 điểm %.
- DA-ITS định hướng kích hoạt mô hình lúc suy luận (inference-time steering) dựa trên độ khó tương đối của mẫu dữ liệu (PVI).
- Khung quản lý Contention-Aware trên di động giúp duy trì khung hình game di động ở mức 95.6% khi chạy đồng thời với LLM suy luận trên Galaxy S25.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache (chi tiết)|Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache — chi tiết]]

## Nguồn (4)
- [[2026-12-19_radar_Closed-Book_Thinking_Cutting_t|Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes]] · [link](https://arxiv.org/abs/2612.28085) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_AstralCache_Semantic_Caching_v|AstralCache: Semantic Caching via Answer Selection and Trusted Reuse with Adaptive Learning]] · [link](https://arxiv.org/abs/2612.26411) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Difficulty-Aware_Inference-Tim|Difficulty-Aware Inference-Time Steering for Large Language Models]] · [link](https://arxiv.org/abs/2612.27847) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Contention-Aware_On-Device_LLM|Contention-Aware On-Device LLM Inference with Quality-Predicted KV Cache Compression]] · [link](https://arxiv.org/abs/2612.27983) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query]]
- [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn]]
- [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn]]