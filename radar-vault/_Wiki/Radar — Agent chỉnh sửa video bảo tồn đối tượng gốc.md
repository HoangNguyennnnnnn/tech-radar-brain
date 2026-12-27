---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Video Editing
- LLM Agent
- Preservation-Aware
- Video Matte
- InstructPix2Pix
updated: '2026-12-27'
status: draft
source_count: 1
---

# Agent chỉnh sửa video bảo tồn đối tượng gốc

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Giới thiệu agent LLM cỡ nhỏ chuyên chỉnh sửa video theo câu lệnh văn bản với cơ chế chủ động bảo toàn vùng không cần sửa.
- Sử dụng mô hình ngôn ngữ mở để chuyển câu lệnh thành kế hoạch cấu trúc gồm: thao tác, vùng giữ nguyên và nội dung thay đổi.
- Áp dụng kỹ thuật tách lớp video ưu tiên màu sắc (color-first video matte) để ghép nối đối tượng gốc mà không đưa qua mô hình sinh.
- Đạt chỉ số PSNR 54.2 dB cho vùng chủ thể so với 15.7 dB – 16.2 dB của phương pháp InstructPix2Pix.
- Giảm 42% lỗi biên (edge error) so với việc sử dụng mô hình RVM tinh chỉnh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent chỉnh sửa video bảo tồn đối tượng gốc (chi tiết)|Agent chỉnh sửa video bảo tồn đối tượng gốc — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Keep_Me_Change_the_Scene_A_Pre|Keep Me, Change the Scene: A Preservation-Aware LLM Agent for Prompt-Driven Video Editing]] · [link](https://arxiv.org/abs/2612.31894) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — MambaSEE- Khôi phục độ sáng video qua cảm biến sự kiện]]
- [[Radar — MambaSEE- Khôi phục độ sáng video qua cảm biến sự kiện (chi tiết)]]