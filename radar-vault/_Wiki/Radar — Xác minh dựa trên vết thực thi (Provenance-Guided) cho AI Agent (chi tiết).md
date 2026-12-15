---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Xác minh dựa trên vết thực thi (Provenance-Guided) cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xác minh dựa trên vết thực thi (Provenance-Guided) cho AI Agent]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Khi đồng nhất hóa hạ tầng harness, prompt và công cụ, các [[AI Agent]] thường mắc chung một điểm mù logic. Do đó, việc xếp nhiều agent cùng loại ra kiểm tra lẫn nhau (multi-agent panel) thường thất bại do agent kiểm tra lặp lại đúng lỗi của agent khởi tạo. Nghiên cứu đề xuất hệ thống xác minh động: dựa vào vết thực thi (execution trace) của agent ban đầu để chọn lựa một phương thức kiểm tra thứ hai khác biệt về bản chất. Bằng mô phỏng toán học, nghiên cứu xác định các ngưỡng hiệu quả để hệ thống điều hướng này vượt trội hơn các quy tắc phân bổ chuyên gia cố định.

---

## Nguồn (1)
- [[2026-12-10_radar_Choosing_the_Second_Check_Prov|Choosing the Second Check: Provenance-Guided Verification for AI Agents]] · [link](https://arxiv.org/abs/2612.13974) · 📅 Thu, 10 Dec 2026 00:00:00 -0500