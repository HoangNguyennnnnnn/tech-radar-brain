---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["LLaMA 3.2 11B Vision", "QLoRA", "Serbian Language Adaptation", "Question Answering"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Thích ứng mô hình LLaMA 3.2 cho tiếng Serbia và Hỏi-Đáp

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Huấn luyện thích ứng 2 giai đoạn hiệu quả tham số cho LLaMA 3.2 11B Vision trên tiếng Serbia (thực hiện hoàn toàn trên 1 GPU 40GB).
- Giai đoạn 1: Huấn luyện adapter ngôn ngữ tiếng Serbia bằng QLoRA trên kho ngữ liệu web và tài liệu học thuật.
- Giai đoạn 2: Xếp chồng adapter QA chuyên biệt được tinh chỉnh từ tập dịch Natural Questions.
- Adapter ngôn ngữ giúp tăng 10 điểm phần trăm trên benchmark ngữ pháp Cloze-style.
- Mô hình xếp chồng giúp tăng hiệu suất QA ngoài miền lên tới 39.08% điểm F1, 4.31% BERTScore và 29.35% ROUGE-L.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thích ứng mô hình LLaMA 3.2 cho tiếng Serbia và Hỏi-Đáp (chi tiết)|Thích ứng mô hình LLaMA 3.2 cho tiếng Serbia và Hỏi-Đáp — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Efficient_Serbian_Language_and|Efficient Serbian Language and Question Answering Adaptation of LLaMA 3.2 model]] · [link](https://arxiv.org/abs/2612.32210) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
