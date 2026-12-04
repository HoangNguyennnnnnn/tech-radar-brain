---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-29'
---

# Trình chạy mô hình (Inference) và Thư viện AI cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình chạy mô hình (Inference) và Thư viện AI cục bộ]] · 8 nguồn · 🗓 2026-09-27

## Tổng hợp đầy đủ

- **Trình chạy mô hình cục bộ**: `NobodyWho` (tin 8) là một công cụ suy luận LLM cục bộ viết bằng Rust (sử dụng llama.cpp và ONNX Runtime), hỗ trợ gọi hàm (tool calling) an toàn và tích hợp TTS/STT. `Atomic Chat` (tin 39) chạy một máy chủ tương thích OpenAI tại localhost, hỗ trợ kỹ thuật Speculative Decoding (MTP) giúp tăng tốc độ xử lý từ 30-70%. `tokenizers` (tin 42) của [[Hugging Face]] tiến gần tới phiên bản v1.0.0 với các cải tiến hiệu năng vượt trội trên Rust, Python và Node.js.
- **Trích xuất và Xử lý dữ liệu**: `LangExtract` (tin 10) là thư viện Python của Google giúp trích xuất thông tin có cấu trúc từ văn bản phi cấu trúc (như bệnh án, báo cáo) với khả năng ánh xạ chính xác vị trí nguồn để xác minh. `Laya` (tin 23) là trung tâm thông báo AI cục bộ, tổng hợp thông báo từ Slack, Gmail, GitHub bằng LLM cục bộ (qua Ollama/LM Studio) để chuẩn bị sẵn các thẻ hành động (Action Cards).
- **Kết nối dữ liệu cá nhân**: `wx-cli` (tin 48) giải mã và truy vấn cơ sở dữ liệu WeChat trên macOS cục bộ, biến lịch sử chat và tin nhắn thời gian thực thành nguồn dữ liệu cho các Agent như Claude Code hay Cursor. `Lap` (tin 16) là trình quản lý ảnh offline-first cho thư viện ảnh lớn, tích hợp tìm kiếm [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AI cục bộ]] và nhận diện khuôn mặt mà không cần tải ảnh lên đám mây.
- **Huấn luyện**: Dự án `train-llm-from-scratch` (tin 58) cung cấp hướng dẫn và mã nguồn PyTorch thuần túy để tự huấn luyện một mô hình LLM từ văn bản thô đến căn chỉnh suy luận (SFT, PPO, DPO, GRPO) trên một GPU duy nhất.

## Nguồn (8)
- [[2026-09-27_radar_nobodywho-ooonobodywho|nobodywho-ooo/nobodywho]] · [link](https://github.com/nobodywho-ooo/nobodywho)
- [[2026-09-27_radar_googlelangextract|google/langextract]] · [link](https://github.com/google/langextract)
- [[2026-09-26_radar_julyx10lap|julyx10/lap]] · [link](https://github.com/julyx10/lap)
- [[2026-09-26_radar_aayushchlaya|aayushch/laya]] · [link](https://github.com/aayushch/laya)
- [[2026-09-25_radar_AtomicBot-aiAtomic-Chat|AtomicBot-ai/Atomic-Chat]] · [link](https://github.com/AtomicBot-ai/Atomic-Chat)
- [[2026-09-24_radar_huggingfacetokenizers|huggingface/tokenizers]] · [link](https://github.com/huggingface/tokenizers)
- [[2026-09-22_radar_pandorafuturewx-cli|pandorafuture/wx-cli]] · [link](https://github.com/pandorafuture/wx-cli)
- [[2026-09-22_radar_FareedKhan-devtrain-llm-from-s|FareedKhan-dev/train-llm-from-scratch]] · [link](https://github.com/FareedKhan-dev/train-llm-from-scratch)

## Liên quan
- [[Radar — Trí tuệ nhân tạo ngoại tuyến và trích xuất dữ liệu cục bộ]]