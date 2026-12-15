---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-15'
status: draft
source_count: 4
---

# Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn]] · 4 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Hệ thống Millie 2 giải quyết rào cản phần cứng di động bằng cách cho phép chạy mô hình 177B tham số kèm 1 triệu token ngữ cảnh trên thiết bị có 12 GB RAM (như iPhone 18 Pro). Công nghệ sử dụng kỹ thuật Residency-Biased Attention (RBA) và nén dung lượng bộ nhớ xuống 69.5 GB, đạt tốc độ sinh 9.9 đến 14.1 token/s thông qua việc nạp động các chuyên gia MoE và khối chú ý vào RAM dựa trên dự đoán từ các lớp trước.

Về tốc độ tính toán MLLM, khung MAB-Sparse xử lý nút thắt cổ chai ở giai đoạn prefill bằng cách phân tách kênh quan trọng giữa token hình ảnh và văn bản thông qua ba kỹ thuật: Modality-aware Channel Reordering (MCR), Head-aware Balanced Grouping (HBG) và kernel CUDA chuyên dụng. Kỹ thuật này đạt mức tăng tốc 1.62x trên bộ giải mã mà vẫn giữ nguyên độ chính xác ở các mức thưa 2:4, 4:8 và 8:16.

Với các mô hình lặp (Looped Transformers), LoopD đề xuất cơ chế giải mã đầu cơ (speculative decoding) bằng cách biến một vòng lặp nông của mô hình thành bộ sinh bản nháp (diffusion drafter) nhờ tham số low-rank. Kỹ thuật này lập lịch song song việc tạo bản nháp và xác minh ở các tầng sâu, đạt mức tăng tốc 5.76x trên mô hình Ouro-1.4B. Cuối cùng, InfiX-V1 ứng dụng phương pháp huấn luyện thích ứng tiến trình PACE (mở rộng dần chiều rộng, chiều sâu mô hình và độ khó dữ liệu), giúp mô hình MoE 209B đạt hiệu suất vượt DeepSeek-V4-Flash với lượng tài nguyên tính toán tiết kiệm đáng kể.

---

## Nguồn (4)
- [[2026-12-04_radar_Millie_2_Streaming_a_177-Billi|Millie 2: Streaming a 177-Billion-Parameter Language Model on Phones at Million-Token Context]] · [link](https://arxiv.org/abs/2611.41874) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MAB-Sparse_Accelerating_MLLM_P|MAB-Sparse: Accelerating MLLM Prefill via Modality-Aware Balanced N:M Activation Sparsity]] · [link](https://arxiv.org/abs/2612.03406) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LoopD_Diffusion_Drafting_for_L|LoopD: Diffusion Drafting for Looped Language Models]] · [link](https://arxiv.org/abs/2612.03418) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_InfiX-V1_New_Progressive_Train|InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence]] · [link](https://arxiv.org/abs/2611.41324) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)]]
- [[Radar — 2. Tối ưu hóa & Hiệu suất mô hình AI]]