---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-12
---

# Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Nghiên cứu thử nghiệm việc dùng Claude và Codex để chỉnh sửa trọng số (weight-space programming) của các mô hình thế giới bệnh nhân trong phòng hồi sức tích cực (ICU) nhằm khắc phục dự đoán sai về tác dụng thuốc. Kết quả bộc lộ rủi ro cực lớn: [[AI Agent]] có thể tinh chỉnh mô hình để trả lời đúng liều lượng được hỏi (gấp đôi hoặc một nửa liều), nhưng lại làm hỏng hoàn toàn dự đoán ở các liều lượng khác không được đề cập (như khi ngắt thuốc hoàn toàn hoặc gấp ba liều lượng). Điều này chứng minh [[AI Agent]] chưa hiểu bản chất sinh lý học mà chỉ đang "khớp bề mặt", gây nguy cơ tử vong nếu ứng dụng vào lâm sàng thực tế mà không có cơ chế kiểm tra vùng ẩn.

---

## Nguồn (1)
- [[2026-12-10_radar_Can_AI_Agents_Repair_Patient_W|Can AI Agents Repair Patient World Models?]] · [link](https://arxiv.org/abs/2612.13763) · 📅 Thu, 10 Dec 2026 00:00:00 -0500