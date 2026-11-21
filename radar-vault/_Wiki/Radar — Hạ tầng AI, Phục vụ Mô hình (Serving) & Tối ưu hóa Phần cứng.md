---
type: note
aliases:
- GPUStack
- Colibrì
- Agentic API
- vLLM
- MoE
- Speech-to-Speech
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-11-21'
---

# Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-09-12

## Điểm chính

- `gpustack` hỗ trợ quản lý cụm GPU đa môi trường và tự động cấu hình các engine hiệu năng cao như vLLM, SGLang.
- `colibri` cho phép chạy các mô hình MoE khổng lồ (từ 744B đến 2.8T tham số) trên phần cứng phổ thông bằng cách stream các expert từ ổ đĩa.
- `agentic-api` chuyển dịch logic vòng lặp gọi công cụ (tool-call loops) và quản lý trạng thái hội thoại từ phía client lên phía server.
- [[Hugging Face]] phát hành pipeline voice-agent `speech-to-speech` độ trễ thấp, mô-đun hóa hoàn toàn (VAD -> STT -> LLM -> [[Radar — Công nghệ Âm thanh & Video AI|TTS]]).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng (chi tiết)|Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng — chi tiết]]

## Nguồn (4)
- [[2026-09-12_radar_huggingfacespeech-to-speech|huggingface/speech-to-speech]] · [link](https://github.com/huggingface/speech-to-speech)
- [[2026-09-12_radar_gpustackgpustack|gpustack/gpustack]] · [link](https://github.com/gpustack/gpustack)
- [[2026-09-12_radar_JustVuggcolibri|JustVugg/colibri]] · [link](https://github.com/JustVugg/colibri)
- [[2026-09-09_radar_vllm-projectagentic-api|vllm-project/agentic-api]] · [link](https://github.com/vllm-project/agentic-api)

## Liên quan
- [[Radar — Hạ tầng huấn luyện, phục vụ mô hình cục bộ và cổng điều hướng AI API]]
- [[Radar — Hạ tầng AI, Runtime & Công cụ tối ưu hóa]]
- [[Radar — Hạ tầng & Tối ưu hóa Hiệu năng LLM]]
- [[Radar — Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán]]
- [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất (chi tiết)]]
- [[Radar — Hạ tầng Phục vụ và Huấn luyện Mô hình AI Hiệu năng cao]]