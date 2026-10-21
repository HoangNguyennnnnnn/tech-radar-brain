---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- BitNet
- Hy-MT2
- Mimi
- Quantization
- Translation Model
updated: '2026-10-21'
status: draft
source_count: 3
---

# Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-10-20

## Điểm chính

- Microsoft phát hành bộ mô hình BitNet-embedding (0.6B và 270M) lượng hóa 1-bit, tăng tốc độ prefill trên CPU từ 1.32x đến 2.28x.
- Tencent công bố họ mô hình dịch thuật Hy-MT2 (1.8B, 7B, 30B MoE), hỗ trợ 33 ngôn ngữ với kỹ thuật lượng hóa AngelSlim 1.25-bit.
- Mimi cung cấp công cụ dịch phụ đề thời gian thực từ âm thanh máy tính hoặc micro trên macOS, Windows và Linux.
- Bộ công cụ bitnet.cpp tích hợp VibeASR.cpp giúp nhận dạng giọng nói đa ngôn ngữ thời gian thực trên chip x86 và ARM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ (chi tiết)|Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ — chi tiết]]

## Nguồn (3)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-10_radar_yuxinoMimi|yuxino/Mimi]] · [link](https://github.com/yuxino/Mimi)

## Liên quan
- [[Radar — AI tạo sinh & Công cụ nội dung cục bộ]]
- [[Radar — Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa (chi tiết)]]
- [[Radar — Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa]]
- [[Radar — Công nghệ Mô hình AI, Quantization & Dịch thuật Đột phá]]