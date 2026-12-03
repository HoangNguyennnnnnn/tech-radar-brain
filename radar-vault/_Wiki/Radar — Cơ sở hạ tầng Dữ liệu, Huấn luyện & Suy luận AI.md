---
aliases:
- TensorRT-LLM
- TimesFM 3.0
- Higgsfield
- GLiNER2
- mistral.rs
- HelixDB
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-09-24'
---

# Cơ sở hạ tầng Dữ liệu, Huấn luyện & Suy luận AI

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🆕 Mới 2026-09-22

## Điểm chính

- Google Research phát hành TimesFM 3.0 hỗ trợ dự báo chuỗi thời gian đa biến bản xứ (multivariate time-series forecasting).
- [[NVIDIA]] TensorRT-LLM tối ưu hóa suy luận cho các mô hình lớn (như [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]] trên kiến trúc Blackwell) và các tác vụ Agent.
- Higgsfield cung cấp khung điều phối GPU mã nguồn mở, hỗ trợ ZeRO-3 Deepspeed để huấn luyện các mô hình hàng nghìn tỷ tham số.
- mistral.rs hỗ trợ suy luận LLM nhanh bằng Rust, tích hợp mô hình Muse Glimmer 30B và các API tương thích với OpenAI/Anthropic.
- HelixDB là cơ sở dữ liệu đồ thị-vector (graph-vector) OLTP xây dựng bằng Rust trên Object Storage phục vụ bộ nhớ của Agent.
- GLiNER2 và MinerU 4.0 tối ưu hóa việc trích xuất thông tin có cấu trúc từ văn bản và tài liệu phức tạp ([[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], Office).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ sở hạ tầng Dữ liệu, Huấn luyện & Suy luận AI (chi tiết)|Cơ sở hạ tầng Dữ liệu, Huấn luyện & Suy luận AI — chi tiết]]

## Nguồn (9)
- [[2026-09-22_radar_HelixDBhelix-db|HelixDB/helix-db]] · [link](https://github.com/HelixDB/helix-db)
- [[2026-09-22_radar_FareedKhan-devtrain-llm-from-s|FareedKhan-dev/train-llm-from-scratch]] · [link](https://github.com/FareedKhan-dev/train-llm-from-scratch)
- [[2026-09-21_radar_openaiopenai-python|openai/openai-python]] · [link](https://github.com/openai/openai-python)
- [[2026-09-21_radar_higgsfield-aihiggsfield|higgsfield-ai/higgsfield]] · [link](https://github.com/higgsfield-ai/higgsfield)
- [[2026-09-21_radar_opendatalabMinerU|opendatalab/MinerU]] · [link](https://github.com/opendatalab/MinerU)
- [[2026-09-20_radar_fastino-aiGLiNER2|fastino-ai/GLiNER2]] · [link](https://github.com/fastino-ai/GLiNER2)
- [[2026-09-21_radar_EricLBuehlermistralrs|EricLBuehler/mistral.rs]] · [link](https://github.com/EricLBuehler/mistral.rs)
- [[2026-09-21_radar_NVIDIATensorRT-LLM|NVIDIA/TensorRT-LLM]] · [link](https://github.com/NVIDIA/TensorRT-LLM)
- [[2026-09-19_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)

## Liên quan
- [[Radar — Tối ưu hóa suy luận và Huấn luyện Mô hình lớn]]
- [[Radar — Mô hình nền tảng và Khung huấn luyện AI]]
- [[Radar — Mô hình nền tảng và Tối ưu hóa suy luận LLM (chi tiết)]]
- [[Radar — Mô hình nền tảng và Tối ưu hóa suy luận LLM]]