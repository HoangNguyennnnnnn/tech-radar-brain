---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-10-09'
---

# Mô hình AI chuyên dụng, Suy luận & Bảo mật dữ liệu (Specialized AI Models — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI chuyên dụng, Suy luận & Bảo mật dữ liệu (Specialized AI Models]] · 6 nguồn · 🗓 2026-10-05

## Tổng hợp đầy đủ

- **[[Radar — Mô hình AI chuyên dụng, Suy luận & Bảo mật dữ liệu (Specialized AI Models|Chandra OCR 2]]**: Mô hình Document Intelligence thế hệ mới (phát hành tháng 3/2026) giúp chuyển đổi hình ảnh và PDF thành HTML/Markdown/JSON có cấu trúc. Đạt điểm số cao trên benchmark olmocr, hỗ trợ hơn 90 ngôn ngữ, nhận diện chữ viết tay và tái dựng biểu mẫu (bao gồm cả checkbox) chính xác.
- **UniMate**: Mô hình thống nhất được chấp nhận tại SIGGRAPH Asia 2026, cho phép tạo hoạt ảnh cho các cấu trúc xương đa dạng (hai chân, bốn chân, chim, sinh vật biển, côn trùng, v.v.). Đi kèm bộ dữ liệu UniML3D gồm 13.006 chuỗi chuyển động ghép cặp với văn bản.
- **InferenceX & [[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent|AgentX]]**: Nền tảng nghiên cứu suy luận mã nguồn mở. [[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent|AgentX]] là [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] mã nguồn mở (Apache 2.0) đầu tiên trên thế giới đánh giá agent trên ngữ cảnh dài hơn 1 triệu token và hội thoại đa lượt. Đã cập nhật bảng thử nghiệm cho DeepSeek V4.1 Flash và Qwen3.8-Flash-Next hỗ trợ dự đoán đa token ([[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]]) gốc.
- **TensorFold**: Công cụ phục vụ mô hình ngôn ngữ tốc độ cao trên Apple Silicon (MLX) và GPU [[NVIDIA]] ([[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]]) thông qua API tương thích OpenAI. Hỗ trợ các mô hình như Nemotron 3.5 Lightning 30B, Qwen3.8, GLM-5.3-Flash và [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|Gemma 4]] 26B.
- **rizzo-pii**: Công cụ bảo vệ quyền riêng tư cục bộ (local-first) dành cho văn bản pháp lý tiếng Ý. Sử dụng mô hình phân loại token siêu nhẹ (~0.3B tham số, mmBERT/ModernBERT) chạy trên CPU để phát hiện 22 danh mục dữ liệu cá nhân (bao gồm mã số thuế, mã VAT của Ý) và thực hiện quy trình ẩn danh có thể đảo ngược trước khi gửi dữ liệu đến các LLM như ChatGPT hay Claude.
- **AutoShorts**: Ứng dụng desktop chạy cục bộ (Tauri 2 + Rust + SQLite) giúp chuyển đổi video/audio dài thành các đoạn clip ngắn dọc (9:16) nhờ AI phân tích và xếp hạng các khoảnh khắc dễ lan truyền (viral), hỗ trợ DeepSeek và Claude.

## Nguồn (6)
- [[2026-10-05_radar_datalab-tochandra|datalab-to/chandra]] · [link](https://github.com/datalab-to/chandra)
- [[2026-10-04_radar_Friedrich-MUniMate|Friedrich-M/UniMate]] · [link](https://github.com/Friedrich-M/UniMate)
- [[2026-10-02_radar_JayWebtechautoshorts|JayWebtech/autoshorts]] · [link](https://github.com/JayWebtech/autoshorts)
- [[2026-10-01_radar_SemiAnalysisAIInferenceX|SemiAnalysisAI/InferenceX]] · [link](https://github.com/SemiAnalysisAI/InferenceX)
- [[2026-09-30_radar_ashhartTensorFold|ashhart/TensorFold]] · [link](https://github.com/ashhart/TensorFold)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)

## Liên quan
- [[Radar — Công nghệ OCR và Số hóa Tài liệu bằng AI]]