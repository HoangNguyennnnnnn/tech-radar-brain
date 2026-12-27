---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# CODE: Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — CODE- Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Khi cập nhật một tri thức mới vào LLM, việc gán ép một thực thể đơn lẻ thường khiến mô hình bị mâu thuẫn với các tri thức cũ có liên quan. CODE giải quyết triệt để vấn đề này bằng cách đưa tri thức mới dưới dạng văn cảnh nhân quả logic, sau đó chắt lọc vào tham số mô hình. Nhờ đó, LLM không chỉ ghi nhớ thực thể mới mà còn tự điều chỉnh toàn bộ các mối quan hệ logic liên quan một cách nhất quán.

---

## Nguồn (1)
- [[2026-12-27_radar_From_Fact_Overwriting_to_Causa|From Fact Overwriting to Causal Editing: Knowledge Evolution via On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2605.28303) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
