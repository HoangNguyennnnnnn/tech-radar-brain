---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-12-15'
---

# Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

8 bài arXiv về việc để mô hình (hoặc agent) trực tiếp chỉnh trọng số của mô hình khác hay của chính nó.

- Thích ứng VLM few-shot sang miền mới bằng 'chỉnh sửa mô hình kiểu agent' thay cho quy trình thích ứng định sẵn. [[2026-11-28_radar_Few-Shot_Adaptation_of_Vision-|nguồn]]
- Temporal Weight Surgery: LLM đa dụng đọc trọng số và kích hoạt để sửa lỗi gán thời điểm của mô hình video–ngôn ngữ (tìm đúng khoảnh khắc nhưng ghi sai thời gian). [[2026-11-27_radar_Temporal_Weight_Surgery_Repair|nguồn]]
- '[[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn|Scalpel]] and Brush': một agent LLM tự cắt tỉa và chỉnh trọng số có mục tiêu cho mô hình ngôn ngữ nhỏ — tách phần đóng góp của agent so với chỉnh ngẫu nhiên cùng dạng. [[2026-11-27_radar_Scalpel_and_Brush_Pruning_and_|nguồn]]
- Xét lại 'locate-then-edit' tuần tự: tính tối ưu và độ ổn định khi cập nhật tri thức liên tục cho LLM. [[2026-11-27_radar_Rethinking_Sequential_Locate-T|nguồn]]
- [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|Fine-tune]] không cần gradient? LLM viết bộ phân loại dạng đóng đọc encoder đóng băng qua prompt kiểu cloze (weight-space programming). [[2026-11-27_radar_Fine-Tuning_Without_Gradients_|nguồn]]
- Weight-space programming viết ra được in-context learning và sánh ngang [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]]: mô hình tiên phong đọc, viết lại trọng số mạng khác không cần gradient descent. [[2026-11-24_radar_Weight-Space_Programming_Write|nguồn]]
- 'Language Models Can Rewrite Their Own Weights' (16/11/2026): mô hình ngôn ngữ tự viết lại được trọng số của chính mình. [[2026-11-21_radar_Language_Models_Can_Rewrite_Th|nguồn]]
- Keel: mô hình tiên phong 'dạy' VLM bằng cách viết lại trọng số — sửa lỗi VLM suy luận nhỏ (Qwen3.5) hay lặp vô tận ở chế độ thinking tới hết giới hạn token. [[2026-11-21_radar_Keel_A_Frontier_Model_Teaches_|nguồn]]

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