---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Rare Failure Modes", "Agreement Rule", "Field Reports", "Classifier", "LLM Hybrid"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Phương pháp phân loại chế độ hỏng hóc hiếm bằng sự đồng thuận giữa Classifier

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất quy tắc đồng thuận (agreement rule) để gán mã lỗi hiếm trong báo cáo sự cố kỹ thuật (thiết bị y tế và hàng không).
- Quy tắc: Mã lỗi hiếm chỉ được chấp nhận nếu nó đứng đầu danh sách mã hiếm trong top 5 của bộ phân loại (classifier) VÀ đồng thời được LLM độc lập gọi tên.
- Thử nghiệm trên 1.5 triệu báo cáo sự cố từ tháng 1/2025 đến 10/2026.
- Giúp định danh chính xác mã lỗi hiếm cao gấp 1.4 đến 2.4 lần so với dùng bộ phân loại đơn lẻ, không làm tăng cảnh báo giả.
- Chỉ cần gọi LLM trên 0.65% đến 3.7% tổng số báo cáo, giúp tiết kiệm chi phí tính toán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp phân loại chế độ hỏng hóc hiếm bằng sự đồng thuận giữa Classifier (chi tiết)|Phương pháp phân loại chế độ hỏng hóc hiếm bằng sự đồng thuận giữa Classifier — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Coding_rare_failure_modes_in_f|Coding rare failure modes in field reports when a fine-tuned classifier and a large language model agree]] · [link](https://arxiv.org/abs/2612.40128) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
