---
aliases:
- Tối ưu hóa hiệu năng
- nén token
- phục vụ mô hình (LLM Serving &
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-14'
---

# Nghiên cứu AI: Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-07-13

## Điểm chính

- Đề xuất phương pháp lượng tử hóa đối xứng có dấu (Signed Symmetric Quantization) giúp giảm lỗi lượng tử hóa ở mức độ chính xác ít bit (few-bit) mà không bị giảm hiệu năng như lượng tử hóa bất đối xứng.
- Khung phục vụ BlockServe giới thiệu cơ chế lập lịch theo khối (block-grained scheduling) giúp tăng hiệu năng phục vụ các mô hình dLLM (Diffusion LLM) từ 1,9 đến 10,6 lần.
- Phương pháp MOSAIC tự động chuyển đổi các kiến trúc [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]] đồng nhất thành các kiến trúc không đồng nhất tối ưu hóa theo phần cứng.
- Khung GeoTrace giúp nén token video cho các mô hình Video LLM, giảm tới 12,99 lần TFLOPs trong khi vẫn giữ lại 99,1% hiệu năng gốc chỉ với 10% token visual.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving & (chi tiết)|Nghiên cứu AI: Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving & — chi tiết]]

## Nguồn (4)
- [[2026-07-13_radar_GeoTrace_Geometry-Aware_Trajec|GeoTrace: Geometry-Aware Trajectory Token Compression for Video Large Language Models]] · [link](https://arxiv.org/abs/2607.09080) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_MOSAIC_Adaptive_Inter-layer_Co|MOSAIC: Adaptive Inter-layer Composition for Efficient Heterogeneous Vision-Language Models]] · [link](https://arxiv.org/abs/2607.09029) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_BlockServe_Block-Grained_Conti|BlockServe: Block-Grained Continuous Batching for High-Throughput Diffusion LLM Serving]] · [link](https://arxiv.org/abs/2607.08930) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Signed_Symmetric_Quantization_|Signed Symmetric Quantization for Few-Bit Integers]] · [link](https://arxiv.org/abs/2607.08779) · 📅 Mon, 13 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới (chi tiết)]]
- [[Radar — Các nghiên cứu tối ưu hóa, nén và kiến trúc kỹ thuật của mô hình ngôn ngữ lớn (L]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]]