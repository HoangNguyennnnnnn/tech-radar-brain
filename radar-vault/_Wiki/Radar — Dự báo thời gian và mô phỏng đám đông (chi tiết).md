---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-10
status: draft
source_count: 2
---

# Dự báo thời gian và mô phỏng đám đông — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dự báo thời gian và mô phỏng đám đông]] · 2 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Hai ứng dụng mô phỏng thời gian và chuyển động thực tế:
1. **Hệ thống ETA của DoorDash**: Áp dụng kiến trúc hai lớp phân tách giữa mô hình dự báo chính xác (Base Model dùng FiLM) và chính sách kinh doanh (Decision Layer). Hệ thống sản xuất đầu ra xác suất, giúp cải thiện 37,6% độ nhất quán ETA trên toàn cầu và nâng cao chỉ số tổng giá trị đơn hàng (GOV).
2. **Mô phỏng đám đông ForCrowd**: Khác với các mô hình lực xã hội truyền thống chỉ dựa trên vị trí tức thời, ForCrowd dự báo quỹ đạo di chuyển của những người xung quanh, ước tính thời gian va chạm (TTC) và tính toán lực kháng cự mang tính chất đón đầu, giúp đạt hiệu năng mô phỏng đám đông dài hạn tối ưu trên các tập dữ liệu thực tế.

---

## Nguồn (2)
- [[2026-12-10_radar_Next-Generation_ETA_Prediction|Next-Generation ETA Prediction: Uncertainty-Aware Probabilistic Multi-Task Modeling for On-Demand Delivery]] · [link](https://arxiv.org/abs/2612.13759) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Forecast-Guided_Interaction_Fo|Forecast-Guided Interaction Forces for Crowd Simulation]] · [link](https://arxiv.org/abs/2612.14383) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
