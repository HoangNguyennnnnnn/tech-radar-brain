---
aliases:
- TensorRT-LLM
- mistral.rs
- Higgsfield
- GLiNER2
- Tokenizers
- PyTorch
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-09-24'
---

# Tối ưu hóa suy luận và Huấn luyện Mô hình lớn

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-09-24

## Điểm chính

- [[NVIDIA]] nâng cấp TensorRT-LLM hỗ trợ tối ưu hóa cho [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]] trên kiến trúc Blackwell và tăng tốc sinh video qua lượng tử hóa GEMM/Attention.
- mistral.rs hỗ trợ suy luận LLM linh hoạt bằng Rust, tích hợp mô hình Muse Glimmer 30B, DiffusionGemma và các kỹ năng tương thích OpenAI.
- Higgsfield là khung điều phối GPU và ML mã nguồn mở, hỗ trợ huấn luyện các mô hình có quy mô từ hàng tỷ đến hàng nghìn tỷ tham số.
- GLiNER2 giới thiệu mô hình trích xuất thông tin và [[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization|phân loại văn bản]] cục bộ dựa trên schema, tối ưu hóa chạy trên CPU.
- [[Hugging Face]] phát triển thư viện tokenizers v1.0.0.rc.0 tối ưu hóa hiệu năng cho nghiên cứu và sản xuất.
- Dự án "train-llm-from-scratch" cung cấp hướng dẫn và mã nguồn PyTorch thuần để huấn luyện LLM từ tiền huấn luyện đến căn chỉnh GRPO.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa suy luận và Huấn luyện Mô hình lớn (chi tiết)|Tối ưu hóa suy luận và Huấn luyện Mô hình lớn — chi tiết]]

## Nguồn (6)
- [[2026-09-24_radar_huggingfacetokenizers|huggingface/tokenizers]] · [link](https://github.com/huggingface/tokenizers)
- [[2026-09-22_radar_FareedKhan-devtrain-llm-from-s|FareedKhan-dev/train-llm-from-scratch]] · [link](https://github.com/FareedKhan-dev/train-llm-from-scratch)
- [[2026-09-21_radar_higgsfield-aihiggsfield|higgsfield-ai/higgsfield]] · [link](https://github.com/higgsfield-ai/higgsfield)
- [[2026-09-21_radar_NVIDIATensorRT-LLM|NVIDIA/TensorRT-LLM]] · [link](https://github.com/NVIDIA/TensorRT-LLM)
- [[2026-09-21_radar_EricLBuehlermistralrs|EricLBuehler/mistral.rs]] · [link](https://github.com/EricLBuehler/mistral.rs)
- [[2026-09-20_radar_fastino-aiGLiNER2|fastino-ai/GLiNER2]] · [link](https://github.com/fastino-ai/GLiNER2)

## Liên quan
- [[Radar — Tối ưu hóa Hiệu năng LLM & Tokenization]]
- [[Radar — Mô hình nền tảng và Tối ưu hóa suy luận LLM]]
- [[Radar — Cơ sở hạ tầng Dữ liệu, Huấn luyện & Suy luận AI]]