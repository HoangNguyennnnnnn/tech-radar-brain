---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["TensorFold", "NobodyWho", "rizzo-pii", "LangExtract", "Data Formulator", "AutoShorts", "InferenceX", "TensorFlow", "Local LLM", "Rizzo-PII"]
updated: 2026-12-03
status: draft
source_count: 10
---

# Suy luận LLM Local và Xử lý Dữ liệu Bảo mật

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- TensorFold hỗ trợ giải mã LLM cực nhanh và chính xác trên Apple Silicon (MLX) và GPU [[NVIDIA]] qua API tương thích OpenAI.
- NobodyWho là công cụ suy luận ngoại tuyến gọn nhẹ, hỗ trợ gọi công cụ an toàn và tích hợp đa phương tiện (TTS/STT).
- Rizzo-PII cung cấp giải pháp ẩn danh hóa dữ liệu cá nhân (PII) cục bộ trước khi gửi đến các LLM đám mây để đảm bảo tuân thủ GDPR.
- LangExtract của Google giúp trích xuất thông tin có cấu trúc từ văn bản phi cấu trúc với khả năng đối chiếu nguồn gốc chính xác.
- InferenceX đóng vai trò là nền tảng nghiên cứu và đo kiểm ([[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]]) hiệu năng suy luận mã nguồn mở cho các mô hình lớn như [[Radar — Công cụ hỗ trợ lập trình, Kiểm thử & Bảo mật bằng AI|DeepSeek]], [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]].
- Ra mắt Chandra OCR 2 với cải tiến vượt bậc trong việc xử lý bảng biểu phức tạp, công thức toán học và chữ viết tay trên 90+ ngôn ngữ.
- UniMate (SIGGRAPH Asia 2026) giới thiệu mô hình thống nhất đầu tiên có khả năng tạo hoạt ảnh cho nhiều cấu trúc xương đa dạng (người, thú, côn trùng).
- InferenceX ra mắt [[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent|AgentX]] - bảng [[Radar — Sự trỗi dậy của Tác nhân AI (AI Agents) và Đánh giá Hiệu năng|đánh giá hiệu năng]] agent thực tế đầu tiên hỗ trợ ngữ cảnh dài 1 triệu token và hội thoại đa lượt.
- TensorFold tối ưu hóa tốc độ giải mã (decoding) LLM trên Apple Silicon và GPU [[NVIDIA]] thông qua API tương thích OpenAI.
- rizzo-pii cung cấp giải pháp ẩn danh thông tin cá nhân (PII) cục bộ cho văn bản pháp lý tiếng Ý trước khi gửi lên các LLM đám mây.
- InferenceX ra mắt [[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent|AgentX]], [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] mã nguồn mở đầu tiên hỗ trợ ngữ cảnh dài hơn 1 triệu token và hội thoại nhiều lượt.
- TensorFold hỗ trợ giải mã mô hình ngôn ngữ lớn (LLM) tốc độ cao trên Apple Silicon (MLX) và GPU [[NVIDIA]] qua API tương thích OpenAI.
- NobodyWho là công cụ suy luận [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ|LLM cục bộ]], đa phương tiện (văn bản, hình ảnh, âm thanh) chạy ngoại tuyến trên nhiều thiết bị.
- UniMate giới thiệu mô hình thống nhất đầu tiên có khả năng tạo chuyển động (animation) cho nhiều cấu trúc xương (skeleton) đa dạng.
- rizzo-pii ra mắt mô hình phân loại token 0.3B tham số giúp ẩn danh thông tin cá nhân (PII) cục bộ cho văn bản pháp lý tiếng Ý trước khi gửi lên LLM đám mây.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Suy luận LLM Local và Xử lý Dữ liệu Bảo mật (chi tiết)|Suy luận LLM Local và Xử lý Dữ liệu Bảo mật — chi tiết]]

## Nguồn (10)
- [[2026-10-01_radar_SemiAnalysisAIInferenceX|SemiAnalysisAI/InferenceX]] · [link](https://github.com/SemiAnalysisAI/InferenceX)
- [[2026-09-30_radar_ashhartTensorFold|ashhart/TensorFold]] · [link](https://github.com/ashhart/TensorFold)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-10-02_radar_JayWebtechautoshorts|JayWebtech/autoshorts]] · [link](https://github.com/JayWebtech/autoshorts)
- [[2026-09-29_radar_microsoftdata-formulator|microsoft/data-formulator]] · [link](https://github.com/microsoft/data-formulator)
- [[2026-10-05_radar_datalab-tochandra|datalab-to/chandra]] · [link](https://github.com/datalab-to/chandra)
- [[2026-10-04_radar_Friedrich-MUniMate|Friedrich-M/UniMate]] · [link](https://github.com/Friedrich-M/UniMate)

## Liên quan
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]]
- [[Radar — AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị (chi tiết)]]
- [[Radar — Trình chạy mô hình (Inference) và Thư viện AI cục bộ]]
- [[Radar — AI & Mô hình hóa dữ liệu chuyên sâu]]
- [[Radar — Sáng tạo Đồ họa, Hoạt ảnh và Video bằng AI]]
- [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI]]
- [[Radar — Tài liệu học tập, Nghiên cứu & Phát triển bản thân]]
- [[Radar — Nghiên cứu học thuật & Kỹ thuật tối ưu hóa AI]]
- [[Radar — Thư viện Lập trình, Phát triển Web & Nghiên cứu Hiệu năng]]
- [[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent]]
- [[Radar — Hạ tầng, Hiệu năng & Tối ưu hóa AI]]
