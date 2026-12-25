---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-25
status: draft
source_count: 5
---

# Tối ưu hóa suy luận và kiến trúc mô hình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa suy luận và kiến trúc mô hình]] · 5 nguồn · 🗓 2026-12-25

## Tổng hợp đầy đủ

Các nghiên cứu này tập trung vào việc giải quyết các "nút thắt cổ chai" trong suy luận mô hình lớn. StrideKV giải quyết vấn đề nghẽn truyền dữ liệu CPU-GPU trong các batch lớn. Polyphase Looped LM thay đổi cách mô hình xử lý trạng thái tiềm ẩn để đạt độ chính xác cao hơn với cùng số lượng tham số. Các công cụ như LLaVA-OneVision-2.5 và PixRenderer nhắm đến việc đưa AI vào các ứng dụng streaming thời gian thực, nơi độ trễ là yếu tố sống còn. ZPressor++ giải quyết vấn đề suy giảm chất lượng khi mật độ view tăng lên trong các mô hình tổng hợp hình ảnh 3D.

## Nguồn (5)
- [[2026-12-25_radar_StrideKV_Accelerating_Batched_|StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache]] · [link](https://arxiv.org/abs/2612.35527) · 📅 2026-12-22T00:00:00.000Z
- [[2026-12-25_radar_Polyphase_Looped_Language_Mode|Polyphase Looped Language Models]] · [link](https://arxiv.org/abs/2612.39608) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_LLaVA-OneVision-25_Towards_Cod|LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence]] · [link](https://arxiv.org/abs/2612.38897) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_PixRenderer_VAE-Free_Streaming|PixRenderer: VAE-Free Streaming Generative Reference Rendering]] · [link](https://arxiv.org/abs/2612.41443) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_ZPressor_Adaptive_Bottleneck-A|ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS]] · [link](https://arxiv.org/abs/2612.38455) · 📅 2026-12-24T00:00:00.000Z
