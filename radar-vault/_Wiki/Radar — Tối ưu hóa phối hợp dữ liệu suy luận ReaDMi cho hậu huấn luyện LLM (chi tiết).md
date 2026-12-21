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

# Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Trong giai đoạn hậu huấn luyện (post-training) LLM để giải quyết bài toán suy luận, việc pha trộn dữ liệu theo tỷ lệ nào vẫn là câu hỏi chưa có lời giải chuẩn xác. Khung giải pháp [[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM|ReaDMi]] mã hóa các thuộc tính dữ liệu (domain, độ dài các bước CoT) và thực hiện hơn 200 bài thử nghiệm quy mô nhỏ. Bằng cách huấn luyện một mô hình hồi quy trên kết quả proxy này, [[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM|ReaDMi]] tìm ra tỷ lệ trộn dữ liệu tối ưu từ tập dữ liệu [[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM|OpenThoughts-3]], nâng cao điểm số trên các bộ kiểm thử AIME, LiveCodeBench và GPQA. Tỷ lệ dữ liệu này chứng minh tính đóng góp hiệu quả khi mở rộng lên các mô hình quy mô lớn hơn.

---

## Nguồn (1)
- [[2026-12-10_radar_ReaDMi_Task-Aware_Optimization|ReaDMi: Task-Aware Optimization of Reasoning Data Mixtures for Large Language Model Post-Training]] · [link](https://arxiv.org/abs/2612.14277) · 📅 Thu, 10 Dec 2026 00:00:00 -0500