---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Instruction Leakage", "Text Editing Benchmark", "Stylometric Representation", "Template Transfer"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Hiện tượng rò rỉ mẫu chỉ dẫn trong đánh giá chỉnh sửa văn bản AI

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đánh giá 8 phương pháp biểu diễn stylometric, từ vựng và nơ-ron trên 273.418 biên tập GEN.
- Đánh giá tiêu chuẩn trùng lặp mẫu chỉ dẫn (instruction template) giữa tập huấn luyện và thử nghiệm làm phóng đại năng lực thực tế của mô hình.
- Việc giữ lại mẫu chỉ dẫn riêng (holding out templates) làm giảm một nửa hiệu suất từ vựng và thu hẹp khoảng cách giữa các phương pháp từ 0.304 xuống 0.060 macro-F1.
- Khuyến nghị áp dụng giao thức đánh giá không trùng lặp mẫu (template-disjoint evaluation) cho các benchmark chỉnh sửa văn bản.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiện tượng rò rỉ mẫu chỉ dẫn trong đánh giá chỉnh sửa văn bản AI (chi tiết)|Hiện tượng rò rỉ mẫu chỉ dẫn trong đánh giá chỉnh sửa văn bản AI — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Measuring_the_Edit_Not_the_Doc|Measuring the Edit, Not the Document: Instruction Leakage in the Evaluation of AI Text Editing]] · [link](https://arxiv.org/abs/2612.31887) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
