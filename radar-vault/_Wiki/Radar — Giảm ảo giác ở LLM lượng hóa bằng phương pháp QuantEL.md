---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- QuantEL
- Quantization
- Hallucination Mitigation
- Activation Editing
- DHS
- QDC
updated: '2026-12-21'
status: draft
source_count: 1
---

# Giảm ảo giác ở LLM lượng hóa bằng phương pháp QuantEL

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- QuantEL là phương pháp chỉnh sửa kích hoạt (activation editing) giúp khắc phục hiện tượng ảo giác gia tăng trên các mô hình LLM đã nén lượng hóa (quantized LLMs).
- Tích hợp 2 kỹ thuật: Chọn đầu chú ý nhận biết suy thoái (DHS) và Bù đắp suy thoái dựa trên lượng hóa (QDC).
- Khắc phục nhược điểm của các phương pháp cũ vốn chọn đầu chú ý (head) để chỉnh sửa chỉ dựa trên độ chính xác probe mà bỏ qua mất mát do lượng hóa.
- Tăng tới 26.1% chỉ số True*Info trên bộ kiểm thử TruthfulQA với chi phí tính toán phát sinh không đáng kể.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giảm ảo giác ở LLM lượng hóa bằng phương pháp QuantEL (chi tiết)|Giảm ảo giác ở LLM lượng hóa bằng phương pháp QuantEL — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_QuantEL_Quantization-Informed_|QuantEL: Quantization-Informed Activation Editing Localization for Hallucination Mitigation in Quantized LLMs]] · [link](https://arxiv.org/abs/2612.17917) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI]]