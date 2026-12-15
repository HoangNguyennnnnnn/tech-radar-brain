---
type: note
aliases:
- weight-space programming
- chỉnh sửa trọng số
- model editing
- Keel
- knowledge editing
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-12-15'
---

# Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức

> 📈 Xu hướng · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Một hướng mới xuất hiện dày trong tháng: mô hình tiên phong đọc và viết lại trọng số của mạng khác mà không dùng gradient descent — sánh được [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] và in-context learning [[2026-11-24_radar_Weight-Space_Programming_Write|nguồn]]; mô hình ngôn ngữ tự viết lại trọng số của chính mình [[2026-11-21_radar_Language_Models_Can_Rewrite_Th|nguồn]].
- Ứng dụng sửa lỗi: Keel viết lại trọng số để chữa lỗi VLM nhỏ lặp vô tận ở chế độ thinking [[2026-11-21_radar_Keel_A_Frontier_Model_Teaches_|nguồn]]; Temporal Weight Surgery sửa lỗi gán thời điểm của mô hình video [[2026-11-27_radar_Temporal_Weight_Surgery_Repair|nguồn]]; agent chỉnh mô hình để thích ứng VLM sang miền mới [[2026-11-28_radar_Few-Shot_Adaptation_of_Vision-|nguồn]].
- Kiểm chứng đóng góp thật: tách phần do agent so với chỉnh ngẫu nhiên cùng dạng khi agent tỉa và chỉnh trọng số [[2026-11-27_radar_Scalpel_and_Brush_Pruning_and_|nguồn]]; LLM viết bộ phân loại dạng đóng trên encoder đóng băng [[2026-11-27_radar_Fine-Tuning_Without_Gradients_|nguồn]].
- Cùng kỹ thuật cũng dùng được để cấy [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] (TrojanMaxxing, xem chủ đề [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] và [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]]).
- Sửa tri thức tuần tự: tính tối ưu và ổn định của locate-then-edit [[2026-11-27_radar_Rethinking_Sequential_Locate-T|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức (chi tiết)|Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức — chi tiết]]

## Nguồn (8)
- [[2026-11-28_radar_Few-Shot_Adaptation_of_Vision-|Few-Shot Adaptation of Vision-Language Models via Agentic Model Editing]] · [link](https://arxiv.org/abs/2611.34036) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Temporal_Weight_Surgery_Repair|Temporal Weight Surgery: Repairing Video Grounding with LLM Editors]] · [link](https://arxiv.org/abs/2611.33339) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Scalpel_and_Brush_Pruning_and_|Scalpel and Brush: Pruning and Targeted Weight Editing of a Small Language Model by a Single LLM Agent]] · [link](https://arxiv.org/abs/2611.33426) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Rethinking_Sequential_Locate-T|Rethinking Sequential Locate-Then-Edit: Optimality and Stability]] · [link](https://arxiv.org/abs/2611.33692) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fine-Tuning_Without_Gradients_|Fine-Tuning Without Gradients? Closed-Form, LLM-Written Classifiers on a Frozen Encoder]] · [link](https://arxiv.org/abs/2611.33972) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Weight-Space_Programming_Write|Weight-Space Programming Writes In-Context Learning and Matches Fine-Tuning in Language Models]] · [link](https://arxiv.org/abs/2611.26841) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Language_Models_Can_Rewrite_Th|Language Models Can Rewrite Their Own Weights]] · [link](https://arxiv.org/abs/2611.21885) · 📅 Fri, 20 Nov 2026 16:29:06 +0000
- [[2026-11-21_radar_Keel_A_Frontier_Model_Teaches_|Keel: A Frontier Model Teaches a Vision-Language Model by Rewriting Its Weights]] · [link](https://arxiv.org/abs/2611.25257) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn]]
- [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình]]