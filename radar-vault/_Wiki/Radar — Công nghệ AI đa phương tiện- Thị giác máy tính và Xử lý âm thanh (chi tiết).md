---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-14'
---

# Công nghệ AI đa phương tiện: Thị giác máy tính và Xử lý âm thanh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ AI đa phương tiện- Thị giác máy tính và Xử lý âm thanh]] · 6 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Xử lý âm thanh và giọng nói**: `SGLang-Omni` là runtime phục vụ đa giai đoạn (multi-stage serving) cho các mô hình âm thanh, hỗ trợ truyền phát thời gian thực (như MiniMax Music 3, MOSS-TTS 48 kHz). `mlx-audio` tận dụng khung MLX của Apple để thực hiện TTS, STT, STS và tạo nhạc hiệu năng cao trên Apple Silicon, hỗ trợ định lượng từ 3-bit đến 8-bit. `RVC-Project` cung cấp giao diện WebUI giúp huấn luyện mô hình chuyển đổi giọng nói (Voice Conversion) nhanh chóng, loại bỏ rò rỉ âm sắc nhờ thuật toán RMVPE và cơ chế truy xuất đặc trưng top-1.
- **Thị giác máy tính và dịch thuật**: `ModLens` giải quyết hạn chế của các mô hình thuần văn bản (như DeepSeek, GLM) bằng cách chuyển đổi hình ảnh được dán trực tiếp trong chat thành dữ liệu cấu trúc JSON (OCR, bố cục, ngữ nghĩa). `Koharu` là công cụ dịch manga viết bằng Rust chạy cục bộ, kết hợp phát hiện đối tượng (khung thoại, vùng văn bản), OCR, xóa chữ (inpainting) và dịch thuật bằng LLM, hỗ trợ xuất file PSD nhiều lớp. `Upscayl` là ứng dụng mã nguồn mở miễn phí giúp nâng cao độ phân giải hình ảnh bằng AI, yêu cầu GPU tương thích Vulkan.

## Nguồn (6)
- [[2026-08-19_radar_RVC-ProjectRetrieval-based-Voi|RVC-Project/Retrieval-based-Voice-Conversion-WebUI]] · [link](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)
- [[2026-08-18_radar_Blaizzymlx-audio|Blaizzy/mlx-audio]] · [link](https://github.com/Blaizzy/mlx-audio)
- [[2026-08-16_radar_mayocreamkoharu|mayocream/koharu]] · [link](https://github.com/mayocream/koharu)
- [[2026-08-16_radar_sgl-projectsglang-omni|sgl-project/sglang-omni]] · [link](https://github.com/sgl-project/sglang-omni)
- [[2026-08-16_radar_liustackmodlens|liustack/modlens]] · [link](https://github.com/liustack/modlens)
- [[2026-08-15_radar_upscaylupscayl|upscayl/upscayl]] · [link](https://github.com/upscayl/upscayl)

## Liên quan
- [[Radar — AI Đa phương tiện- Âm thanh, Giọng nói & Âm nhạc (Multimodal AI- Audio, Voice &]]