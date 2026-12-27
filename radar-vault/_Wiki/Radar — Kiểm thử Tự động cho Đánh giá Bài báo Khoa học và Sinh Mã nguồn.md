---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- PreReviewBench
- NL2FullStack
- Micro-Perturb
- Peer Review AI
- Code Generation
updated: '2026-12-27'
status: draft
source_count: 3
---

# Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn

> 📄 Thông tin · 3 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- PreReviewBench đánh giá khả năng duyệt sơ bộ bài báo (desk screening) của LLM: đạt độ chính xác 96,5% với lỗi phạm vi ngành nhưng chỉ đạt 57,2% khi đánh giá chất lượng (caliber).
- Benchmark NL2FullStack kiểm thử các coding agent xây dựng ứng dụng Express/PostgreSQL từ yêu cầu tự nhiên; Claude Opus 4.8 dẫn đầu với tỉ lệ vượt qua 67,6%.
- Khung Micro-Perturb tự động tạo ra 5 dạng lỗi bảng-văn bản trong bài báo khoa học để thử nghiệm các mô hình Vision-Language (VLM).
- Thử nghiệm NL2FullStack cho thấy nguyên nhân thất bại chính của các agent lập trình là do tự ép buộc các ràng buộc quá nghiêm ngặt không có trong hợp đồng kỹ thuật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn (chi tiết)|Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn — chi tiết]]

## Nguồn (3)
- [[2026-12-09_radar_PreReviewBench_Benchmarking_LL|PreReviewBench: Benchmarking LLMs for Editorial Desk Screening in Scholarly Publishing]] · [link](https://arxiv.org/abs/2612.11746) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_NL2FullStack_Evaluating_Data_M|NL2FullStack: Evaluating Data Modeling and Full-Stack Application Generation from Natural Language]] · [link](https://arxiv.org/abs/2612.11756) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Micro-Perturb_An_Automated_Per|Micro-Perturb: An Automated Perturbation-Based Framework for Evaluating LLMs on Table-Text Weakness Detection]] · [link](https://arxiv.org/abs/2612.13188) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy]]
- [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra]]
- [[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt]]