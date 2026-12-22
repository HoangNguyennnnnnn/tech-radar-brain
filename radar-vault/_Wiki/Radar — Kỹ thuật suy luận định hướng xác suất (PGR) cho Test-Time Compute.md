---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Probability-Guided Reasoning
- PGR
- Test-Time Compute
- Answer Probability
- Path Probability
- Banking77
updated: '2026-12-22'
status: draft
source_count: 1
---

# Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- PGR là phương pháp điều hướng tài nguyên tính toán thời gian kiểm tra dựa trên 2 chỉ số xác suất trung gian: Xác suất Đáp án (Answer Probability) và Xác suất Nhánh suy luận (Path Probability).
- Cho phép cắt tỉa ứng viên sớm, dừng sớm khi xác suất đáp án cao, hoặc hủy nhánh suy luận khi xác suất nhánh thấp.
- Có khả năng tổng hợp và khôi phục đáp án đúng mà chưa từng xuất hiện hoàn chỉnh ở bất kỳ nhánh suy luận đã hoàn thành nào.
- Sử dụng mô hình đọc LoRA cổng nhẹ để điều chỉnh độ tin cậy xác suất khi các xác suất thô bị tự tin quá mức.
- Đạt độ chính xác ~95% trên Banking77 với mô hình Glimmer-30B (tăng 16 điểm phần trăm so với CoT đơn lượt); tăng hơn 10 điểm trên Muse Spark Open (816B).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute (chi tiết)|Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Probability-Guided_Reasoning_A|Probability-Guided Reasoning: A New Elastic Test-Time Reasoning Paradigm]] · [link](https://arxiv.org/abs/2612.29759) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn]]