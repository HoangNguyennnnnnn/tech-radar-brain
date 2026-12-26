---
aliases:
- TensorRT-LLM
- mistral.rs
- TimesFM 3.0
- Higgsfield
- LongCat-Video
- Vercel AI SDK
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-10-08'
---

# Mô hình nền tảng và Tối ưu hóa suy luận LLM

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-09-21

## Điểm chính

- Google Research ra mắt TimesFM 3.0, mô hình nền tảng dự báo chuỗi thời gian hỗ trợ phân tích đa biến bản xứ.
- Meituan giới thiệu LongCat-Video, mô hình tạo video nền tảng 13.6B tham số hỗ trợ tạo video dài nhiều phút chất lượng cao.
- [[NVIDIA]] TensorRT-LLM liên tục tối ưu hóa hiệu năng suy luận cho [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]] trên kiến trúc [[Radar — Nvidia- Từ chip sang mô hình AI và chiến lược đầu tư|Blackwell]] và các tác vụ agentic.
- mistral.rs v0.8.2 tối ưu hóa hiệu năng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] trên các dòng GPU GB10, [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|B200]] và H100 SXM, hỗ trợ API tương thích Anthropic và OpenAI.
- Higgsfield cung cấp framework điều phối GPU mã nguồn mở để huấn luyện các mô hình có quy mô từ hàng tỷ đến hàng nghìn tỷ tham số.
- Thư viện OpenAI Python cập nhật hỗ trợ cho các mô hình thế hệ mới như [[Radar — LLM trong pháp lý — thẩm phán AI, hợp đồng, tuyển dụng, M&A|gpt-5]].5 thông qua Responses API.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình nền tảng và Tối ưu hóa suy luận LLM (chi tiết)|Mô hình nền tảng và Tối ưu hóa suy luận LLM — chi tiết]]

## Nguồn (7)
- [[2026-09-21_radar_EricLBuehlermistralrs|EricLBuehler/mistral.rs]] · [link](https://github.com/EricLBuehler/mistral.rs)
- [[2026-09-21_radar_openaiopenai-python|openai/openai-python]] · [link](https://github.com/openai/openai-python)
- [[2026-09-21_radar_NVIDIATensorRT-LLM|NVIDIA/TensorRT-LLM]] · [link](https://github.com/NVIDIA/TensorRT-LLM)
- [[2026-09-21_radar_higgsfield-aihiggsfield|higgsfield-ai/higgsfield]] · [link](https://github.com/higgsfield-ai/higgsfield)
- [[2026-09-19_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)
- [[2026-09-18_radar_vercelai|vercel/ai]] · [link](https://github.com/vercel/ai)
- [[2026-09-18_radar_meituan-longcatLongCat-Video|meituan-longcat/LongCat-Video]] · [link](https://github.com/meituan-longcat/LongCat-Video)

## Liên quan
- [[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI]]
- [[Radar — Tối ưu hóa suy luận và Huấn luyện Mô hình lớn]]
- [[Radar — Cơ sở hạ tầng Dữ liệu, Huấn luyện & Suy luận AI]]
- [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)]]
- [[Radar — Mô hình AI tạo sinh Video và Âm thanh]]
- [[Radar — Mô hình AI tạo sinh & Công nghệ đa phương tiện]]