---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Tối ưu hóa nhiều mục tiêu bằng học tăng cường PowerRL — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa nhiều mục tiêu bằng học tăng cường PowerRL]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Khi huấn luyện LLM đạt nhiều mục tiêu xung đột nhau (như độ chính xác cao vs chi phí thấp, hoặc độ an toàn vs độ chi tiết), việc cộng các điểm thưởng theo tỷ lệ tuyến tính thường khiến gradient bị triệt tiêu ở các mục tiêu yếu. [[Radar — Tối ưu hóa nhiều mục tiêu bằng học tăng cường PowerRL|PowerRL]] áp dụng lý thuyết toán học về hàm lũy thừa lõm, tạo ra động lực thưởng tăng mạnh khi một chỉ số bị tụt lại phía sau. Nhờ đó, một mô hình duy nhất có thể linh hoạt điều chỉnh hành vi theo các mức ưu tiên khác nhau của người dùng ngay tại thời điểm thực thi.

---

## Nguồn (1)
- [[2026-12-15_radar_Learning_Controllable_Trade-of|Learning Controllable Trade-offs in Language Models]] · [link](https://arxiv.org/abs/2612.17821) · 📅 Mon, 14 Dec 2026 00:00:00 -0500