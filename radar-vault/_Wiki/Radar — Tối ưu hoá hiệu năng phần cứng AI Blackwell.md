---
type: note
aliases:
- Flash-GDN2
- Gated DeltaNet-2
- NVIDIA Blackwell
- B200
- Triton
- CuTe DSL
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Tối ưu hoá hiệu năng phần cứng AI Blackwell

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-10

## Điểm chính

- Kiến trúc Gated DeltaNet-2 (GDN-2) nâng cao chất lượng chú ý tuyến tính nhưng gặp sự cố phân kỳ huấn luyện do khuếch đại thoáng qua không chuẩn.
- Flash-GDN2 giải quyết vấn đề bằng bộ giải secular `kkt_frob` trong thanh ghi warp và chứng nhận $Q_\tau$ BF16.
- Bộ nhân kernel Python-JIT Blackwell (SM100) hỗ trợ các cấu hình dense (512-128K), varlen, GVA, TP proxy và FP8 state pooling.
- Tăng tốc từ 2,9–4,5 lần prefill và 3,8–6,0 lần huấn luyện so với NVlabs Triton trên chip B200, tiết kiệm 62,7% [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]].
- Vượt qua [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|NVIDIA Blackwell]] cuDNN 9.26 FROST từ 1,50–2,47 lần trong huấn luyện dense/varlen và 4,2–6,1 lần ở bước giải mã $T=1$.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell (chi tiết)|Tối ưu hoá hiệu năng phần cứng AI Blackwell — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Flash-GDN2_Part_1_Fast_and_Spe|Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell]] · [link](https://arxiv.org/abs/2612.14177) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật Delta Learning thứ bậc cao và cổng nén thông tin]]
- [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell]]
- [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI]]