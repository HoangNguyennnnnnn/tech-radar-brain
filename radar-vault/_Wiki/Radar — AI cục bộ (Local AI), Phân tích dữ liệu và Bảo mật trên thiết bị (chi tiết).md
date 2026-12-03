---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-10-03'
---

# AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị]] · 8 nguồn · 🗓 2026-09-30

## Tổng hợp đầy đủ

- **Inference cục bộ hiệu năng cao**: *NobodyWho* là một công cụ suy luận đa nền tảng (Rust, Flutter, llama.cpp, ONNX) cho phép chạy LLM cục bộ, hỗ trợ gọi hàm (tool calling) tự động, xử lý đa phương tiện (hình ảnh, âm thanh) và chuyển đổi văn bản - giọng nói (Whisper, Kokoro). *Cognee* cung cấp nền tảng bộ nhớ dài hạn mã nguồn mở cho các agent bằng cách chuyển đổi tài liệu thành đồ thị tri thức chạy trên CPU cục bộ.
- **[[Radar — Rủi rủi vận hành, bảo mật dữ liệu và gánh nặng chi phí của các mô hình AI lớn|Bảo mật dữ liệu]] và Sandbox**: *[[Radar — AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị|rizzo-pii]]* sử dụng mô hình phân loại token siêu nhẹ 0.3B (mmBERT/ModernBERT) để phát hiện và ẩn danh hóa 22 danh mục dữ liệu cá nhân (đặc biệt là các định danh pháp lý Ý) theo quy trình đảo ngược trước khi gửi tài liệu đến ChatGPT/Claude. *Monty* (từ Pydantic) là một sandbox Python viết bằng Rust, khởi động dưới 1ms, cô lập hoàn toàn hệ thống tệp và mạng của máy chủ để thực thi an toàn các đoạn mã do AI viết ra.
- **Ứng dụng phân tích và Tự động hóa**: *Data Formulator* (phiên bản 0.8 beta của Microsoft) cung cấp không gian làm việc trực quan để khám phá dữ liệu, sử dụng AI agent và ngôn ngữ biểu đồ Flint để tạo ra các phân tích sâu sắc thông qua các luồng dữ liệu (Data Threads). *Laya* đóng vai trò là trung tâm điều khiển thông báo AI cục bộ, tổng hợp dữ liệu từ Slack, Gmail, Jira, Notion qua Ollama/LM Studio để chuẩn bị sẵn các thẻ hành động (Action Cards) cho người dùng phê duyệt. *agenticSeek* được phát triển như một giải pháp thay thế hoàn toàn cục bộ cho Manus AI, hỗ trợ duyệt web, lập trình và thực hiện các tác vụ phức tạp mà không cần API đám mây. *langextract* của Google là thư viện Python giúp trích xuất thông tin có cấu trúc từ văn bản không cấu trúc với khả năng đối chiếu nguồn gốc chính xác.

## Nguồn (8)
- [[2026-09-30_radar_topoteretescognee|topoteretes/cognee]] · [link](https://github.com/topoteretes/cognee)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)
- [[2026-09-29_radar_microsoftdata-formulator|microsoft/data-formulator]] · [link](https://github.com/microsoft/data-formulator)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)
- [[2026-09-26_radar_pydanticmonty|pydantic/monty]] · [link](https://github.com/pydantic/monty)
- [[2026-09-26_radar_aayushchlaya|aayushch/laya]] · [link](https://github.com/aayushch/laya)
- [[2026-09-26_radar_FosowlagenticSeek|Fosowl/agenticSeek]] · [link](https://github.com/Fosowl/agenticSeek)

## Liên quan
- [[Radar — Suy luận LLM Local và Xử lý Dữ liệu Bảo mật]]