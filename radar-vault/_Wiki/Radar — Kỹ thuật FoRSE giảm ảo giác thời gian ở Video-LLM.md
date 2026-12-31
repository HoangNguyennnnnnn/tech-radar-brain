---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- FoRSE
- Video-LLM
- Temporal Hallucination
- Qwen2.5-VL
- LLaVA-OneVision
updated: '2026-12-31'
status: draft
source_count: 1
---

# Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt FoRSE, phương pháp không cần huấn luyện lại (training-free) giúp giảm hiện tượng ảo giác về thứ tự và thời gian trong Video-LLM.
- Phân tích chỉ ra đoạn giải mã cuối cùng của Video-LLM thường làm thất thoát thông tin thời gian giữa các khung hình.
- FoRSE tăng cường đặc trưng vùng tiền cảnh (foreground) và bơm hiệu số đặc trưng thời gian (feature residuals) vào token thị giác trước khi đưa vào LLM.
- Cải thiện độ chính xác trả lời câu hỏi về thời gian trên các mô hình nền tảng như LLaVA-OneVision và Qwen2.5-VL.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM (chi tiết)|Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_FoRSE_Foreground-Guided_Residu|FoRSE: Foreground-Guided Residual Spatiotemporal Enhancement for Mitigating Temporal Hallucinations in Video-LLMs]] · [link](https://arxiv.org/abs/2612.32055) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tăng tốc suy luận video đa thức với FasterOmni]]