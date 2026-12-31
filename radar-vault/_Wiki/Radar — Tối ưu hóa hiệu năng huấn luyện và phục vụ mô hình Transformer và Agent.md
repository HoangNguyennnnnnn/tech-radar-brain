---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- LossSlice
- Cast
- Shared-KV Transformers
- Multi-Agent Serving
- Gemma-4
updated: '2026-12-31'
status: draft
source_count: 2
---

# Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-31

## Điểm chính

- LossSlice tách biệt việc truy cập ngữ cảnh khỏi cập nhật token, giúp tăng tốc fine-tune Gemma-4-E4B lên 1,47 lần.
- LossSlice tăng tốc cập nhật chính sách online GRPO lên 1,20 lần và LoRA 32K trên DeepSeek-V4.1-Flash lên 1,54 lần.
- Thuật toán Cast tối ưu hóa việc xếp nhóm (co-location) các agent trên cùng máy chủ phục vụ.
- Cast giảm thời gian trễ cuộc gọi trung bình đến 44% và hoàn thành công việc đến 42%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent (chi tiết)|Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent — chi tiết]]

## Nguồn (2)
- [[2026-12-31_radar_LossSlice_Decoupling_Context_A|LossSlice: Decoupling Context Access from Token Updates in Shared-KV Transformers]] · [link](https://arxiv.org/abs/2612.46746) · 📅 2026-12-30T00:00:00.000Z
- [[2026-12-31_radar_Cast_Locality-Aware_Co-locatio|Cast: Locality-Aware Co-location for Efficient Multi-Agent LLM Serving]] · [link](https://arxiv.org/abs/2612.46239) · 📅 2026-12-30T00:00:00.000Z

## Liên quan
- [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query]]