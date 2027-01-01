---
type: note
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2027-01-01'
---

# Kiến trúc Transformer và Tối ưu hoá Suy luận LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc Transformer và Tối ưu hoá Suy luận LLM]] · 6 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Các nghiên cứu đột phá về [[Kiến trúc Transformer]] tập trung vào việc tối ưu hóa khả năng tính toán và mở rộng bộ nhớ. Đề xuất DFusion nâng cao hiệu quả của giải mã suy đoán (speculative decoding) bằng cách xử lý hai nút thắt: thu thập ngữ cảnh đích giàu có thông qua cơ chế Sparse-driven Source Mixing (SSM) và phân biệt các vị trí nháp bằng toán tử SlotMix. Thử nghiệm trên SGLang với Qwen3-4B cho thấy DFusion tăng độ dài chấp nhận token thêm 5.9% và tăng tốc độ đầu ra (TPS) thêm 13.8%.

Về mặt lý thuyết kiến trúc, nghiên cứu "A Gated MLP Is a Mixture of Rank-1 Experts" chứng minh rằng lớp Gated MLP độ rộng $m$ chính là một trường hợp đặc biệt của MoE chứa $m$ chuyên gia hạng 1. Ngược lại, một lớp MoE có các chuyên gia là Gated MLP cũng có thể quy đổi về một Gated MLP rộng duy nhất. 

Để cải thiện khả năng truyền dữ liệu giữa các bước suy luận, kiến trúc Deep Latent State Propagation (DLSP) giới thiệu việc chuyển trực tiếp trạng thái ẩn liên tục từ đầu ra token trước sang đầu vào token sau. DLSP giúp giảm perplexity từ 10.5% đến 12.4% và cải thiện độ chính xác zero-shot mà không tốn thêm chi phí suy luận per-token. Trong khi đó, kiến trúc ATSA (Asymmetric Two-Sweep Architecture) chia quá trình xử lý làm hai lượt: Lượt 1 đọc toàn bộ $N$ token bằng bộ mã hóa lặp thời gian tuyến tính và duy trì bộ nhớ FP32; Lượt 2 chỉ tinh chỉnh các token mục tiêu.

Ở mảng tính toán thô, phương pháp B-PAC chứng minh khả năng huấn luyện các mạng cổng logic lên tới 10.24 triệu cổng trực tiếp trên không gian bit rời rạc {0, 1} mà không dùng số thực, giúp huấn luyện CIFAR-10 chỉ với 1.9 GB bộ nhớ GPU (hoặc 56 MB ở chế độ streaming). Cuối cùng, mô hình Spinner giải quyết hạn chế của Looped Transformers bằng cách trang bị bộ nhớ slot cập nhật qua GRU, con trỏ cross-attention và các cổng điều khiển residual, giữ ổn định tính toán khi lập kế hoạch dài hạn từ 5 đến 20 bước.

---

## Nguồn (6)
- [[2026-12-17_radar_Feeding_Draft_Models_Richer_Ta|Feeding Draft Models Richer Target Features: Sparse Feature Fusion and Slot Mixing for Speculative Decoding]] · [link](https://arxiv.org/abs/2612.23699) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_A_Gated_MLP_Is_a_Mixture_of_Ra|A Gated MLP Is a Mixture of Rank-1 Experts]] · [link](https://arxiv.org/abs/2612.23584) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Deep_Latent_State_Propagation_|Deep Latent State Propagation for Autoregressive Transformers]] · [link](https://arxiv.org/abs/2612.23076) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Decoupling_Sequence_Reading_fr|Decoupling Sequence Reading from Target-Selective Latent Recurrence via Asymmetric Two-Sweep Modelin]] · [link](https://arxiv.org/abs/2612.23081) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_B-PAC_Training_Ten_Million_Log|B-PAC: Training Ten Million Logic Gates Without Real Numbers]] · [link](https://arxiv.org/abs/2612.23184) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Light_the_Corners_Slot-Memorie|Light the Corners: Slot-Memories Control Information Highways over Loops]] · [link](https://arxiv.org/abs/2612.19736) · 📅 Tue, 15 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nguyên Lý Hoạt Động Của Kiến Trúc Transformer LLM]]