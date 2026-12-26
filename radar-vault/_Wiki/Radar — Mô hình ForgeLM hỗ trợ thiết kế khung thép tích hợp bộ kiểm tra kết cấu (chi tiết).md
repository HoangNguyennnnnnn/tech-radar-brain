---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Mô hình ForgeLM hỗ trợ thiết kế khung thép tích hợp bộ kiểm tra kết cấu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình ForgeLM hỗ trợ thiết kế khung thép tích hợp bộ kiểm tra kết cấu]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Trong kỹ thuật xây dựng, các agent LLM thường tạo ra bản thiết kế vi phạm quy chuẩn an toàn mà không tự phát hiện được. [[Radar — Mô hình ForgeLM hỗ trợ thiết kế khung thép tích hợp bộ kiểm tra kết cấu|ForgeLM]] giải quyết bài toán này bằng cách đưa tri thức phân tích phần tử hữu hạn vào mô hình ngôn ngữ 8B. [[Radar — Mô hình ForgeLM hỗ trợ thiết kế khung thép tích hợp bộ kiểm tra kết cấu|ForgeLM]] hoạt động như một bộ sà lách kiểm tra độc lập: dự báo nhanh độ an toàn kết cấu và xác định điểm yếu của khung thép ngay trong quá trình sinh thiết kế. Sự kết hợp này giảm tải cho các phần mềm mô phỏng nặng nề, giúp quá trình tạo thiết kế vừa nhanh vừa đảm bảo tính khắt khe về an toàn kỹ thuật.

---

## Nguồn (1)
- [[2026-12-22_radar_ForgeLM_a_solver-grounded_lang|ForgeLM: a solver-grounded language model for steel frame design]] · [link](https://arxiv.org/abs/2612.29850) · 📅 Mon, 21 Dec 2026 00:00:00 -0500