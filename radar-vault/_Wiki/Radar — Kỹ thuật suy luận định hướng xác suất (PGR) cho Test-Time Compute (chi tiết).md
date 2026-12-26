---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-22
---

# Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Kỹ thuật [[Radar — Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute|PGR]] ([[Radar — Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute|Probability-Guided Reasoning]]) mang lại cách tiếp cận mới cho việc mở rộng tính toán lúc suy luận ([[Radar — Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn|Test-Time Scaling]]). Thay vì bắt mô hình sinh ra toàn bộ chuỗi suy luận dài rồi mới bầu chọn đáp án, PGR liên tục đọc các xác suất nội tại để biết nhánh suy luận hiện tại có tiềm năng hay không. Nếu phát hiện nhánh suy luận đi vào bế tắc, PGR lập tức ngắt nhánh để tiết kiệm tài nguyên; ngược lại nếu phát hiện đáp án có xác suất đúng vượt trội, mô hình sẽ dừng sớm. Kỹ thuật này giúp nâng cao đáng kể độ chính xác toán học và phân tích ngữ cảnh dài với chi phí token tối ưu.

---

## Nguồn (1)
- [[2026-12-22_radar_Probability-Guided_Reasoning_A|Probability-Guided Reasoning: A New Elastic Test-Time Reasoning Paradigm]] · [link](https://arxiv.org/abs/2612.29759) · 📅 Mon, 21 Dec 2026 00:00:00 -0500