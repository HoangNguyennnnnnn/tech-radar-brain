---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-31
status: draft
source_count: 2
---

# Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent]] · 2 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Hai nghiên cứu tập trung giải quyết chi phí tính toán cho hệ thống LLM:
1. **LossSlice (Bài 12)**: Phát hiện chỉ 9-15% vị trí đóng góp vào hàm mất mát (loss) trong tác vụ agent. LossSlice cho phép các lớp trên của Shared-KV Transformer đọc Key-Value từ lớp dưới mà chỉ cập nhật tham số tại các vị trí có giám sát. Nghiên cứu giúp tăng tốc fine-tune 1,47 lần trên bài toán tìm kiếm và 1,37 lần trên lập trình với Gemma-4-E4B.
2. **Cast (Bài 14)**: Giải quyết vấn đề phục vụ hệ thống Multi-Agent nơi các tác vụ liên tục gọi lại agent trên ngữ cảnh mở rộng. Cast phân tích hồ sơ tái sử dụng KV prefix và chia sẻ trọng số MoE để xếp nhóm agent tối ưu vào hạ tầng, giảm trễ cuộc gọi tới 44% so với hệ thống Agentix.

---

## Nguồn (2)
- [[2026-12-31_radar_LossSlice_Decoupling_Context_A|LossSlice: Decoupling Context Access from Token Updates in Shared-KV Transformers]] · [link](https://arxiv.org/abs/2612.46746) · 📅 2026-12-30T00:00:00.000Z
- [[2026-12-31_radar_Cast_Locality-Aware_Co-locatio|Cast: Locality-Aware Co-location for Efficient Multi-Agent LLM Serving]] · [link](https://arxiv.org/abs/2612.46239) · 📅 2026-12-30T00:00:00.000Z
