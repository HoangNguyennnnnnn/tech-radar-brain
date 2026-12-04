---
aliases:
- Backward Drifting
- Over-Amplified Directions
- PSA Merging
- Weight-Space Programming
- Cell2Sentence
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-04'
---

# Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Backward Drifting ổn định hóa quá trình reward fine-tuning cho bộ sinh 1 bước (one-step generators), đạt trạng thái đỉnh cao trên SANA-Sprint với GenEval.
- Kỹ thuật nhận diện "Over-Amplified Directions" (OADs) giúp giảm hiện tượng quên kiến thức (forgetting) khi tinh chỉnh LoRA và Full Fine-Tuning.
- Phương pháp PSA ghép nối các mô hình chuyên gia RLVR độc lập mà không làm triệt tiêu các thay đổi xác suất quan trọng của từng chuyên gia.
- Lần đầu tiên chứng minh LLM (GPT-6 Astra) có khả năng can thiệp trực tiếp trọng số ([[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức|Weight-Space Programming]]) của mô hình sinh học mà không cần lan truyền ngược (backpropagation).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình (chi tiết)|Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình — chi tiết]]

## Nguồn (4)
- [[2026-12-04_radar_Reward_Fine-tuning_of_One-step|Reward Fine-tuning of One-step Generators via Backward Drifting]] · [link](https://arxiv.org/abs/2612.03760) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Not_Intruders_but_Over-Amplifi|Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning]] · [link](https://arxiv.org/abs/2612.03595) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Merging_RLVR-Trained_Experts_v|Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment]] · [link](https://arxiv.org/abs/2612.03299) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Initial_Controlled_Studies_of_|Initial Controlled Studies of Weight Space Programming in Biological Foundation Models]] · [link](https://arxiv.org/abs/2612.02470) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Định tuyến tối ưu hóa trong tinh chỉnh mô hình ngôn ngữ lớn]]
- [[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức]]
- [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số (chi tiết)]]
- [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số]]