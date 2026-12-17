---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Speculative Decoding
- Cadence
- Layer-Streamed QLoRA
- Exploratory Decoding
updated: '2026-12-17'
status: draft
source_count: 4
---

# Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Cadence quản lý ngoại ứng suy đoán (speculation externality) trong Speculative Decoding bằng cách giới hạn độ trễ tối đa theo từng bước xử lý.
- Layer-Streamed QLoRA cho phép tinh chỉnh mô hình LLM lớn trên GPU nhỏ bằng cách luân chuyển từng lớp giữa CPU và GPU, đạt loss tương đương QLoRA chuẩn.
- Exploratory Decoding nâng cao độ đa dạng câu trả lời của LLM thông qua ngoại suy không gian vectơ khái niệm hành vi mềm (soft-prompt prototypes).
- GSRM thực hiện gộp/nén mạng ReLU dựa trên phân tích hình học ranh giới kích hoạt, đạt RMSE 0,01603 trên các mô hình thử nghiệm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM (chi tiết)|Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM — chi tiết]]

## Nguồn (4)
- [[2026-12-04_radar_Geometry-Screened_Refit-Aware_|Geometry-Screened Refit-Aware Compression of ReLU Networks]] · [link](https://arxiv.org/abs/2612.03236) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Fine-Tuning_Large_Models_on_Sm|Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?]] · [link](https://arxiv.org/abs/2612.03585) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Exploratory_Decoding_Navigatin|Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation]] · [link](https://arxiv.org/abs/2612.03587) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Cadence_Regulating_the_Specula|Cadence: Regulating the Speculation Externality in LLM Serving]] · [link](https://arxiv.org/abs/2612.04294) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]
- [[Radar — Trí tuệ nhân tạo ngoại tuyến và trích xuất dữ liệu cục bộ]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention (chi tiết)]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]