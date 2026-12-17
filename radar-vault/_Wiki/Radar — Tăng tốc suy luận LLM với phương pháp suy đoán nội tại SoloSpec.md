---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SoloSpec
- Speculative Decoding
- LLM Inference
- LoRA Drafting
updated: '2026-12-17'
status: draft
source_count: 1
---

# Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- SoloSpec biến chính mô hình tự hồi quy (AR) bị đóng băng thành trình dự đoán (drafter) suy đoán cho chính nó.
- Chỉ huấn luyện thêm một lớp LoRA trên các lớp attention: khi bật LoRA mô hình sẽ dự đoán đoạn văn bản theo hai chiều, khi tắt LoRA chính trọng số đó sẽ xác minh đoạn văn bản.
- Không cần mô hình draft riêng biệt, không tốn thêm bộ nhớ KV cache và giảm dung lượng tham số tới 19 lần so với các công cụ draft bên ngoài.
- Chấp nhận số lượng token nhiều hơn 1,3–2,3 lần mỗi lần xác minh so với công cụ draft nhanh nhất hiện nay.
- Tốc độ suy luận ở batch size = 1 nhanh hơn tới 3,7 lần so với AR gốc và 1,5 lần so với DFlash.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec (chi tiết)|Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_SoloSpec_Turning_Any_LLM_into_|SoloSpec: Turning Any LLM into Its Own Diffusion Drafter]] · [link](https://arxiv.org/abs/2612.23239) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA]]
- [[Radar — Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]