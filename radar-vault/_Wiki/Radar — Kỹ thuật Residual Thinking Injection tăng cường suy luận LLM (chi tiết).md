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

# Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Quá trình giải mã tự suy rộng (autoregressive) làm sụp đổ phân phối xác suất token mềm thành một token cứng duy nhất, vô tình xóa bỏ sự phân vân của mô hình về các hướng trả lời khác. Phương pháp Residual Thinking Injection (RTI) lấy sự chênh lệch giữa vector token mềm và token cứng được chọn để tạo ra một vector vi phân $\mathbf{D}$. Vector này được bơm ngược vào luồng dữ liệu dư (residual stream) ở bước xử lý tiếp theo. Kỹ thuật không cần huấn luyện lại mô hình, giúp cải thiện đáng kể điểm số các bài toán kiểm thử toán học phức tạp như [[Radar — Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM|AIME2025]] và MATH500 trên cả mô hình Qwen3 và Llama-3.2-3B.

---

## Nguồn (1)
- [[2026-12-10_radar_Residual_Thinking_Injection_Re|Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement]] · [link](https://arxiv.org/abs/2612.14564) · 📅 Thu, 10 Dec 2026 00:00:00 -0500