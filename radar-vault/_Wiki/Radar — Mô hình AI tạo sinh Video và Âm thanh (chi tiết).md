---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-19'
---

# Mô hình AI tạo sinh Video và Âm thanh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI tạo sinh Video và Âm thanh]] · 3 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

[[Công nghệ Tạo sinh]] đa phương tiện (multimodal generation) đang đạt được những bước tiến lớn về cả hiệu năng lẫn phương thức điều khiển:
- **Remotion**: Cho phép lập trình viên tạo video bằng code React. Trong kỷ nguyên AI Agent, Remotion hỗ trợ tạo video tự động (agentically) từ ý tưởng thông qua coding agent, kết xuất hàng loạt (batch rendering) hàng triệu video trên hạ tầng riêng (Lambda, Vercel).
- **LongCat-Video (Meituan)**: Mô hình nền tảng tạo video có kích thước 13.6B tham số, hợp nhất các tác vụ Text-to-Video, Image-to-Video và Video-Continuation trong một khung duy nhất. Nhờ được huấn luyện trước trên các tác vụ tiếp nối video và áp dụng cơ chế Block Sparse Attention kết hợp thuật toán tối ưu hóa GRPO (RLHF đa phần thưởng), mô hình có thể tạo ra các video dài vài phút ở độ phân giải 720p, 30fps mà không bị trôi màu hay giảm chất lượng.
- **VoxCPM2 (OpenBMB)**: Hệ thống TTS không cần tokenizer, trực tiếp tạo ra các biểu diễn âm thanh liên tục thông qua kiến trúc khuếch tán tự hồi quy (diffusion autoregressive) dựa trên xương sống MiniCPM-4 (2B tham số). Mô hình được huấn luyện trên hơn 2 triệu giờ dữ liệu âm thanh, hỗ trợ 30 ngôn ngữ, cho phép thiết kế giọng nói từ mô tả văn bản (Voice Design) và nhân bản giọng nói có kiểm soát (Controllable Cloning) ở chất lượng phòng thu 48kHz.

---

## Nguồn (3)
- [[2026-09-18_radar_remotion-devremotion|remotion-dev/remotion]] · [link](https://github.com/remotion-dev/remotion)
- [[2026-09-18_radar_meituan-longcatLongCat-Video|meituan-longcat/LongCat-Video]] · [link](https://github.com/meituan-longcat/LongCat-Video)
- [[2026-09-16_radar_OpenBMBVoxCPM|OpenBMB/VoxCPM]] · [link](https://github.com/OpenBMB/VoxCPM)

## Liên quan
- [[Radar — Mô hình AI tạo sinh & Công nghệ đa phương tiện]]