---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 11
---

# Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]] · 11 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Tin và nghiên cứu về tăng tốc suy luận LLM ở tầng serving.

- Cải thiện drafter speculative (MTP, kiểu EAGLE) bằng trộn hidden state và tách gradient — sửa lệch giữa lúc huấn luyện và lúc suy luận tự hồi quy. [[2026-11-28_radar_Improving_Tail-Augmented_Specu|nguồn]]
- FBQ: học probe vị trí tương lai từ embedding của token sinh đầu tiên để quyết định giữ KV nào khi đuổi bớt cache sau prefill. [[2026-11-28_radar_Faster_and_Better_Query_FBQ_Le|nguồn]]
- DFly2: tăng tốc speculative decoding ngữ cảnh dài bằng dùng chung độ thưa của mô hình đích (như DeepSeek-V4, Hy4 vốn thưa sẵn) thay vì drafter giữ cache ngữ cảnh riêng. [[2026-11-28_radar_DFly2_Turbocharging_Long-Conte|nguồn]]
- Wavefront: drafter hạng thấp với tinh chỉnh nhân quả song song cho speculative decoding — drafter khối song song (DFlash, P-EAGLE) mất phụ thuộc giữa các token trong khối. [[2026-11-27_radar_Wavefront_Low-Rank_Drafting_wi|nguồn]]
- LongCat Recall Sparse Attention: đồng thiết kế cách tổ chức key và truy xuất cho suy luận ngữ cảnh dài — như DeepSeek Sparse Attention, chọn KV vẫn phải quét cả lịch sử. [[2026-11-24_radar_LongCat_Recall_Sparse_Attentio|nguồn]]
- CoPyro: đưa đề xuất sao chép (copy) vào drafter song song để tăng tốc speculative decoding. [[2026-11-24_radar_CoPyro_Feeding_Copy_Proposals_|nguồn]]
- PRKV: đuổi KV cache không cần huấn luyện bằng Personalized PageRank trên đồ thị attention để ước lượng tầm quan trọng toàn cục nhiều bước của token. [[2026-11-21_radar_Global_Importance_Estimation_f|nguồn]]
- TrnRT (Show HN, RunAnywhere): engine suy luận LLM mã nguồn mở cho AWS Trainium, đang phục vụ GLM-5.3 flash FP8 trên trn2.48xlarge sau 3 tuần phát triển. [[2026-11-21_radar_Show_HN_TrnRT_An_open-source_L|nguồn]]
- NVIDIA tối ưu attention NVFP4 trên RTX Blackwell bằng tái sử dụng thanh ghi — attention là nút cổ chai khi phục vụ world foundation model với chuỗi dài. [[2026-11-26_radar_How_to_Optimize_NVFP4_Attentio|nguồn]]
- NVIDIA hướng dẫn dùng AI agent viết parser tool-calling bằng Rust cho mô hình mới (xử lý tool call bị cắt, tham số dở dang, markup riêng rò vào câu trả lời). [[2026-11-21_radar_Build_Tool-Calling_Parsers_in_|nguồn]]
- NVIDIA đồng thiết kế sparse attention cho suy luận ngữ cảnh dài (hàng trăm nghìn token) — ở 128K token, attention dày có thể chiếm phần lớn thời gian prefill. [[2026-11-21_radar_Co-Designing_Sparse_Attention_|nguồn]]

## Nguồn (11)
- [[2026-11-28_radar_Improving_Tail-Augmented_Specu|Improving Tail-Augmented Speculative Drafting with Hidden State Mixing and Gradient Detach]] · [link](https://arxiv.org/abs/2611.34092) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Faster_and_Better_Query_FBQ_Le|Faster and Better Query (FBQ): Learning Future-Position Probes from the First Generated Token]] · [link](https://arxiv.org/abs/2611.33679) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_DFly2_Turbocharging_Long-Conte|DFly2: Turbocharging Long-Context Speculative Decoding by Sharing the Target's Sparsity]] · [link](https://arxiv.org/abs/2611.34776) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Wavefront_Low-Rank_Drafting_wi|Wavefront: Low-Rank Drafting with Parallel Causal Refinement for Speculative Decoding]] · [link](https://arxiv.org/abs/2611.31638) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_LongCat_Recall_Sparse_Attentio|LongCat Recall Sparse Attention: Co-Designing Key Organization and Retrieval for Long-Context Inference]] · [link](https://arxiv.org/abs/2611.27233) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_CoPyro_Feeding_Copy_Proposals_|CoPyro: Feeding Copy Proposals to Parallel Drafters]] · [link](https://arxiv.org/abs/2611.27217) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Global_Importance_Estimation_f|Global Importance Estimation for KV Cache Eviction]] · [link](https://arxiv.org/abs/2611.24969) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Show_HN_TrnRT_An_open-source_L|Show HN: TrnRT – An open-source LLM inference engine for AWS Trainium]] · [link](https://github.com/RunanywhereAI/trnrt) · 📅 Tue, 17 Nov 2026 16:01:04 +0000
- [[2026-11-26_radar_How_to_Optimize_NVFP4_Attentio|How to Optimize NVFP4 Attention on NVIDIA RTX Blackwell Through Register Recycling]] · [link](https://developer.nvidia.com/blog/how-to-optimize-nvfp4-attention-on-nvidia-rtx-blackwell-through-register-recycling/) · 📅 2026-11-25T19:55:58Z
- [[2026-11-21_radar_Build_Tool-Calling_Parsers_in_|Build Tool-Calling Parsers in Rust with AI Agents]] · [link](https://developer.nvidia.com/blog/build-tool-calling-parsers-in-rust-with-ai-agents/) · 📅 2026-11-19T16:31:21Z
- [[2026-11-21_radar_Co-Designing_Sparse_Attention_|Co-Designing Sparse Attention for Efficient Long-Context Inference]] · [link](https://developer.nvidia.com/blog/co-designing-sparse-attention-for-efficient-long-context-inference/) · 📅 2026-11-17T00:45:30Z
