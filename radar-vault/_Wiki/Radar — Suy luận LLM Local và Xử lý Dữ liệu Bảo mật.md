---
aliases:
- TensorFold
- NobodyWho
- rizzo-pii
- LangExtract
- Data Formulator
- AutoShorts
- InferenceX
- TensorFlow
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-10-02'
---

# Suy luận LLM Local và Xử lý Dữ liệu Bảo mật

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-10-02

## Điểm chính

- TensorFold hỗ trợ suy luận và giải mã LLM tốc độ cao, chính xác trên Apple Silicon (MLX) và [[NVIDIA]] GPU (CUDA) thông qua API tương thích OpenAI.
- NobodyWho là engine suy luận LLM cục bộ đa nền tảng, hỗ trợ gọi hàm tự động, đầu vào đa phương thức và tích hợp sẵn các mô hình TTS/STT như Kokoro, Whisper.
- rizzo-pii sử dụng mô hình nhỏ 0.3B mmBERT/ModernBERT chạy local để ẩn danh 22 danh mục dữ liệu cá nhân (PII) trong văn bản pháp lý tiếng Ý trước khi gửi tới LLM đám mây.
- LangExtract (Google) là thư viện Python giúp trích xuất thông tin có cấu trúc từ văn bản phi cấu trúc với khả năng định vị nguồn chính xác và trực quan hóa.
- Data Formulator (Microsoft) kết hợp [[AI Agent]] và giao diện trực quan để kết nối, khám phá và phân tích dữ liệu thông qua các luồng hội thoại phân nhánh (Data Threads).
- InferenceX cung cấp nền tảng nghiên cứu suy luận mã nguồn mở và các bài đánh giá hiệu năng (benchmarks) như AgentX cho các mô hình DeepSeek, Qwen, GLM.
- TensorFlow tiếp tục duy trì hệ sinh thái học máy mã nguồn mở toàn diện của Google với các API ổn định cho Python và C++.
- AutoShorts tự động hóa quy trình chuyển đổi video/audio dài thành các đoạn clip ngắn dọc (9:16) chạy local bằng Tauri, Rust, FFmpeg và phân tích khoảnh khắc qua [[Radar — Công cụ hỗ trợ lập trình, Kiểm thử & Bảo mật bằng AI|DeepSeek]]/Claude.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Suy luận LLM Local và Xử lý Dữ liệu Bảo mật (chi tiết)|Suy luận LLM Local và Xử lý Dữ liệu Bảo mật — chi tiết]]

## Nguồn (8)
- [[2026-10-02_radar_JayWebtechautoshorts|JayWebtech/autoshorts]] · [link](https://github.com/JayWebtech/autoshorts)
- [[2026-10-01_radar_SemiAnalysisAIInferenceX|SemiAnalysisAI/InferenceX]] · [link](https://github.com/SemiAnalysisAI/InferenceX)
- [[2026-09-30_radar_ashhartTensorFold|ashhart/TensorFold]] · [link](https://github.com/ashhart/TensorFold)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)
- [[2026-09-29_radar_microsoftdata-formulator|microsoft/data-formulator]] · [link](https://github.com/microsoft/data-formulator)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)

## Liên quan
- [[Radar — AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị]]