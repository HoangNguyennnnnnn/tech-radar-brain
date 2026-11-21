---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-16'
---

# AI Đa phương tiện: Âm thanh, Giọng nói & Âm nhạc (Multimodal AI: Audio, Voice & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Đa phương tiện- Âm thanh, Giọng nói & Âm nhạc (Multimodal AI- Audio, Voice &]] · 3 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

- **Tạo nhạc có thể kiểm soát**: `multimodal-art-projection/YuE` ra mắt phiên bản YuE2, cho phép tạo nhạc từ lời bài hát và phong cách gợi ý. Khác với các mô hình hộp đen thông thường, YuE2 tạo ra một bản kế hoạch giai điệu và hợp âm rõ ràng (symbolic plan) trước khi kết xuất thành âm thanh hoàn chỉnh. Điều này cho phép người dùng hoặc AI Agent can thiệp chỉnh sửa từng nốt nhạc hoặc hợp âm. Mô hình đạt điểm trung bình 6.9632 trên WildSongBench, vượt qua Suno v5/v6.
- **Hệ thống hội thoại giọng nói thời gian thực**: Dự án `speech-to-speech` của [[Hugging Face]] cung cấp một pipeline mô-đun hóa hoàn chỉnh (VAD - Phát hiện hoạt động giọng nói, STT - Chuyển giọng nói thành văn bản, LLM - Mô hình ngôn ngữ, TTS - Chuyển văn bản thành giọng nói). Hệ thống giao tiếp qua giao thức WebSocket và WebRTC của OpenAI Realtime, cho phép kết nối với các nhà cung cấp đám mây hoặc chạy hoàn toàn cục bộ trên phần cứng Apple Silicon hoặc NVIDIA GPU. Pipeline này hiện đang vận hành thực tế trên hàng ngàn robot Reachy Mini.
- **Studio giọng nói cá nhân**: `jamiepine/voicebox` là giải pháp thay thế mã nguồn mở, chạy cục bộ cho ElevenLabs và WisprFlow. Công cụ tích hợp 7 công cụ TTS (như Qwen3-TTS, Kokoro, HumeAI TADA) và hỗ trợ dịch thuật/phát âm trên 23 ngôn ngữ, cho phép người dùng nhân bản giọng nói không cần dữ liệu lớn (zero-shot cloning) và áp dụng các hiệu ứng hậu kỳ (pitch shift, reverb, delay).

---

## Nguồn (3)
- [[2026-09-14_radar_multimodal-art-projectionYuE|multimodal-art-projection/YuE]] · [link](https://github.com/multimodal-art-projection/YuE)
- [[2026-09-12_radar_huggingfacespeech-to-speech|huggingface/speech-to-speech]] · [link](https://github.com/huggingface/speech-to-speech)
- [[2026-09-11_radar_jamiepinevoicebox|jamiepine/voicebox]] · [link](https://github.com/jamiepine/voicebox)

## Liên quan
- [[Radar — Mô hình AI Tạo sinh và Chỉ thị Hệ thống]]