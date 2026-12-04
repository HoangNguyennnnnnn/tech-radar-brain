---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Blurring the Block Boundaries
- BiLoopFormer
- Diffusion Language Models
- Looped Transformer
updated: '2026-12-04'
status: draft
source_count: 2
---

# Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Phương pháp B3 giúp tăng tốc các mô hình ngôn ngữ khuếch tán (DLM) từ 11.5% đến 14.5% mà không cần huấn luyện lại hay chỉnh tham số.
- B3 xử lý song song hai khối token cùng lúc trong một lượt lan truyền tiến (shared forward pass), loại bỏ thời gian chờ của token chậm nhất.
- Kiến trúc BiLoopFormer tái sử dụng một khối Transformer theo hai chiều (tiến với prefix mask, lùi với suffix mask), giảm 3.6 lần tham số so với ViT ở cùng FLOPs.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models (chi tiết)|Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models — chi tiết]]

## Nguồn (2)
- [[2026-12-04_radar_Blurring_the_Block_Boundaries_|Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.14387) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_BiLoopFormer_Reusing_a_Shared_|BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision]] · [link](https://arxiv.org/abs/2612.03102) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]]
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)]]
- [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá]]
- [[Radar — Định tuyến tối ưu hóa trong tinh chỉnh mô hình ngôn ngữ lớn]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn]]