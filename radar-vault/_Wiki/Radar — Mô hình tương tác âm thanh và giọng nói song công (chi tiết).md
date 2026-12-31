---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-31
status: draft
source_count: 2
---

# Mô hình tương tác âm thanh và giọng nói song công — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình tương tác âm thanh và giọng nói song công]] · 2 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Công nghệ tương tác đa thức song công (Full-duplex) ghi nhận bước tiến mới:
1. **Realtime-Venus-Omni-1.5 (Bài 23)**: Mô hình 9B cải thiện độ trễ bằng cách giảm kích thước chunk từ 1s xuống 500ms, đồng bộ hóa tổng hợp tiếng nói với quyết định ngắt lượt, tích hợp gọi công cụ bản địa ngay ở frontend và mở rộng bộ nhớ OmniStream Memory lưu trữ token âm thanh/hình ảnh riêng biệt.
2. **LLaDA3.0-Live (Bài 27)**: Mô hình speech-to-speech mã nguồn mở từ Inclusion AI/Ant Group. Mô hình có khả năng vừa lắng nghe vừa nói, tự điều chỉnh khi người dùng xen ngang và cho phép ra lệnh bằng giọng nói cho agent đang chạy ngầm. Kỹ thuật self-speculative decoding giúp mô hình đạt trung bình 2.63 token mỗi đợt lan truyền tiến.

---

## Nguồn (2)
- [[2026-12-31_radar_Realtime-Venus-Omni-15_Faster_|Realtime-Venus-Omni-1.5: Faster Responses, Enhanced Streaming Understanding, and Native Tool Use in Full-Duplex Interaction]] · [link](https://arxiv.org/abs/2612.45903) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_inclusionAILLaDA30-Live_model_|inclusionAI/LLaDA3.0-Live — model text-to-speech đang nổi trên Hugging Face]] · [link](https://huggingface.co/inclusionAI/LLaDA3.0-Live) · 📅 2026-12-28T14:18:33.000Z
