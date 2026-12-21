---
aliases:
- TESS
- Speculative Sampling
- vLLM
- Draft Tokens
- Llama-3.1
- DeepSeek R1
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-12
---

# Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Đề xuất TESS (Template-Enhanced Speculative Sampling) tăng tốc giải mã LLM mà không cần huấn luyện mô hình phụ (draft model) hay tốn thêm RAM GPU.
- Tận dụng đặc điểm văn bản có cấu trúc/mẫu cố định (template) trong ngành tài chính, y tế để làm draft token.
- Xác minh toàn bộ đoạn mẫu cố định trong một lượt lan truyền tiến (forward pass) duy nhất trên mô hình gốc.
- Tích hợp trực tiếp vào vLLM, đạt tốc độ tăng từ 1.1x đến 4.6x trên [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM|Llama-3.1]], [[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI|DeepSeek R1]] và Qwen3.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM (chi tiết)|Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_TESS_Template-Enhanced_Specula|TESS: Template-Enhanced Speculative Sampling for High-Performance LLM Inference]] · [link](https://arxiv.org/abs/2612.14213) · 📅 Thu, 10 Dec 2026 00:00:00 -0500