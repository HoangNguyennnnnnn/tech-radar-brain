---
aliases:
- LD-SFT
- Lie-Detector SFT
- Confidence Calibration
- Next-Token Probabilities
- Reasoning Models
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-23'
---

# Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM|LD-SFT]] (Lie-Detector SFT) sử dụng xác suất token tiếp theo (next-token probabilities) làm tín hiệu vi phân trực tiếp để ước tính độ tin cậy của LLM suy luận.
- Thay thế các phương pháp phức tạp như RLCR vốn bắt mô hình tự diễn giải độ không chắc chắn bằng ngôn ngữ tự nhiên.
- Giảm từ 4.5x đến 20.2x giờ tính toán GPU và giảm từ 7.8x đến 24.5x số lượng token huấn luyện trên các bộ dữ liệu BoolQ, LogiQA 2.0, HotpotQA.
- Đạt điểm Brier (đo lường sai số độ tin cậy) thấp hơn đáng kể trong khi giữ nguyên 100% độ chính xác suy luận gốc của mô hình đóng băng khi kết hợp sau GRPO.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT (chi tiết)|Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Logits_Dont_Lie_Simple_Supervi|Logits Don't Lie: Simple Supervision Rapidly Calibrates Reasoning Models]] · [link](https://arxiv.org/abs/2612.18000) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM]]
- [[Radar — Công nghệ tạo mã nguồn và thực thi lập trình tự chứng thực của LLM]]
- [[Radar — Khung xác thực tin tức web PA-FC dựa trên thông tin nguồn và dòng dữ liệu]]
- [[Radar — Phương pháp Verification of Thoughts kiểm chứng đầu ra LLM]]