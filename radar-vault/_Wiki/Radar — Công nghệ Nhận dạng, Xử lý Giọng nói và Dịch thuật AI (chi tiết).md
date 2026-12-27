---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-17'
---

# Công nghệ Nhận dạng, Xử lý Giọng nói và Dịch thuật AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Nhận dạng, Xử lý Giọng nói và Dịch thuật AI]] · 7 nguồn · 🗓 2026-09-09

## Tổng hợp đầy đủ

- **Nhận dạng và tổng hợp giọng nói**: `OmniVoice` là mô hình [[Radar — Mô hình Hoá Giọng nói, Xử lý Âm thanh và Hiệu chỉnh Chuỗi Văn bản Trực tiếp|Text-to-Speech]] (TTS) [[Radar — RAD-V2- Phát hiện bất thường 2D-3D không qua huấn luyện|zero-shot]] [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] hỗ trợ hơn 600 ngôn ngữ, sử dụng kiến trúc mô hình ngôn ngữ khuếch tán ([[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá|diffusion language model]]) cho phép nhân bản và thiết kế giọng nói (điều chỉnh giới tính, tuổi tác, tông giọng, tiếng thì thầm) với tốc độ nhanh gấp 40 lần thời gian thực. `Whisper` của OpenAI vẫn là mô hình nhận dạng giọng nói đa nhiệm mạnh mẽ được huấn luyện trên lượng lớn dữ liệu giám sát yếu.
- **Hội thoại thời gian thực**: [[NVIDIA]] giới thiệu `PersonaPlex`, mô hình hội thoại [[Radar — Công nghệ Âm thanh & Video AI|speech-to-speech]] song công (full-duplex) thời gian thực dựa trên kiến trúc Moshi, cho phép kiểm soát nhân vật qua văn bản và giọng nói mẫu với độ trễ thấp.
- **Ứng dụng cục bộ ([[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|Local-first]])**: `OpenWhispr` và `Vibe` là các ứng dụng dịch thuật và ghi âm/chuyển văn bản ngoại tuyến bảo mật, hỗ trợ các mô hình Whisper, NVIDIA Parakeet và Nemotron. `Koharu` là công cụ dịch truyện tranh (manga) cục bộ viết bằng Rust, tự động hóa quy trình từ phát hiện bong bóng thoại, OCR, dịch thuật bằng LLM cho đến xóa chữ (inpainting) và dàn trang. `OpenMed` tập trung vào lĩnh vực y tế, chạy 100% ngoại tuyến trên thiết bị (Apple MLX, ONNX Runtime Mobile) để trích xuất thực thể lâm sàng (NER) và xóa thông tin định danh bệnh nhân (HIPAA PII) trên 21 ngôn ngữ.

## Nguồn (7)
- [[2026-09-09_radar_koharu-rskoharu|koharu-rs/koharu]] · [link](https://github.com/koharu-rs/koharu)
- [[2026-09-09_radar_NVIDIApersonaplex|NVIDIA/personaplex]] · [link](https://github.com/NVIDIA/personaplex)
- [[2026-09-08_radar_openaiwhisper|openai/whisper]] · [link](https://github.com/openai/whisper)
- [[2026-09-08_radar_maziyarpanahiopenmed|maziyarpanahi/openmed]] · [link](https://github.com/maziyarpanahi/openmed)
- [[2026-09-08_radar_OpenWhispropenwhispr|OpenWhispr/openwhispr]] · [link](https://github.com/OpenWhispr/openwhispr)
- [[2026-09-07_radar_k2-fsaOmniVoice|k2-fsa/OmniVoice]] · [link](https://github.com/k2-fsa/OmniVoice)
- [[2026-09-07_radar_thewh1teaglevibe|thewh1teagle/vibe]] · [link](https://github.com/thewh1teagle/vibe)

## Liên quan
- [[Radar — Mô hình AI Tạo sinh và Chỉ thị Hệ thống]]