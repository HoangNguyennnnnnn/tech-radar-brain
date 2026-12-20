---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- On-Device Adaptation
- Whisper
- East African Accent
- LoRA
- Mobile Assistant
- Offline Speech Recognition
updated: '2026-12-20'
status: draft
source_count: 1
---

# Tinh chỉnh Whisper trên thiết bị di động cho giọng tiếng Anh Đông Phi

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Thích ứng mô hình nhận dạng tiếng nói Whisper (tiny, base, small) cho tiếng Anh giọng Đông Phi và chạy tinh chỉnh trực tiếp trên điện thoại di động.
- Áp dụng LoRA adapter trên whisper-small.en giúp giảm tỷ lệ lỗi từ (WER) từ 0.279 xuống 0.169 trên tập dữ liệu AfriSpeech-200.
- Phát triển trình tính lan truyền ngược (backward pass) trực tiếp trên thư viện tensor của whisper.cpp cho kết quả gradient khớp với PyTorch.
- Ứng dụng tự học giọng người dùng chỉ từ 5 phút đọc mẫu, giúp giảm tỷ lệ lỗi thêm 3.4% ngay trên điện thoại mà không cần gửi dữ liệu lên cloud.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tinh chỉnh Whisper trên thiết bị di động cho giọng tiếng Anh Đông Phi (chi tiết)|Tinh chỉnh Whisper trên thiết bị di động cho giọng tiếng Anh Đông Phi — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_On-Device_Adaptation_of_Whispe|On-Device Adaptation of Whisper to East African Accented English for an Offline Personal Assistant]] · [link](https://arxiv.org/abs/2612.17480) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ]]
- [[Radar — Tách chiết và Nhận dạng Giọng nói Đa ngôn ngữ]]
- [[Radar — Công nghệ Giọng nói, Hình ảnh và Video AI]]