---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Diffusion Transformers
- MMDiT
- SD3.5
- FLUX.1-dev
- Compositional Binding
updated: '2026-12-27'
status: draft
source_count: 1
---

# Mất ổn định kết hợp thuộc tính trong Diffusion Transformer

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Nghiên cứu sự suy giảm kết hợp thuộc tính - đối tượng trong các mô hình Multimodal Diffusion Transformers (MMDiTs) như SD3.5 và FLUX.1-dev.
- Sự kết hợp đúng giữa thuộc tính và đối tượng xuất hiện ở các giai đoạn tính toán sớm nhưng trở nên mất ổn định theo chiều sâu mô hình và thời gian khử nhiễu (denoising time).
- Đưa ra phương pháp điều hướng tại thời điểm kiểm thử (test-time steering) dựa trên sự tiến triển hình học biểu diễn nội tại.
- Cải thiện đáng kể tỷ lệ tạo ảnh đúng mô tả trên SD3.5 mà không cần huấn luyện lại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mất ổn định kết hợp thuộc tính trong Diffusion Transformer (chi tiết)|Mất ổn định kết hợp thuộc tính trong Diffusion Transformer — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Tracing_Compositional_Instabil|Tracing Compositional Instability: Temporal Dynamics of Attribute-Object Correspondence in Diffusion Transformers]] · [link](https://arxiv.org/abs/2612.31664) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh]]
- [[Radar — Bộ suy luận lại MCMC cho mô hình Discrete Diffusion]]