---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Post-Training
- Model Merging
- On-Policy Distillation
- RLVR
- Moving Recipient
- Qwen3
updated: '2026-12-18'
status: draft
source_count: 1
---

# Đại số Post-Training: Trộn mô hình và chắt lọc kiến thức trên LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Nghiên cứu cách chuyển giao cập nhật Post-Training (RLVR hoặc Distillation) giữa các dòng mô hình cùng gốc nhưng khác seed.
- Phép cộng trực tiếp (direct addition) phụ thuộc mạnh vào độ chín của mô hình nhận: cải thiện mô hình sớm nhưng làm suy giảm mô hình đã tiến hóa sâu.
- Khi cộng trực tiếp gây hại, trung bình trọng số (weight averaging) vượt trội hơn chắt lọc ngang hàng (peer distillation) và tương đương TIES merging.
- Chắt lọc từ giáo viên lớn hơn vẫn giữ được tính cạnh tranh cao khi mô hình nhận đã trưởng thành.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM (chi tiết)|Đại số Post-Training: Trộn mô hình và chắt lọc kiến thức trên LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_The_Arithmetic_of_LLM_Post-Tra|The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient]] · [link](https://arxiv.org/abs/2612.17722) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM]]
- [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]]
- [[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM]]
- [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số]]