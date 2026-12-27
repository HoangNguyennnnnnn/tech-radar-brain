---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["GLUQuant", "DiffusionGemma-26B-A4B", "Quantization", "Mixture-of-Experts", "E8 Lattice"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Phương pháp lượng hóa 2-bit GLUQuant cho mô hình Diffusion MoE

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Trong mô hình DiffusionGemma-26B-A4B, các tham số expert chiếm 90.4% tham số văn bản và 45.7/50.5 GB bộ nhớ, là nút thắt bộ nhớ chính.
- Ngưỡng lượng hóa tối ưu không gây suy giảm tốc độ cho mô hình này được xác định là 2.07 bits.
- Đề xuất GLUQuant: Phân bổ bit không đồng đều dựa trên hình học kích hoạt của GLU (trọng số private nhận nhiều bit hơn trọng số shared).
- Sử dụng lưới E8 nested lattice để mã hóa phần dư mà không tốn thêm thông tin phụ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp lượng hóa 2-bit GLUQuant cho mô hình Diffusion MoE (chi tiết)|Phương pháp lượng hóa 2-bit GLUQuant cho mô hình Diffusion MoE — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_GLUQuant_Leveraging_Expert_Act|GLUQuant: Leveraging Expert Activation Geometry for 2-Bit Diffusion MoEs]] · [link](https://arxiv.org/abs/2612.40315) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
