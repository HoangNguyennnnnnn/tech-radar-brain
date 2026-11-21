---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Mô hình AI Tạo sinh và Chỉ thị Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI Tạo sinh và Chỉ thị Hệ thống]] · 5 nguồn · 🗓 2026-09-17

## Tổng hợp đầy đủ

Dưới đây là bản note tổng hợp tin công nghệ đã được cập nhật:

-   **Tạo sinh Âm thanh và [[Radar — Ứng dụng AI trong Sáng tạo Nội dung, Âm nhạc & Truyền thông|Âm nhạc]] thế hệ mới**:
    -   **VoxCPM2 (23)** là một hệ thống Text-to-Speech (TTS) không dùng token (loại bỏ bước mã hóa rời rạc), trực tiếp tạo ra các biểu diễn giọng nói liên tục thông qua kiến trúc khuếch tán tự hồi quy (diffusion autoregressive). Mô hình này, phát triển trên nền MiniCPM-4, là phiên bản 2B tham số được huấn luyện trên hơn 2 triệu giờ dữ liệu giọng nói đa ngôn ngữ, hỗ trợ 30 ngôn ngữ. Nó cho phép tạo giọng nói mới từ mô tả văn bản (thiết kế giọng nói sáng tạo) hoặc nhân bản giọng nói từ một đoạn âm thanh ngắn (clone giọng nói có kiểm soát với chất lượng âm thanh 48kHz).
    -   **YuE2 (58)** là một hệ thống tạo nhạc tiên tiến, kết hợp lập kế hoạch tượng trưng, cover zero-shot và chỉnh sửa nhạc bằng agent. Nó cho phép người dùng sáng tác bằng ký hiệu và tạo ra âm thanh, cũng như can thiệp, chỉnh sửa trực tiếp vào bản nhạc (giai điệu, hợp âm) để tạo ra các bài hát chất lượng cao, có thể chỉnh sửa được, với giọng hát và phần đệm trước khi xuất ra âm thanh hoàn chỉnh. YuE2 đạt điểm số trung bình 6.9632 trên WildSongBench.
-   **Giao diện người dùng tạo sinh (Generative UI)**:
    -   **OpenUI (33)** là một framework Generative UI full-stack, độc lập với renderer, được xây dựng dựa trên một ngôn ngữ streaming-first nhỏ gọn. Nó cung cấp một khung phát triển cho phép mô hình AI tạo ra các thành phần giao diện (biểu đồ, biểu mẫu, bảng) dưới dạng luồng dữ liệu (streaming), đồng thời hỗ trợ React chính thức với các thư viện component tích hợp sẵn và giao diện chat sẵn sàng sử dụng. Ngôn ngữ OpenUI Lang được thiết kế tối giản để tối ưu hóa chi phí token và tăng tốc độ hiển thị, sử dụng ít token hơn tới 67% so với JSON.
-   **Chỉ thị hệ thống và Kỹ năng API**:
    -   Dự án "system_prompts_leaks" mang lại cái nhìn sâu sắc về cách các hãng công nghệ lớn thiết lập ranh giới hành vi cho AI trước khi người dùng nhập tin nhắn đầu tiên (bao gồm các mô hình mới như Claude Fable 5.1, Gemini 3.7 Flash, Grok 4.6).
    -   Song song đó, Google phát hành thư viện "gemini-skills" giúp bổ sung ngữ cảnh và các thực hành tốt nhất (như tuần hoàn tư duy - thought circulation) cho các agent sử dụng Gemini API, nâng tỷ lệ tạo mã nguồn chính xác lên tới 96% với Gemini 3.1 Pro.

## Nguồn (5)
- [[2026-09-16_radar_OpenBMBVoxCPM|OpenBMB/VoxCPM]] · [link](https://github.com/OpenBMB/VoxCPM)
- [[2026-09-15_radar_thesysdevopenui|thesysdev/openui]] · [link](https://github.com/thesysdev/openui)
- [[2026-09-14_radar_multimodal-art-projectionYuE|multimodal-art-projection/YuE]] · [link](https://github.com/multimodal-art-projection/YuE)
- [[2026-09-14_radar_google-geminigemini-skills|google-gemini/gemini-skills]] · [link](https://github.com/google-gemini/gemini-skills)
- [[2026-09-14_radar_asgeirtjsystem_prompts_leaks|asgeirtj/system_prompts_leaks]] · [link](https://github.com/asgeirtj/system_prompts_leaks)

## Liên quan
- [[Radar — Công cụ và Nền tảng Âm thanh & Giọng nói]]