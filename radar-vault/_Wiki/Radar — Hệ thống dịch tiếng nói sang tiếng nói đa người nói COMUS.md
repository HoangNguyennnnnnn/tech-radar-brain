---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["COMUS", "Speech-to-Speech Translation", "Qwen3-Omni", "SODA-SoulX", "Multi-Talker", "BiCodec"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Hệ thống dịch tiếng nói sang tiếng nói đa người nói COMUS

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Khung COMUS cho phép dịch tiếng nói sang tiếng nói (S2ST) end-to-end đa người nói trong ngữ cảnh hội thoại thực tế.
- Xây dựng dựa trên Qwen3-Omni, áp dụng cơ chế tự hồi quy để dự đoán đồng thời luồng văn bản, nhãn người nói và token âm thanh BiCodec.
- Ra mắt bộ dữ liệu SODA-SoulX gồm khoảng 26.000 giờ dữ liệu tiếng nói hội thoại song ngữ Anh - Trung có tính nhất quán về người nói.
- Đạt chỉ số ASR-BLEU gán nhãn người nói 31.9 (Anh-Trung) và 20.4 (Trung-Anh) trên bộ dữ liệu AMI và AliMeeting, vượt trội so với các hệ thống phân tầng (cascaded).
- Duy trì hiệu quả dịch thuật tốt trong môi trường có tiếng ồn và tiếng nói đè lên nhau (overlapping speech).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống dịch tiếng nói sang tiếng nói đa người nói COMUS (chi tiết)|Hệ thống dịch tiếng nói sang tiếng nói đa người nói COMUS — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Towards_End-to-End_Conversatio|Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation]] · [link](https://arxiv.org/abs/2612.30247) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
