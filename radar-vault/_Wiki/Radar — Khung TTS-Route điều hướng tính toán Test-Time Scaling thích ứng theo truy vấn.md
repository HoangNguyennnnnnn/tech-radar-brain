---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- TTS-Route
- Test-Time Scaling
- Query-Adaptive
- TTS-Router
- TTS-Planner
- Verifier Feedback
updated: '2026-12-22'
status: draft
source_count: 1
---

# Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- TTS-Route giải quyết bài toán phân bổ tài nguyên tính toán động (Test-Time Scaling) theo từng truy vấn thay vì áp dụng đồ thị cố định cho toàn bộ tác vụ.
- Kết hợp bộ điều hướng TTS-Router (ước tính xác suất thành công của từng hành động) và bộ lập kế hoạch TTS-Planner (dựng đồ thị TTS trực tiếp dựa trên phản hồi của bộ kiểm tra).
- Đồ thị TTS linh hoạt thay đổi dựa trên chất lượng phản hồi trong quá trình chạy (runtime response quality).
- Đạt sự cân bằng tối ưu nhất giữa độ chính xác và chi phí tính toán trên 3 bộ dữ liệu thử nghiệm.
- Khả năng tổng quát hóa tốt sang các ngân sách hạn chế về tài chính (tiền mặt) hoặc các mô hình ngoài phân phối.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn (chi tiết)|Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_TTS-Route_Query-Adaptive_Test-|TTS-Route: Query-Adaptive Test-Time Scaling Graphs on the Fly]] · [link](https://arxiv.org/abs/2612.29495) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT)]]
- [[Radar — Kỹ thuật suy luận định hướng xác suất (PGR) cho Test-Time Compute]]