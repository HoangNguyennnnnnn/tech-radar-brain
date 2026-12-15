---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Đánh giá tính đa dạng và độ chính xác của kỹ thuật Multi-Candidate Verbalization — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá tính đa dạng và độ chính xác của kỹ thuật Multi-Candidate Verbalization]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Sau giai đoạn tinh chỉnh căn chỉnh (alignment), các LLM thường có xu hướng hội tụ về một vài kiểu trả lời chuẩn mực, dẫn đến lo ngại về suy giảm tri thức và thiếu đa dạng. Các kỹ thuật như MCV ép mô hình đưa ra nhiều ứng viên đáp án cùng lúc. Tuy nhiên, nghiên cứu chứng minh việc tăng độ đa dạng bề mặt này không đồng nghĩa với việc mô hình truy xuất đúng phân phối tri thức nội bộ. Sự lệch pha giữa xác suất diễn giải ra ngoài và xác suất token nội bộ cho thấy [[Radar — Đánh giá tính đa dạng và độ chính xác của kỹ thuật Multi-Candidate Verbalization|MCV]] cần được sử dụng cẩn trọng khi dùng làm thước đo đánh giá nhận thức mô hình.

---

## Nguồn (1)
- [[2026-12-15_radar_Multi-Candidate_Verbalization_|Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse]] · [link](https://arxiv.org/abs/2612.18153) · 📅 Mon, 14 Dec 2026 00:00:00 -0500