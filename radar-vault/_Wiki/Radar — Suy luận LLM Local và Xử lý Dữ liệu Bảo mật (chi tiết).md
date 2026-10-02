---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-10-02
---

# Suy luận LLM Local và Xử lý Dữ liệu Bảo mật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Suy luận LLM Local và Xử lý Dữ liệu Bảo mật]] · 8 nguồn · 🗓 2026-10-02

## Tổng hợp đầy đủ

- **TensorFold**: Thư viện phục vụ các mô hình ngôn ngữ lớn trên Apple Silicon và GPU NVIDIA thông qua API tương thích với OpenAI. TensorFold cung cấp các nhân (kernels) tối ưu riêng cho từng dòng mô hình và cơ chế xác thực bản nháp (draft verification). Thư viện hỗ trợ các mô hình như Nemotron 3.5 Lightning (30B), Qwen3.8 (27B & Flash Next), GLM-5.3-Flash, và Gemma 4 (26B).
- **NobodyWho**: Engine suy luận ngoại tuyến chạy cục bộ trên nhiều thiết bị (hỗ trợ Flutter, Python, Godot, Kotlin, Swift, React Native thông qua nhân Rust). Công cụ hỗ trợ tải mô hình trực tiếp từ [[Hugging Face]], tự động tạo ngữ pháp cấu trúc từ chữ ký hàm để gọi công cụ nhanh chóng, xử lý đa phương thức (hình ảnh, âm thanh), chuyển văn bản thành giọng nói (Kokoro, Pocket TTS) và chuyển giọng nói thành văn bản (Whisper, Silero VAD).
- **rizzo-pii**: Giải pháp bảo vệ quyền riêng tư cục bộ dành cho văn bản pháp lý tiếng Ý. Sử dụng mô hình phân loại token mmBERT/ModernBERT dung lượng nhẹ (~0.3B tham số, chiếm ~0.5 GB RAM trên CPU) để phát hiện 22 danh mục dữ liệu cá nhân (bao gồm mã số thuế, mã số VAT, dữ liệu địa chính của Ý). Quy trình hoạt động khép kín: ẩn danh cục bộ bằng nhãn giữ chỗ -> gửi văn bản đã ẩn danh tới LLM đám mây -> khôi phục dữ liệu gốc cục bộ từ từ điển mã hóa.
- **LangExtract**: Thư viện Python phát triển bởi Google, sử dụng LLM để trích xuất thông tin có cấu trúc từ tài liệu phi cấu trúc (như ghi chú lâm sàng, báo cáo y khoa). Điểm nổi bật là khả năng định vị nguồn chính xác (source grounding), ánh xạ từng thông tin trích xuất về vị trí gốc trong văn bản để người dùng dễ dàng xác minh trực quan.
- **Data Formulator**: Hệ thống phân tích dữ liệu tương tác do Microsoft phát triển, tích hợp các [[AI Agent]]. Phiên bản 0.8 beta 1 giới thiệu quy trình hợp nhất cho phép người dùng tải dữ liệu, đặt câu hỏi và phân nhánh các câu hỏi (Data Threads) để so sánh các hướng phân tích mà không mất ngữ cảnh. Biểu đồ được xây dựng dựa trên ngôn ngữ trực quan hóa mã nguồn mở Flint.
- **InferenceX**: Nền tảng nghiên cứu suy luận mã nguồn mở được tin dùng bởi các đơn vị vận hành nhà máy token nghìn tỷ USD như OpenAI, Meta, Microsoft. Dự án cung cấp các bộ benchmark như InferenceX-e2e (đo hiệu năng suy luận đầu cuối), CollectiveX (truyền thông mạng), OperatorX (nhân tính toán) và AgentX (đánh giá agentic ngữ cảnh dài 1 triệu token). Hỗ trợ các mô hình mới như DeepSeek V4.1 Flash, Qwen3.8-Flash-Next và GLM5.3.
- **TensorFlow**: Nền tảng học máy mã nguồn mở toàn diện của Google. TensorFlow cung cấp hệ sinh thái thư viện linh hoạt cho các nhà nghiên cứu và nhà phát triển, hỗ trợ các API ổn định cho Python và C++, đồng thời tương thích với các thiết bị phần cứng tăng tốc qua Device Plugins (như CUDA cho Windows/Ubuntu và Metal cho macOS).
- **AutoShorts**: Ứng dụng desktop chạy cục bộ (Tauri 2 + React + TSX + Rust + SQLite) giúp chuyển đổi các bản ghi âm/video dài thành các đoạn clip ngắn dọc (9:16). Quy trình tự động bao gồm: nhập phương tiện, trích xuất âm thanh, chuyển chữ bằng Deepgram, phân tích và xếp hạng khoảnh khắc lan truyền bằng DeepSeek hoặc Claude, và tự động cắt khung hình bằng FFmpeg.

## Nguồn (8)
- [[2026-10-02_radar_JayWebtechautoshorts|JayWebtech/autoshorts]] · [link](https://github.com/JayWebtech/autoshorts)
- [[2026-10-01_radar_SemiAnalysisAIInferenceX|SemiAnalysisAI/InferenceX]] · [link](https://github.com/SemiAnalysisAI/InferenceX)
- [[2026-09-30_radar_ashhartTensorFold|ashhart/TensorFold]] · [link](https://github.com/ashhart/TensorFold)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)
- [[2026-09-29_radar_microsoftdata-formulator|microsoft/data-formulator]] · [link](https://github.com/microsoft/data-formulator)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)