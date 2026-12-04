---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn]] · 1 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nghiên cứu tiến hành 960 cuộc gọi API tới [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|GPT-5.6]] Luna, [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|Claude Sonnet 5.5]], Gemini 3.6 Flash và DeepSeek V4 Flash dựa trên 12 chủ đề tìm kiếm hàng đầu năm 2025 tại Brazil (bằng tiếng Anh và Bồ Đào Nha). Phương pháp xây dựng trên 7 nguyên lý kiểm toán độc lập để phân tích cơ chế "query fan-out" — quá trình mô hình tự tạo câu hỏi tìm kiếm phái sinh và tổng hợp câu trả lời từ các nguồn tự chọn. Kết quả cho thấy mức độ biến động rất cao và tính thiếu ổn định trong việc tạo câu lệnh phái sinh, đồng thời chỉ ra xu hướng ưu tiên nguồn tài nguyên riêng hoặc hệ sinh thái nội địa của từng nhà cung cấp.

---

## Nguồn (1)
- [[2026-12-04_radar_An_Approach_to_the_External_Au|An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs]] · [link](https://arxiv.org/abs/2612.03698) · 📅 Thu, 03 Dec 2026 00:00:00 -0500