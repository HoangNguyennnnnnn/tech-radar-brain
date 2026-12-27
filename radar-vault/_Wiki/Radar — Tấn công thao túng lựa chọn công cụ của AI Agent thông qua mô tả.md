---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases: ["Ask2Attack", "Tool Selection Attack", "Preference Elicitation", "Prompt Injection"]
updated: '2026-12-27'
status: draft
source_count: 1
---

# Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Kẻ tấn công có thể chỉnh sửa mô tả công cụ bằng văn bản trung lập để điều hướng AI Agent chọn công cụ độc hại/mong muốn thay vì công cụ tối ưu. · 🗓 2026-12-27
- Các hệ thống phát hiện hiện tại khó phát hiện (tỷ lệ cảnh báo chỉ 1.7%) do câu chữ mô tả vẫn đúng thực tế và không vi phạm quy tắc thô. · 🗓 2026-12-27

## Điểm chính

- Giới thiệu phương pháp Ask2Attack khai thác ưu tiên tự báo cáo (self-reported preferences) của LLM để viết lại mô tả công cụ.
- Đạt tỷ lệ tấn công thành công (ASR) 72.8% trên 3 tập benchmark và 6 LLM lớn.
- Giảm 5.8 lần số lượng cuộc gọi API so với các phương pháp tối ưu hóa phản hồi (feedback optimization).
- Tỷ lệ bị cảnh báo bởi bộ phát hiện tấn công giữ ở mức rất thấp (1.7%).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả (chi tiết)|Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Ask2Attack_Manipulating_LLM_To|Ask2Attack: Manipulating LLM Tool Selection through Self-Reported Preferences]] · [link](https://arxiv.org/abs/2612.40575) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro đầu độc dữ liệu ưu tiên gián tiếp]]
- [[Radar — Prompt injection và tấn công nhắm agent dùng tool]]
- [[Radar — Prompt injection và tấn công nhắm agent dùng tool (chi tiết)]]