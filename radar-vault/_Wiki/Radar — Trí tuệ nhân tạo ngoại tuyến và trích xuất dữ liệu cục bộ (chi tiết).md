---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-29
---

# Trí tuệ nhân tạo ngoại tuyến và trích xuất dữ liệu cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trí tuệ nhân tạo ngoại tuyến và trích xuất dữ liệu cục bộ]] · 10 nguồn · 🗓 2026-09-29

## Tổng hợp đầy đủ

- **Công cụ suy luận cục bộ**:
  - **NobodyWho** là một công cụ suy luận cục bộ hiệu năng cao viết bằng Rust, hỗ trợ đa nền tảng (Flutter, Python, Godot, Kotlin, Swift, React Native). Công cụ tích hợp llama.cpp cho văn bản/hình ảnh và ONNX Runtime cho chuyển đổi văn bản thành giọng nói (TTS với Kokoro, Pocket TTS), nhận dạng giọng nói (STT với Whisper) và phát hiện hoạt động giọng nói (VAD với Silero).
  - **Atomic Chat** cung cấp ứng dụng AI cục bộ chạy các mô hình mã nguồn mở (Llama, Gemma, Qwen, Mistral) và khởi tạo một máy chủ tương thích với OpenAI SDK tại địa chỉ `http://localhost:1337/v1`. Công cụ hỗ trợ công nghệ giải mã suy đoán Multi-Token Prediction ([[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]]) giúp tăng tốc độ xử lý từ 30% đến 70%.
  - **stable-diffusion.cpp** là trình suy luận mô hình khuếch tán siêu nhẹ bằng C/C++ (dựa trên ggml, tương tự llama.cpp). Dự án liên tục cập nhật các mô hình mới như Qwen-Image-2.1 (20/09/2026), LTX-2.5 (20/08/2026), MiniMax-H3, và FLUX.2-dev.
- **Tác nhân tự trị cục bộ**:
  - **AgenticSeek** là giải pháp thay thế Manus AI chạy 100% trên phần cứng của người dùng. Công cụ có khả năng tự duyệt web, trích xuất thông tin, điền biểu mẫu, viết và sửa lỗi mã nguồn (Python, C, Go, Java) và tự động phân chia các tác vụ phức tạp mà không phụ thuộc vào đám mây.
  - **Laya** hoạt động như một trung tâm thông báo AI cục bộ. Công cụ sử dụng n8n chạy cục bộ để chuẩn hóa các sự kiện từ Slack, Gmail, GitHub, Jira, Notion, Outlook, sau đó dùng LLM cục bộ (qua Ollama, LM Studio) hoặc đám mây để phân loại, nghiên cứu và chuẩn bị sẵn các thẻ hành động (Action Cards) cho người dùng phê duyệt.
- **Trích xuất và trực quan hóa dữ liệu**:
  - **langextract** của Google là thư viện Python sử dụng LLM để trích xuất thông tin có cấu trúc từ tài liệu (như ghi chú lâm sàng, báo cáo y tế). Điểm đặc biệt là khả năng ánh xạ chính xác từng thông tin được trích xuất về vị trí gốc trong văn bản nguồn để người dùng dễ dàng xác minh trực quan.
  - **[[Radar — AI cục bộ (Local AI), Phân tích dữ liệu và Bảo mật trên thiết bị|Data Formulator]]** của Microsoft là hệ thống phân tích dữ liệu tương tác tích hợp AI. Phiên bản 0.8 beta 1 hợp nhất quy trình tải dữ liệu, đặt câu hỏi và phân nhánh ngữ cảnh (Data Threads) để khám phá thông tin chuyên sâu mà không bị mất dấu vết lịch sử trò chuyện. Biểu đồ được xây dựng trên ngôn ngữ trực quan hóa mã nguồn mở Flint.
  - **llm-wiki-compiler** (llmwiki) là trình biên dịch tri thức giúp chuyển đổi các thư mục nguồn thô thành một wiki markdown liên kết chặt chẽ, có thể truy xuất nguồn gốc trích dẫn, lấy cảm hứng từ mô hình LLM Wiki của Andrej Karpathy.
  - **Lap** là trình quản lý ảnh cục bộ, mã nguồn mở cho Windows, macOS và Linux. Ứng dụng tích hợp các công cụ AI chạy offline để tìm kiếm ảnh bằng văn bản, nhận diện khuôn mặt, tìm ảnh tương đồng và tự động gắn thẻ thông minh mà không cần tải ảnh lên đám mây.

---

## Nguồn (10)
- [[2026-09-29_radar_microsoftdata-formulator|microsoft/data-formulator]] · [link](https://github.com/microsoft/data-formulator)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-09-26_radar_leejetstable-diffusioncpp|leejet/stable-diffusion.cpp]] · [link](https://github.com/leejet/stable-diffusion.cpp)
- [[2026-09-26_radar_julyx10lap|julyx10/lap]] · [link](https://github.com/julyx10/lap)
- [[2026-09-26_radar_aayushchlaya|aayushch/laya]] · [link](https://github.com/aayushch/laya)
- [[2026-09-26_radar_atomicstratallm-wiki-compiler|atomicstrata/llm-wiki-compiler]] · [link](https://github.com/atomicstrata/llm-wiki-compiler)
- [[2026-09-26_radar_FosowlagenticSeek|Fosowl/agenticSeek]] · [link](https://github.com/Fosowl/agenticSeek)
- [[2026-09-25_radar_AtomicBot-aiAtomic-Chat|AtomicBot-ai/Atomic-Chat]] · [link](https://github.com/AtomicBot-ai/Atomic-Chat)