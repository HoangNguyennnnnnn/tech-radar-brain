---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Option Rotation
- Vision-Language Models
- MedXpertQA-MM
- Qwen2.5-VL-3B
- Model Evaluation
updated: '2026-12-27'
status: draft
source_count: 1
---

# Tác động của kỹ thuật xoay đáp án (Option Rotation) trong VLM y tế

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Kỹ thuật xoay thứ tự đáp án trắc nghiệm (Option Rotation) và tổng hợp kết quả giúp nâng điểm đánh giá chung của mô hình VLM y tế (Qwen2.5-VL-3B) thêm 2.30 điểm phần trăm trên 2,000 câu hỏi MedXpertQA-MM.
- Tuy nhiên, việc tổng hợp này chỉ phục hồi được 70/242 trường hợp tri thức bị sụt giảm do tinh chỉnh, đồng thời làm mất đi 106 câu trả lời đúng mới học được.
- Trên 487 mục có sự thay đổi quyết định, việc tổng hợp làm mất 36 câu đúng so với thứ tự gốc nhưng cải thiện so với việc chọn ngẫu nhiên một thứ tự single-order.
- Gom nhóm 4 thứ tự xoay (bỏ qua thứ tự gốc) vẫn vượt điểm trung bình của từng thứ tự riêng lẻ 4.21 điểm.
- Nghiên cứu khuyến nghị cần báo cáo cả số lượng câu tăng/giảm chi tiết ở cấp độ câu hỏi thay vì chỉ báo cáo điểm tổng chung.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tác động của kỹ thuật xoay đáp án (Option Rotation) trong VLM y tế (chi tiết)|Tác động của kỹ thuật xoay đáp án (Option Rotation) trong VLM y tế — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Which_Answers_does_Option_Rota|Which Answers does Option Rotation fix? Reference-dependent Gains after Medical VLM Fine-tuning]] · [link](https://arxiv.org/abs/2612.29955) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế]]