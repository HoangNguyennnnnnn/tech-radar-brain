---
aliases:
- Residual Thinking Injection
- Soft Thinking
- LLM Reasoning
- Uncertainty Differential
- AIME2025
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-15'
---

# Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Đề xuất Residual Thinking Injection (RTI) khắc phục việc mất thông tin độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] ([[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai|uncertainty]]) do suy luận [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI|autoregressive]] tạo token cứng.
- Tính toán vi phân độ bất định ($\mathbf{D}$) giữa hỗn hợp token mềm và token cứng.
- Cộng trực tiếp tín hiệu vi phân vào luồng dư (residual stream) sau khối Attention đầu tiên ở bước giải mã tiếp theo.
- Tăng tỷ lệ đạt AIME2025 pass@8 thêm 6.67 - 10.00 điểm phần trăm trên các dòng mô hình Qwen3 mà không cần ngưỡng entropy.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM (chi tiết)|Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Residual_Thinking_Injection_Re|Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement]] · [link](https://arxiv.org/abs/2612.14564) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)]]