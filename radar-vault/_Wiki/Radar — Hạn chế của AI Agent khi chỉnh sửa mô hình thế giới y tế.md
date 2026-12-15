---
type: note
aliases:
- Patient World Models
- Weight-Space Programming
- Claude
- Codex
- Clinical AI
- Log Loss
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-16'
---

# Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Vấn đề

- [[AI Agent]] (Claude, Codex) khi sửa trọng số mô hình thế giới bệnh nhân y tế (weight-space programming) có thể sửa đúng câu hỏi được yêu cầu nhưng lại làm hỏng các dự đoán ở những kịch bản không được hỏi. · 🗓 2026-12-12
- Tất cả các bài nộp chỉnh sửa từ AI (kể cả kịch bản tham chiếu) đều thất bại khi dừng đột ngột thuốc Insulin, và 19/20 bài nộp thất bại khi tăng gấp ba liều lượng Insulin. · 🗓 2026-12-12
- 6/17 bài nộp vượt qua kiểm tra độ khớp (fit check) nhưng lại làm tăng tổn thất log loss tổng thể của mô hình vượt quá độ lệch hạt giống huấn luyện ban đầu. · 🗓 2026-12-12

## Điểm chính

- Kiểm thử năng lực chỉnh sửa mô hình dự đoán tác dụng thuốc (Insulin, Norepinephrine) trong phòng chăm sóc tích cực (ICU) giả lập.
- Chỉ 2/23 bài nộp của AI đạt khoảng tin cậy 95% sát với thực tế khi nhân đôi liều Insulin (cả 2 đều từ Claude).
- Khẳng định các điều chỉnh mô hình y tế phải được chấm điểm với dữ liệu thực tế ở những vùng câu hỏi AI không được yêu cầu nhìn vào.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế (chi tiết)|Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Can_AI_Agents_Repair_Patient_W|Can AI Agents Repair Patient World Models?]] · [link](https://arxiv.org/abs/2612.13763) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Vấn đề và Thách thức trong triển khai AI]]
- [[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn]]
- [[Radar — Dữ liệu lâm sàng và AI điều trị — xạ trị, insulin, hồ sơ bệnh án]]
- [[Radar — Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI]]