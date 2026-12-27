---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Continuous Diffusion
- CDLM
- Flow MoT
- Intrinsic Adaptive Commitment
- Speculative Decoding
updated: '2026-12-27'
status: draft
source_count: 1
---

# Mô hình ngôn ngữ khuếch tán liên tục vượt trội hơn GPT trong nhiệm vụ thông minh

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Mô hình ngôn ngữ khuếch tán liên tục (CDLM) dự đoán đồng thời nhiều token bằng cách khử nhiễu chuỗi biểu diễn liên tục.
- Khung kiến trúc Flow MoT tích hợp bộ mã hóa tiền tố nhân quả với Transformer chuyên biệt để khử nhiễu khối token.
- Chiến lược giải mã IAC (Intrinsic Adaptive Commitment) tự động quyết định số token chấp nhận dựa trên độ tin cậy của quỹ đạo khử nhiễu.
- Đạt 52.44% pass@1 trên HumanEval và 78.85% trên GSM8K (vượt trội so với Qwen-SFT dạng tự hồi quy đạt 50.61% và 78.01%).
- Đóng vai trò bộ phác thảo (drafter) mạnh mẽ cho Speculative Decoding, chấp nhận trung bình 15.97 token mỗi đề xuất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình ngôn ngữ khuếch tán liên tục vượt trội hơn GPT trong nhiệm vụ thông minh (chi tiết)|Mô hình ngôn ngữ khuếch tán liên tục vượt trội hơn GPT trong nhiệm vụ thông minh — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Continuous_Diffusion_Language_|Continuous Diffusion Language Models Can Beat GPTs on Intelligence Tasks]] · [link](https://arxiv.org/abs/2612.40371) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual]]
- [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá (chi tiết)]]
- [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá]]