---
type: note
aliases:
- Millie 2
- MAB-Sparse
- LoopD
- InfiX-V1
- Speculative Decoding
- Activation Sparsity
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-05'
---

# Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Millie 2 chạy mô hình 177B tham số với ngữ cảnh 1 triệu token trực tiếp trên điện thoại 12GB RAM, đạt tốc độ 14.1 token/giây.
- MAB-Sparse giới thiệu độ thưa kích hoạt N:M theo phương thức multimodal, giúp tăng tốc giai đoạn prefill của MLLM lên tới 1.62 lần.
- LoopD sử dụng phương pháp diffusion drafting cho Looped Transformers, tăng tốc độ giải mã speculative decoding lên đến 5.76 lần.
- Kiến trúc MoE InfiX-V1 (209B tổng tham số, 14B kích hoạt) được huấn luyện qua khung tiến trình [[Radar — Tìm kiếm ảnh phức hợp và ghép mở rộng trường thị giác (FoVE)|PACE]] với chi phí tính toán giảm 8 lần.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn (chi tiết)|Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn — chi tiết]]

## Nguồn (4)
- [[2026-12-04_radar_Millie_2_Streaming_a_177-Billi|Millie 2: Streaming a 177-Billion-Parameter Language Model on Phones at Million-Token Context]] · [link](https://arxiv.org/abs/2611.41874) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MAB-Sparse_Accelerating_MLLM_P|MAB-Sparse: Accelerating MLLM Prefill via Modality-Aware Balanced N:M Activation Sparsity]] · [link](https://arxiv.org/abs/2612.03406) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LoopD_Diffusion_Drafting_for_L|LoopD: Diffusion Drafting for Looped Language Models]] · [link](https://arxiv.org/abs/2612.03418) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_InfiX-V1_New_Progressive_Train|InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence]] · [link](https://arxiv.org/abs/2611.41324) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token]]
- [[Radar — Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]