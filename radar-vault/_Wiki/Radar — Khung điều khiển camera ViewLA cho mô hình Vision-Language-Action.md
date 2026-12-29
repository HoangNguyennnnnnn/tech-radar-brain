---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- ViewLA
- VLA Models
- Active Camera Control
- PreAlign
- ChunkAlign
- Robot Manipulation
updated: '2026-12-29'
status: draft
source_count: 1
---

# Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Đề xuất ViewLA, khung điều khiển camera chủ động giúp giữ nguyên hiệu năng mô hình VLA bị đóng băng (frozen) khi hình học camera thay đổi.
- Sử dụng robot làm điểm tham chiếu hình học để ước tính vị trí keypoint và hệ số hiệu chỉnh tiêu cự.
- Thực hiện điều khiển pan, tilt, zoom thông qua hai giai đoạn: PreAlign (trước thao tác) và ChunkAlign (trong khi thực thi).
- Phục hồi tỷ lệ thành công của robot từ 21.7 - 88.1% lên 92.6 - 96.2% dưới các nhiễu loạn xoay và tiêu cự.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action (chi tiết)|Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_ViewLA_Recovering_Frozen_VLA_P|ViewLA: Recovering Frozen VLA Performance through Active Camera Control]] · [link](https://arxiv.org/abs/2612.14488) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung bộ nhớ CrossMemVLA hỗ trợ mô hình Vision-Language-Action trong thao tác]]
- [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)]]
- [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA]]
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ]]
- [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA]]
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ (chi tiết)]]