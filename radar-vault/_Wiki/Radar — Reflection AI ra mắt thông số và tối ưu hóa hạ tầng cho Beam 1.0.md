---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Reflection AI
- Beam 1.0
- NVFP4
- FP8
- Nvidia B300
updated: '2027-01-01'
status: draft
source_count: 1
---

# Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Mô hình Beam 1.0 sở hữu tổng cộng 501,3 tỷ tham số với 23,4 tỷ tham số kích hoạt (active parameters).
- Định dạng lượng hóa NVFP4 giảm dung lượng tệp trọng số xuống ~274 GiB, cho phép vận hành trên 4 GPU Nvidia B300.
- NVFP4 giúp tăng tốc độ giải mã tham lam (greedy decode) từ 1,96 đến 3,03 lần; dung lượng xử lý yêu cầu 75K token tăng từ 44 lên 150.
- Điểm đánh giá benchmark trung vị của NVFP4 giữ được 98,98% so với bản gốc BF16 (bản FP8 giữ được 99,93%).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0 (chi tiết)|Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0 — chi tiết]]

## Nguồn (1)
- [[2026-12-29_radar_Reflection_AI_details_Beam_10_|Reflection AI details Beam 1.0 inference gains and serving trade‑offs]] · [link](https://digestai.news/story/reflection-ai-details-beam-1-0-inference-gains-and-serving-tradeoffs?utm_source=rss) · 📅 Mon, 28 Dec 2026 17:42:05 GMT

## Liên quan
- [[Radar — Mô hình Nền tảng Siêu thưa Trọng số Mở River-1-Base]]
- [[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số (chi tiết)]]
- [[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số]]