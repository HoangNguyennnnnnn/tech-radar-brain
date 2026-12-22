---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- RoLT
- Robot Learning
- Text Supervision
- Vision Language Models
- Ramer-Douglas-Peucker
- LIBERO
updated: '2026-12-22'
status: draft
source_count: 1
---

# Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- RoLT chứng minh mô hình Thị giác-Ngôn ngữ (VLM) chuẩn có thể điều khiển robot hiệu quả bằng đầu ra văn bản thuần túy mà không cần các kiến trúc VLA phức tạp.
- Khắc phục 2 điểm nghẽn của phương pháp văn bản: mô hình hóa chi tiết không liên quan đến tác vụ và chỉ nhận đầu vào một mốc thời gian.
- Giải pháp của RoLT: dự đoán hành động thưa qua thuật toán Ramer-Douglas-Peucker và sử dụng đầu vào thị giác 2 mốc thời gian (2 time-step).
- Tỷ lệ thành công đạt 99.1% trên LIBERO, 88.9% trên RoboTwin 2.0 và 61.0% trên RoboCasa-GR1, vượt trội so với các mô hình VLA SOTA.
- Đạt tốc độ điều khiển tối đa 15-20 Hz, loại bỏ hoàn toàn thời gian robot đứng chờ (idle time).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên (chi tiết)|Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_RoLT_Robot_Learning_with_Text|RoLT: Robot Learning with Text]] · [link](https://arxiv.org/abs/2612.30082) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO]]
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]