---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Code Selection
- Learned Evaluators
- LLM Judges
- Program Correctness
updated: '2026-12-27'
status: draft
source_count: 1
---

# Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đánh giá 6 bộ chấm điểm học máy (learned evaluators) và 27 cấu hình LLM judge trên 6.843 chương trình Python do 3 LLM sinh ra.
- Quy tắc kết hợp giữa tỷ lệ thành công của generator và trạng thái chạy code đạt độ chính xác lựa chọn 74.8%.
- Khi so sánh giải pháp từ 2 LLM có kích thước tương đồng, LLM judge vượt trội hơn hẳn các quy tắc kết hợp trên tập benchmark ngoài.
- Việc bổ sung điểm số của bộ đánh giá vào mô hình dự đoán giúp cải thiện khả năng phân biệt đúng/sai ở 45/47 cấu hình nhưng chỉ cải thiện khả năng lựa chọn ở 12 cấu hình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy (chi tiết)|Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Do_Learned_Correctness_Evaluat|Do Learned Correctness Evaluators Improve Cross-Generator Code Selection?]] · [link](https://arxiv.org/abs/2612.31789) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn]]
- [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra]]
- [[Radar — Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn]]