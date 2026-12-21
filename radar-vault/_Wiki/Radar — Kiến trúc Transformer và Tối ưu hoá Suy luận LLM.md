---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Speculative Decoding", "Gated MLP", "Mixture of Experts", "DLSP", "ATSA", "B-PAC", "Looped Transformer"]
updated: 2026-12-21
status: draft
source_count: 6
---

# Kiến trúc Transformer và Tối ưu hoá Suy luận LLM

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- DFusion tăng tốc giải mã suy đoán song song khối (block-parallel speculative decoding) lên 13.8% TPS nhờ cơ chế trộn đặc trưng thưa (SSM) và toán tử slot kênh (SlotMix).
- Nghiên cứu lý thuyết chứng minh Gated MLP tương đương về mặt chức năng với mạng Mixture-of-Experts (MoE) sở hữu $m$ chuyên gia hạng 1 (rank-1 experts).
- Deep Latent State Propagation (DLSP) truyền trạng thái ẩn liên tục giữa các token kế tiếp trong Transformer tự hồi quy, giảm 10.5%–12.4% perplexity tiền huấn luyện.
- Kiến trúc ATSA tách biệt quá trình đọc ngữ cảnh tuyến tính với quá trình tính toán mục tiêu, duy trì bộ nhớ FP32 hiệu quả cho chuỗi dài.
- Phương pháp B-PAC huấn luyện mạng 10 triệu cổng logic thuần túy trên các bit {0, 1} không cần số thực, giảm dung lượng GPU xuống chỉ còn 1.9 GB.
- Spinner tích hợp bộ nhớ ô slot, con trỏ và bộ điều khiển cổng vào Looped Transformer, ngăn chặn hiện tượng bùng nổ trạng thái dư.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc Transformer và Tối ưu hoá Suy luận LLM (chi tiết)|Kiến trúc Transformer và Tối ưu hoá Suy luận LLM — chi tiết]]

## Nguồn (6)
- [[2026-12-17_radar_Feeding_Draft_Models_Richer_Ta|Feeding Draft Models Richer Target Features: Sparse Feature Fusion and Slot Mixing for Speculative Decoding]] · [link](https://arxiv.org/abs/2612.23699) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_A_Gated_MLP_Is_a_Mixture_of_Ra|A Gated MLP Is a Mixture of Rank-1 Experts]] · [link](https://arxiv.org/abs/2612.23584) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Deep_Latent_State_Propagation_|Deep Latent State Propagation for Autoregressive Transformers]] · [link](https://arxiv.org/abs/2612.23076) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Decoupling_Sequence_Reading_fr|Decoupling Sequence Reading from Target-Selective Latent Recurrence via Asymmetric Two-Sweep Modelin]] · [link](https://arxiv.org/abs/2612.23081) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_B-PAC_Training_Ten_Million_Log|B-PAC: Training Ten Million Logic Gates Without Real Numbers]] · [link](https://arxiv.org/abs/2612.23184) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Light_the_Corners_Slot-Memorie|Light the Corners: Slot-Memories Control Information Highways over Loops]] · [link](https://arxiv.org/abs/2612.19736) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
