---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Higher-Order Confidence Intervals", "HOCI", "Benchmark Evaluation", "Variance Estimation"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Khung khoảng tin cậy bậc cao HOCI cho đánh giá LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất khung HOCI (Higher-Order Confidence Intervals) giúp đo lường sự biến động hiệu suất giữa các LLM trên các bộ benchmark với chi phí tính toán cực thấp.
- Chỉ cần lặp lại đánh giá trên một tập con ngẫu nhiên nhỏ $O(\sqrt{N})$ của bài kiểm tra để ước tính phương sai và độ lệch nội bộ.
- Đạt được độ thiếu hụt bao phủ ở mức $O(N^{-1})$ cho một mức tin cậy cố định.
- Cho khoảng tin cậy hẹp hơn và chính xác hơn các phương pháp cơ sở trong khi tiết kiệm tối đa ngân sách tính toán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung khoảng tin cậy bậc cao HOCI cho đánh giá LLM (chi tiết)|Khung khoảng tin cậy bậc cao HOCI cho đánh giá LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Higher-Order_Confidence_Interv|Higher-Order Confidence Intervals for Large Language Model Evaluation]] · [link](https://arxiv.org/abs/2612.40927) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
