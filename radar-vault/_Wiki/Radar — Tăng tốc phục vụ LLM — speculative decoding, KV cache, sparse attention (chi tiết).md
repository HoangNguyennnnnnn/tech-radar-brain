---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-15'
---

# Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]] · 16 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tin và nghiên cứu về tăng tốc [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] ở tầng serving.

- Cải thiện drafter speculative ([[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]], kiểu EAGLE) bằng trộn hidden state và tách gradient — sửa lệch giữa lúc huấn luyện và lúc suy luận tự hồi quy. [[2026-11-28_radar_Improving_Tail-Augmented_Specu|nguồn]]
- FBQ: học probe vị trí tương lai từ [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] của token sinh đầu tiên để quyết định giữ KV nào khi đuổi bớt cache sau prefill. [[2026-11-28_radar_Faster_and_Better_Query_FBQ_Le|nguồn]]
- DFly2: tăng tốc speculative decoding ngữ cảnh dài bằng dùng chung độ thưa của mô hình đích (như DeepSeek-V4, Hy4 vốn thưa sẵn) thay vì drafter giữ cache ngữ cảnh riêng. [[2026-11-28_radar_DFly2_Turbocharging_Long-Conte|nguồn]]
- Wavefront: drafter hạng thấp với tinh chỉnh nhân quả song song cho speculative decoding — drafter khối song song (DFlash, P-EAGLE) mất phụ thuộc giữa các token trong khối. [[2026-11-27_radar_Wavefront_Low-Rank_Drafting_wi|nguồn]]
- LongCat Recall [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|Sparse Attention]]: [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|đồng thiết kế]] cách tổ chức key và truy xuất cho suy luận ngữ cảnh dài — như DeepSeek [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|Sparse Attention]], chọn KV vẫn phải quét cả lịch sử. [[2026-11-24_radar_LongCat_Recall_Sparse_Attentio|nguồn]]
- CoPyro: đưa đề xuất sao chép (copy) vào drafter song song để tăng tốc speculative decoding. [[2026-11-24_radar_CoPyro_Feeding_Copy_Proposals_|nguồn]]
- PRKV: đuổi KV cache không cần huấn luyện bằng Personalized PageRank trên đồ thị attention để ước lượng tầm quan trọng toàn cục nhiều bước của token. [[2026-11-21_radar_Global_Importance_Estimation_f|nguồn]]
- TrnRT (Show HN, RunAnywhere): engine [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] mã nguồn mở cho [[Radar — Tăng trưởng và Dự báo Thị trường Bán dẫn AI|AWS]] [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|Trainium]], đang phục vụ GLM-5.3 flash [[Radar — Tối ưu hóa suy luận mô hình Diffusion trên GPU RTX|FP8]] trên trn2.48xlarge sau 3 tuần phát triển. [[2026-11-21_radar_Show_HN_TrnRT_An_open-source_L|nguồn]]
- NVIDIA tối ưu attention NVFP4 trên RTX Blackwell bằng tái sử dụng thanh ghi — attention là nút cổ chai khi phục vụ world foundation model với chuỗi dài. [[2026-11-26_radar_How_to_Optimize_NVFP4_Attentio|nguồn]]
- NVIDIA hướng dẫn dùng AI agent viết parser tool-calling bằng Rust cho mô hình mới (xử lý tool call bị cắt, tham số dở dang, markup riêng rò vào câu trả lời). [[2026-11-21_radar_Build_Tool-Calling_Parsers_in_|nguồn]]
- [[NVIDIA]] [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|đồng thiết kế]] [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|sparse attention]] cho suy luận ngữ cảnh dài (hàng trăm nghìn token) — ở 128K token, attention dày có thể chiếm phần lớn thời gian prefill. [[2026-11-21_radar_Co-Designing_Sparse_Attention_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv (3/12) về tăng tốc và giám sát khi [[LLM Serving|phục vụ LLM]].

- Speculative decoding trên ngữ cảnh dài: tỉ lệ chấp nhận của mô hình nháp tụt chủ yếu vì khoảng cách tới thông tin cần dùng, không chỉ vì độ dài [[2026-12-03_radar_Far_Not_Just_Long_What_Limits_|nguồn]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|LinearSpec]]: mô hình nháp dùng luôn bộ nhớ của mô hình đích (VLM lai) cho speculative decoding ngữ cảnh dài, khỏi giữ KV cache riêng [[2026-12-03_radar_LinearSpec_Drafting_from_the_T|nguồn]]
- Lượng tử hoá [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|KV cache 4-bit]] cục bộ ổn ở mô hình này nhưng hỏng nặng ở mô hình khác; trên 8 mô hình, độ nhạy nằm ở key do các kênh lệch cố định chiếm dải giá trị chung; đề xuất lượng tử affine cục bộ [[2026-12-03_radar_Local_Affine_Quantization_for_|nguồn]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|MLP Cache]]: bộ đệm gắn sau lưu kết quả MLP cục bộ để tái dùng khi đầu vào quay lại vùng cũ, đổi bộ nhớ lấy tính toán khi suy luận [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]] [[2026-12-03_radar_MLP_Cache_A_Post-Hoc_Memory-Co|nguồn]]
- Chạy nhiều đầu dò trạng thái nội bộ cùng lúc trong máy [[LLM Serving|phục vụ LLM]] để bắt ảo giác, đầu ra không an toàn, prompt injection ngay khi đang sinh, rẻ hơn dùng giám khảo văn bản [[2026-12-03_radar_Multi-Signal_Internal-State_On|nguồn]]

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
- [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]]
- [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài]]
- [[Radar — Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM]]