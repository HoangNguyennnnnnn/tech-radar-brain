---
aliases:
- CODE
- Knowledge Editing
- Causal Editing
- On-Policy Distillation
- Epistemic Dissonance
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-27'
---

# CODE: Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Chỉ ra hạn chế của phương pháp Ghi đè thực thể tĩnh (Static Fact Overwriting) cũ: gây ra "Dissonance tri thức" khiến mô hình tự phủ nhận thông tin mới cập nhật (tỷ lệ tự bác bỏ tới 95.6%).
- Chuyển đổi sang phương pháp Chỉnh sửa nhân quả (Causal Editing) giúp hạ tỷ lệ xung đột xuống 6.6%.
- Đề xuất khung CODE (Causal [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM|On-policy Distillation]] for Editing) kết hợp tạo kịch bản nhân quả và chắt lọc on-policy bất đối xứng.
- Thử nghiệm trên LLaMA-3.1 và Qwen-2.5: CODE đè nén tỷ lệ tự phủ nhận xuống 1.8% và đạt độ chính xác suy luận đa bước (multi-hop) tới 83.5%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — CODE- Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy (chi tiết)|CODE: Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_From_Fact_Overwriting_to_Causa|From Fact Overwriting to Causal Editing: Knowledge Evolution via On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2605.28303) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL]]
- [[Radar — Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer]]