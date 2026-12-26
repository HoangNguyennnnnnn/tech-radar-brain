---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- StrideKV
- Polyphase Looped LM
- LLaVA-OneVision-2.5
- PixRenderer
- ZPressor++
updated: '2026-12-26'
status: draft
source_count: 5
---

# Tối ưu hóa suy luận và kiến trúc mô hình

> 📄 Thông tin · 5 nguồn · 🗓 🆕 Mới 2026-12-25

## Điểm chính

- StrideKV tăng tốc giải mã ngữ cảnh dài bằng cách tái sử dụng KV cache theo lịch trình định kỳ, giảm đáng kể thời gian chờ đợi truyền dữ liệu.
- Polyphase Looped LM cải thiện khả năng suy luận bằng cách lấy mẫu phân phối trạng thái tiềm ẩn thay vì ước tính điểm đơn lẻ.
- LLaVA-OneVision-2.5 hỗ trợ streaming 30 fps thông qua mã hóa codec, tối ưu hóa token hình ảnh.
- PixRenderer loại bỏ VAE truyền thống để tăng tốc độ render video thời gian thực, giảm 50% bộ nhớ.
- ZPressor++ cung cấp khung nén view cho NVS (Novel View Synthesis) mà không cần pose, giúp mở rộng quy mô dữ liệu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa suy luận và kiến trúc mô hình (chi tiết)|Tối ưu hóa suy luận và kiến trúc mô hình — chi tiết]]

## Nguồn (5)
- [[2026-12-25_radar_StrideKV_Accelerating_Batched_|StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache]] · [link](https://arxiv.org/abs/2612.35527) · 📅 2026-12-22T00:00:00.000Z
- [[2026-12-25_radar_Polyphase_Looped_Language_Mode|Polyphase Looped Language Models]] · [link](https://arxiv.org/abs/2612.39608) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_LLaVA-OneVision-25_Towards_Cod|LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence]] · [link](https://arxiv.org/abs/2612.38897) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_PixRenderer_VAE-Free_Streaming|PixRenderer: VAE-Free Streaming Generative Reference Rendering]] · [link](https://arxiv.org/abs/2612.41443) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_ZPressor_Adaptive_Bottleneck-A|ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS]] · [link](https://arxiv.org/abs/2612.38455) · 📅 2026-12-24T00:00:00.000Z

## Liên quan
- [[Radar — Tối ưu hóa Hiệu năng và Tài nguyên AI]]
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]]
- [[Radar — Sinh video, chuyển động và nội dung 3D]]
- [[Radar — Tối ưu hóa hiệu năng và Nén mô hình]]