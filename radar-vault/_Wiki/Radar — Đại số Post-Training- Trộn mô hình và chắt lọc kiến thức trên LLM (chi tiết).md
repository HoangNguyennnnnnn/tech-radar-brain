---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Đại số Post-Training: Trộn mô hình và chắt lọc kiến thức trên LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Thử nghiệm trên dòng Qwen3 (0.6B đến 8B), các tác giả xem xét các cập nhật post-training như các toán tử phụ thuộc trạng thái (state-dependent operators). Khi mô hình nhận tiến hóa, khoảng trống cơ hội mà mô hình giáo viên có thể dạy thu hẹp lại, trong khi năng lực riêng của mô hình nhận tăng lên. Do đó, việc chắt lọc từ các mô hình đồng cấp dễ làm mất đi các kỹ năng mà mô hình nhận tự phát triển, trong khi phương pháp trung bình trọng số giúp bảo tồn các kỹ năng này tốt hơn.

---

## Nguồn (1)
- [[2026-12-15_radar_The_Arithmetic_of_LLM_Post-Tra|The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient]] · [link](https://arxiv.org/abs/2612.17722) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
