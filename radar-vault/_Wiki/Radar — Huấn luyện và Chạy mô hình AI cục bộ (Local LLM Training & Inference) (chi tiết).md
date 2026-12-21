---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-25'
---

# Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)]] · 1 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

- **[[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|Unsloth Studio]] (Beta)**: Công cụ cho phép người dùng cá nhân chạy và tinh chỉnh (train) các mô hình văn bản, âm thanh, nhúng (embedding) và thị giác cục bộ trên máy tính cá nhân mà không cần phụ thuộc vào đám mây.
- **Khả năng tương thích mô hình**: Hỗ trợ trực tiếp các dòng mô hình mới nhất như Kimi K3, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|Gemma 4]], [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].6, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]], GLM, Llama 4, [[Radar — Mô hình AI và Tối ưu hóa hiệu năng|Mistral]] và Phi-4. Nhóm phát triển đã làm việc trực tiếp với các đội ngũ đứng sau các mô hình này để sửa lỗi và cải thiện độ chính xác.
- **Tính năng suy luận & Xuất bản**:
  - Hỗ trợ gọi công cụ (tool calling) và tìm kiếm web.
  - Cho phép LLM thử nghiệm mã nguồn trong môi trường sandbox (tương tự Claude artifacts).
  - Cung cấp endpoint API tương thích với OpenAI/Anthropic để kết nối các [[Radar — Tranh luận về triết lý phát triển AI và mô hình cục bộ|mô hình cục bộ]] vào các công cụ như Claude Code hay Codex.
  - Hỗ trợ xuất mô hình sang định dạng [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]] hoặc 16-bit safetensors.

---

## Nguồn (1)
- [[2026-08-03_radar_unslothaiunsloth|unslothai/unsloth]] · [link](https://github.com/unslothai/unsloth)

## Liên quan
- [[Radar — Công cụ AI cục bộ & Tối ưu hóa mô hình]]
- [[Radar — Thư viện định nghĩa mô hình học máy]]