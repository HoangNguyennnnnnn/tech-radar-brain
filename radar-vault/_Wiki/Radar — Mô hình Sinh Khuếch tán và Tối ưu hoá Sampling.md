---
type: note
aliases:
- AdaELF
- Continuous Diffusion
- C-Looped-DiTs
- Lévy Bridge
- Fractional Score
- Text-to-Image
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- AdaELF áp dụng cơ chế dừng sớm tự thích ứng dựa trên sự hội tụ ước lượng $\hat{x}_0$, giảm từ 79% đến 85% số lượt đánh giá hàm (NFE) trong mô hình khuếch tán văn bản không gian liên tục.
- C-Looped-DiTs nén các token hình ảnh trước các vòng lặp Transformer khuếch tán, giúp cắt giảm 40% chi phí tính toán khi sinh ảnh text-to-image.
- Xây dựng mô hình sinh cầu Lévy (Lévy Bridge Generative Models) ứng dụng toán tử [[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu|score]] phân số có thứ tự cho các quá trình ngẫu nhiên không phải Gaussian.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling (chi tiết)|Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling — chi tiết]]

## Nguồn (3)
- [[2026-12-17_radar_AdaELF_Adaptive_Sampling_for_E|AdaELF: Adaptive Sampling for Efficient Embedded Language Flows via Convergence-Aware Early Stopping and $\hat{x}_0$-Decoding]] · [link](https://arxiv.org/abs/2612.23806) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_C-Looped-DiTs_Compressed_Loope|C-Looped-DiTs: Compressed Looped Diffusion Transformers for Efficient Text-to-Image Synthesis]] · [link](https://arxiv.org/abs/2612.23492) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Fractional_Score_Probability_F|Fractional Score Probability Flows for L\'{e}vy Bridge Generative Models]] · [link](https://arxiv.org/abs/2612.23747) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)]]
- [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI]]
- [[Radar — Mô hình Sinh Flow Matching trong Khoa học Tự nhiên & Vũ trụ]]
- [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh]]
- [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive]]