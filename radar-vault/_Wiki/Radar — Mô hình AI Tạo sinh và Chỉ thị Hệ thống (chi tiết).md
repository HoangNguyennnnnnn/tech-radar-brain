---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-16
---

# Mô hình AI Tạo sinh và Chỉ thị Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI Tạo sinh và Chỉ thị Hệ thống]] · 5 nguồn · 🗓 2026-09-16

## Tổng hợp đầy đủ

- **Tạo sinh Âm thanh và [[Radar — Ứng dụng AI trong Sáng tạo Nội dung, Âm nhạc & Truyền thông|Âm nhạc]] thế hệ mới**: VoxCPM2 (phát triển trên nền MiniCPM-4) loại bỏ bước mã hóa rời rạc (discrete tokenization) để tạo trực tiếp biểu diễn âm thanh liên tục thông qua kiến trúc khuếch tán tự hồi quy (diffusion autoregressive). Mô hình cho phép tạo giọng nói mới từ mô tả văn bản hoặc nhân bản giọng nói từ một đoạn âm thanh ngắn. YuE2 đạt điểm số trung bình 6.9632 trên WildSongBench, cho phép người dùng hoặc AI Agent can thiệp, chỉnh sửa trực tiếp vào bản nhạc (giai điệu, hợp âm) trước khi xuất ra âm thanh hoàn chỉnh.
- **Giao diện người dùng tạo sinh (Generative UI)**: OpenUI cung cấp một khung phát triển full-stack cho phép mô hình AI tạo ra các thành phần giao diện (biểu đồ, biểu mẫu, bảng) dưới dạng luồng dữ liệu (streaming). Ngôn ngữ OpenUI Lang được thiết kế tối giản để tối ưu hóa chi phí token và tăng tốc độ hiển thị.
- **Chỉ thị hệ thống và Kỹ năng API**: Dự án "system_prompts_leaks" mang lại cái nhìn sâu sắc về cách các hãng công nghệ lớn thiết lập ranh giới hành vi cho AI trước khi người dùng nhập tin nhắn đầu tiên (bao gồm các mô hình mới như Claude Fable 5.1, Gemini 3.7 Flash, Grok 4.6). Song song đó, Google phát hành thư viện "gemini-skills" giúp bổ sung ngữ cảnh và các thực hành tốt nhất (như tuần hoàn tư duy - thought circulation) cho các agent sử dụng Gemini API, nâng tỷ lệ tạo mã nguồn chính xác lên tới 96% với Gemini 3.1 Pro.

## Nguồn (5)
- [[2026-09-16_radar_OpenBMBVoxCPM|OpenBMB/VoxCPM]] · [link](https://github.com/OpenBMB/VoxCPM)
- [[2026-09-15_radar_thesysdevopenui|thesysdev/openui]] · [link](https://github.com/thesysdev/openui)
- [[2026-09-14_radar_google-geminigemini-skills|google-gemini/gemini-skills]] · [link](https://github.com/google-gemini/gemini-skills)
- [[2026-09-14_radar_asgeirtjsystem_prompts_leaks|asgeirtj/system_prompts_leaks]] · [link](https://github.com/asgeirtj/system_prompts_leaks)
- [[2026-09-14_radar_multimodal-art-projectionYuE|multimodal-art-projection/YuE]] · [link](https://github.com/multimodal-art-projection/YuE)