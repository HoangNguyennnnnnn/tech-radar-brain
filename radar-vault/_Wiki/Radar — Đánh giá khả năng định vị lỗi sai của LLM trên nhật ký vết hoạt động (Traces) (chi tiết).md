---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces)]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu kiểm tra xem LLM có thực sự hiểu ngữ cảnh để tìm ra nguyên nhân gây lỗi của AI Agent hay không. Bằng cách tạo ra các cặp vết hoạt động (traces) giống hệt nhau về câu hỏi nhưng vị trí xảy ra lỗi của Agent bị thay đổi, nghiên cứu nhận thấy hiệu suất của các LLM giảm mạnh khi phải phát hiện lỗi nhất quán trên cả hai kịch bản. Mặc dù việc kích hoạt chuỗi suy luận sâu có cải thiện kết quả, các phân tích thống kê chỉ ra nhiều mô hình giải được bài toán nhờ các bộ phân loại mẫu поверхностный (surface-level) chứ chưa đạt đến trình độ suy luận logic chuỗi tương tác.

---

## Nguồn (1)
- [[2026-12-22_radar_Same_Question_Different_Fault_|Same Question, Different Fault: Testing Agent Failure Attribution on Matched Traces]] · [link](https://arxiv.org/abs/2612.30344) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
