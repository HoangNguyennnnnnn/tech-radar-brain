---
type: note
aliases:
- speculative decoding
- KV cache
- sparse attention
- NVFP4
- Trainium
- LinearSpec
- KV cache 4-bit
- MLP Cache
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-18'
---

# Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention

> 🔬 Nghiên cứu · 16 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Speculative decoding: drafter hạng thấp giữ phụ thuộc trong khối (Wavefront) [[2026-11-27_radar_Wavefront_Low-Rank_Drafting_wi|nguồn]]; dùng chung độ thưa của mô hình đích ngữ cảnh dài (DFly2) [[2026-11-28_radar_DFly2_Turbocharging_Long-Conte|nguồn]]; đưa đề xuất sao chép vào drafter (CoPyro) [[2026-11-24_radar_CoPyro_Feeding_Copy_Proposals_|nguồn]]; sửa lệch huấn luyện–suy luận của drafter [[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]]/EAGLE [[2026-11-28_radar_Improving_Tail-Augmented_Specu|nguồn]].
- [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM|KV cache]] và ngữ cảnh dài: đuổi KV bằng PageRank trên đồ thị attention (PRKV) [[2026-11-21_radar_Global_Importance_Estimation_f|nguồn]]; probe vị trí tương lai từ token đầu tiên (FBQ) [[2026-11-28_radar_Faster_and_Better_Query_FBQ_Le|nguồn]]; đồng thiết kế tổ chức key và truy xuất (LongCat) [[2026-11-24_radar_LongCat_Recall_Sparse_Attentio|nguồn]]; NVIDIA sparse attention cho hàng trăm nghìn token [[2026-11-21_radar_Co-Designing_Sparse_Attention_|nguồn]].
- Kernel và engine: attention NVFP4 trên RTX Blackwell bằng tái sử dụng thanh ghi [[2026-11-26_radar_How_to_Optimize_NVFP4_Attentio|nguồn]]; TrnRT — engine suy luận mã nguồn mở cho AWS Trainium [[2026-11-21_radar_Show_HN_TrnRT_An_open-source_L|nguồn]]; dùng agent viết parser tool-calling bằng Rust [[2026-11-21_radar_Build_Tool-Calling_Parsers_in_|nguồn]].
- Speculative decoding ngữ cảnh dài: tỉ lệ chấp nhận tụt chủ yếu vì khoảng cách tới thông tin [[2026-12-03_radar_Far_Not_Just_Long_What_Limits_|nguồn]]; LinearSpec dùng luôn bộ nhớ của VLM lai làm nguồn nháp [[2026-12-03_radar_LinearSpec_Drafting_from_the_T|nguồn]].
- Lượng tử KV cache 4-bit hỏng ở một số mô hình do kênh lệch cố định ở key; đề xuất lượng tử affine cục bộ [[2026-12-03_radar_Local_Affine_Quantization_for_|nguồn]]; MLP Cache tái dùng tính toán MLP [[2026-12-03_radar_MLP_Cache_A_Post-Hoc_Memory-Co|nguồn]].
- Đầu dò trạng thái nội bộ chạy cùng máy phục vụ để bắt ảo giác, prompt injection khi đang sinh [[2026-12-03_radar_Multi-Signal_Internal-State_On|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention (chi tiết)|Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention — chi tiết]]

## Nguồn (16)
- [[2026-12-03_radar_Far_Not_Just_Long_What_Limits_|Far, Not Just Long: What Limits Long-Context Speculative Decoding]] · [link](https://arxiv.org/abs/2612.03576) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_LinearSpec_Drafting_from_the_T|LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models]] · [link](https://arxiv.org/abs/2612.02985) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Local_Affine_Quantization_for_|Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error]] · [link](https://arxiv.org/abs/2612.03029) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_MLP_Cache_A_Post-Hoc_Memory-Co|MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference]] · [link](https://arxiv.org/abs/2612.02874) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Multi-Signal_Internal-State_On|Multi-Signal Internal-State Online Quality Monitoring for LLM Serving]] · [link](https://arxiv.org/abs/2612.03021) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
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

## Liên quan
- [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn]]
- [[Radar — Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec]]
- [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]]
- [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn]]
- [[Radar — Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn]]