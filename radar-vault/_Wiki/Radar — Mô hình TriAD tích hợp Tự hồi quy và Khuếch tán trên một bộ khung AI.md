---
aliases:
- TriAD
- Autoregressive
- Diffusion LM
- Self-Speculating
- Low-Rank Adapters
- Qwen3-8B
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-22'
---

# Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- TriAD là mô hình ngôn ngữ hỗ trợ 3 chế độ: sinh văn bản tự hồi quy (AR), khuếch tán độc lập (standalone diffusion) và tự đầu cơ (self-speculative decoding) trên cùng một bộ khung AR cố định.
- Sử dụng các adapter hạng thấp (low-rank adapters) có thể bật/tắt và các tham số chuẩn hóa riêng biệt mà không cần [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] toàn bộ mô hình gốc.
- Mô hình nháp khuếch tán nông (shallow diffusion drafter) kết hợp bỏ qua lớp (layer skipping), bỏ qua FFN và tái sử dụng bộ nhớ KV cache tiền tố của AR.
- Đạt điểm số khuếch tán độc lập trung bình 70.7 trên 8 bộ tiêu chuẩn với nền tảng Qwen3-8B (so với 69.9 của Nemotron-Labs-Diffusion).
- Tăng đáng kể tốc độ sinh văn bản nhờ khả năng dự đoán song song nhiều token của chế độ khuếch tán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI (chi tiết)|Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_TriAD_A_Tri-Mode_Autoregressiv|TriAD: A Tri-Mode Autoregressive-Diffusion Language Model]] · [link](https://arxiv.org/abs/2612.29567) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling]]
- [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)]]
- [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá]]