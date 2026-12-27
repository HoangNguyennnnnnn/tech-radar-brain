---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Async Attention
- Long-context LLM
- KV Cache Offload
- GPU Latency
- Autoregressive Decode
updated: '2026-12-27'
status: draft
source_count: 1
---

# Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Giới thiệu kỹ thuật Async Attention (Chú ý bất đồng bộ) đưa các tính toán attention ra khỏi luồng xử lý găng (critical path).
- Trì hoãn việc sử dụng đầu ra attention sang các bước sau, cho phép chạy song song với các tầng tiếp theo trong quá trình giải mã.
- Tương thích với việc gom lô (batching) đọc KV-cache hoặc đẩy KV-cache sang CPU/Vector database.
- Giảm độ trễ giải mã attention từ 1.9x - 4.9x (dense trên GPU) và tới 52x - 124x (sparse trên CPU) trên độ dài ngữ cảnh 128k - 10M token.
- Độ chính xác trung bình chỉ giảm 0.3 điểm phần trăm trên mô hình MoE ~12B tham số.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài (chi tiết)|Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Async_Attention|Async Attention]] · [link](https://arxiv.org/abs/2612.13771) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query]]
- [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM]]
- [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn (chi tiết)]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention (chi tiết)]]