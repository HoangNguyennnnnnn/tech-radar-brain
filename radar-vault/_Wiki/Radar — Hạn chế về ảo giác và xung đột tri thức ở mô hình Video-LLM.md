---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- VIKON
- Video-LLM
- Visual Hallucination
- Knowledge Conflict
- Video Understanding
updated: '2026-12-27'
status: draft
source_count: 1
---

# Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-04

## Vấn đề

- Các mô hình Video-LLM hiện tại phụ thuộc quá lớn vào bộ nhớ dữ liệu huấn luyện (parametric knowledge), dẫn đến việc phớt lờ các bằng chứng trực quan thực tế trong video khi xảy ra xung đột tri thức. · 🗓 2026-12-04
- Khoảng cách giữa các mô hình Video-LLM tiên tiến nhất và khả năng phân tích của con người còn rất lớn, chênh lệch hơn 30 điểm phần trăm trên bộ benchmark VIKON. · 🗓 2026-12-04
- Hơn 35% video ở các bộ dữ liệu đánh giá trước đây chứa các lỗi thiết kế làm ảnh hưởng trực tiếp đến khả năng trả lời chính xác. · 🗓 2026-12-04

## Điểm chính

- Giới thiệu VIKON, bộ benchmark đánh giá khả năng hiểu video dưới điều kiện xung đột giữa bằng chứng trực quan và tri thức thế giới có sẵn.
- VIKON gồm 467 cặp câu hỏi-đáp trên 212 tình huống thuộc 4 lĩnh vực: nhận thức chung, truyện kể, khoa học và thuật toán.
- Thử nghiệm trên 13 mô hình Video-LLM hàng đầu ghi nhận mức giảm hiệu năng nghiêm trọng khi tri thức tham số mâu thuẫn với video.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM (chi tiết)|Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-04_radar_Beyond_Visual_Hallucinations_B|Beyond Visual Hallucinations: Benchmarking Video Understanding via Knowledge Conflicts]] · [link](https://arxiv.org/abs/2612.03202) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế của Video-LLM trong tóm tắt bài giảng]]
- [[Radar — Nghiên cứu mô hình thị giác và biểu diễn dữ liệu]]
- [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số (chi tiết)]]