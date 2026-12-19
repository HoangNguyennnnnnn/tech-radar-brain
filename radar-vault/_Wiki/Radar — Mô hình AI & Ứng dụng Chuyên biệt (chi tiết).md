---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-10-12
---

# Mô hình AI & Ứng dụng Chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI & Ứng dụng Chuyên biệt]] · 9 nguồn · 🗓 2026-10-12

## Tổng hợp đầy đủ

Lĩnh vực AI tiếp tục chứng kiến những tiến bộ đáng kể trong các mô hình chuyên biệt và ứng dụng cụ thể, từ dịch thuật đến [[Radar — AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D-4D|xử lý hình ảnh]] và tối ưu hóa phần cứng.

**Dịch thuật và Xử lý Ngôn ngữ:**
- `Hy-MT2` (11) của [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|Tencent]] Hunyuan là dòng mô hình [[Radar — Mô hình AI & Ứng dụng Chuyên biệt|dịch thuật đa ngôn ngữ]] "suy nghĩ nhanh" (1.8B, 7B, 30B-A3B MoE) được thiết kế cho các kịch bản thực tế phức tạp, hỗ trợ dịch giữa 33 ngôn ngữ. Phiên bản 1.8B có thể triển khai trên thiết bị với kích thước chỉ 440 MB và tốc độ nhanh hơn 1.5 lần nhờ lượng tử hóa AngelSlim 1.25-bit.
- `Mimi` (15) là công cụ dịch phụ đề trực tiếp từ âm thanh máy tính hoặc micrô, hỗ trợ macOS, Windows, Linux. Nó có thể sử dụng các dịch vụ đám mây như AliCloud, Google Gemini, hoặc các dịch vụ cục bộ của Apple (Apple Speech/Translate) để nhận diện và dịch.

**OCR và Xử lý Tài liệu:**
- `Umi-OCR` (6) là phần mềm OCR mã nguồn mở, miễn phí, chạy offline cho [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] và Linux. Nó hỗ trợ chụp màn hình, nhập ảnh hàng loạt, nhận diện tài liệu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], loại bỏ [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]]/header/footer và mã QR, với các engine như Rapid-OCR và Paddle-OCR.
- `olmocr` (29) của AllenAI là bộ công cụ chuyển đổi [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] và các định dạng tài liệu dựa trên hình ảnh thành văn bản [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] sạch, dễ đọc cho việc huấn luyện LLM. Nó hỗ trợ công thức, bảng, chữ viết tay, loại bỏ header/footer và duy trì thứ tự đọc tự nhiên, với chi phí hiệu quả (<$200/triệu trang).

**AI Sáng tạo và 3D:**
- `LingBot-Map` (13) là mô hình nền tảng 3D feed-forward cho tái tạo 3D streaming, đạt hiệu suất cao (~20 FPS) trên các chuỗi dài và kết quả vượt trội so với các phương pháp hiện có. Đây là một ứng cử viên giải thưởng ECCV 2026.
- `ArtCraft` (39) là một IDE cho việc tạo hình ảnh và video AI tương tác, cung cấp các công cụ trực quan để kiểm soát bố cục, nhận diện nhân vật và vị trí camera, cho phép người dùng xây dựng cảnh trước khi tạo ra sản phẩm cuối cùng.
- `anatomy` (18) là một trình khám phá giải phẫu người 3D tương tác được xây dựng bằng three.js và GPT 5.6 Sol, cung cấp một cách tiếp cận mới để học và khám phá cơ thể người.

**Hạ tầng AI:**
- `DeepGEMM` (34) của DeepSeek-AI là thư viện kernel tensor core hiệu suất cao, thống nhất các phép tính cốt lõi của các mô hình ngôn ngữ lớn hiện đại (GEMMs [[Radar — Tối ưu hóa suy luận mô hình Diffusion trên GPU RTX|FP8]], FP4, BF16, MoE hợp nhất, MQA scoring, HyperConnection) vào một [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn|codebase]] [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] duy nhất, được biên dịch tại runtime thông qua DeepJIT. Nó đạt hiệu suất ngang hoặc vượt trội so với các thư viện chuyên biệt.

**Giao diện Chat Đa mô hình:**
- `G0DM0D3` (27) là giao diện chat đa mô hình mã nguồn mở, minh bạch về quyền riêng tư, được xây dựng cho các hacker, nhà triết học và những người mày mò hệ thống. Nó hỗ trợ hơn 60 mô hình OpenRouter, 44 mô hình Venice hoặc các [[Radar — Tranh luận về triết lý phát triển AI và mô hình cục bộ|mô hình cục bộ]], với các tính năng như GODMODE CLASSIC và ULTRAPLINIAN để đánh giá phản hồi.

---

## Nguồn (9)
- [[2026-10-11_radar_hiroi-soraUmi-OCR|hiroi-sora/Umi-OCR]] · [link](https://github.com/hiroi-sora/Umi-OCR)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-11_radar_Robbyantlingbot-map|Robbyant/lingbot-map]] · [link](https://github.com/Robbyant/lingbot-map)
- [[2026-10-10_radar_yuxinoMimi|yuxino/Mimi]] · [link](https://github.com/yuxino/Mimi)
- [[2026-10-10_radar_thebuggeddevanatomy|thebuggeddev/anatomy]] · [link](https://github.com/thebuggeddev/anatomy)
- [[2026-10-09_radar_elder-pliniusG0DM0D3|elder-plinius/G0DM0D3]] · [link](https://github.com/elder-plinius/G0DM0D3)
- [[2026-10-09_radar_allenaiolmocr|allenai/olmocr]] · [link](https://github.com/allenai/olmocr)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)
- [[2026-10-07_radar_storytoldartcraft|storytold/artcraft]] · [link](https://github.com/storytold/artcraft)