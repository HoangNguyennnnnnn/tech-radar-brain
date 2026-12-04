---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-04
---

# Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM]] · 1 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nghiên cứu chỉ ra rằng nhiều bài kiểm tra [[Radar — Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM|Video-LLM]] hiện nay chưa phân biệt được liệu mô hình thực sự "hiểu" video hay chỉ đang suy luận dựa trên tri thức đã học thuộc. Bộ benchmark VIKON được xây dựng bằng cách tạo ra các video phản thực tế thông qua xung đột tri thức mà không làm suy giảm chất lượng hình ảnh hay tạo ra các chi tiết ảo giác không hợp lý. Khi đánh giá 13 mô hình Video-LLM tiên tiến nhất, kết quả cho thấy các mô hình liên tục ưu tiên câu trả lời dựa trên tri thức có sẵn thay vì tin vào bằng chứng rõ ràng diễn ra trong video, khiến hiệu năng kém con người tới hơn 30 điểm phần trăm.

---

## Nguồn (1)
- [[2026-12-04_radar_Beyond_Visual_Hallucinations_B|Beyond Visual Hallucinations: Benchmarking Video Understanding via Knowledge Conflicts]] · [link](https://arxiv.org/abs/2612.03202) · 📅 Thu, 03 Dec 2026 00:00:00 -0500