---
aliases:
- Fast Weight External Memory
- Linear Attention
- Selective Memory
- RWKV-7
- Qwen3.5
- FWEM
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-18
---

# Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Fast Weight External Memory (FWEM) bổ sung bộ nhớ ngoài dựa trên trọng số nhanh cho LLM, giúp truy xuất thông tin dài hạn với bộ nhớ cố định (constant-memory).
- Các mô hình chú ý tuyến tính (Linear Attention) như [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|RWKV-7]] và Qwen3.5 bị giảm khả năng khôi phục thông tin khi câu hỏi được đặt trước đoạn văn bản chứa ngữ cảnh.
- Tinh chỉnh LoRA trên dữ liệu "câu hỏi đặt trước" giúp đảo ngược hạn chế trên, kích hoạt cơ chế bộ nhớ chọn lọc (selective memory).
- Kỹ thuật bộ nhớ chọn lọc giúp mô hình tự động xóa, ghi và suy giảm thông tin tùy thuộc vào độ liên quan của câu hỏi vượt xa chiều dài ngữ cảnh huấn luyện gốc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ (chi tiết)|Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (2)
- [[2026-12-18_radar_Knowing_the_Questions_before_t|Knowing the Questions before the Exam: Enabling Selective Memory in Linear Attention Layers]] · [link](https://arxiv.org/abs/2612.25687) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Fast_Weight_External_Memory|Fast Weight External Memory]] · [link](https://arxiv.org/abs/2612.27029) · 📅 Thu, 17 Dec 2026 00:00:00 -0500