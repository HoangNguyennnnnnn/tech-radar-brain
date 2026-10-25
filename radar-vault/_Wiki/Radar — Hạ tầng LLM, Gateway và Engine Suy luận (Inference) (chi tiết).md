---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-25'
---

# Hạ tầng LLM, Gateway và Engine Suy luận (Inference) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng LLM, Gateway và Engine Suy luận (Inference)]] · 6 nguồn · 🗓 2026-10-24

## Tổng hợp đầy đủ

- **Inference Engines**: `uzu` là engine suy luận hiệu năng cao viết bằng Rust cho phép triển khai LLM trực tiếp trên ứng dụng không độ trễ, tối ưu hóa bộ nhớ hợp nhất (unified memory) trên thiết bị Apple. Microsoft phát hành cập nhật cho `bitnet.cpp` – framework suy luận cho mô hình 1-bit, bổ sung mô hình nhúng BitNet-embedding (0.6B và 270M) và công nghệ VibeASR.cpp giúp nhận dạng giọng nói đa ngôn ngữ thời gian thực trên CPU.
- **LLM Gateways**: [[Radar — Hạ tầng & Gateway cho LLM|Shepherd Model Gateway]] ([[Radar — Hạ tầng LLM, Gateway và Engine Suy luận (Inference)|SMG]]) viết bằng Rust, tương thích hoàn toàn API của OpenAI & Anthropic, hỗ trợ điều hướng thông minh dựa trên trạng thái KV-cache (radix tree) qua vLLM, TRT-LLM, SGLang. Otari (từ Mozilla AI) cung cấp một endpoint duy nhất kết nối hơn 40 nhà cung cấp mô hình, cho phép quản lý khóa ảo, thiết lập ngân sách trước khi chi tiêu và theo dõi mức độ sử dụng.
- **Công cụ điều khiển & Tương thích phần cứng**: OpenClaude cung cấp giao diện CLI thống nhất chạy trên nhiều backend (OpenAI, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Ollama, Codex OAuth). Dự án ZLUDA tiếp tục cung cấp thư viện dịch ngược cho phép ứng dụng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] chạy trực tiếp trên GPU AMD mà không cần sửa mã nguồn.

---

## Nguồn (6)
- [[2026-10-23_radar_trymiraiuzu|trymirai/uzu]] · [link](https://github.com/trymirai/uzu)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-16_radar_vosenZLUDA|vosen/ZLUDA]] · [link](https://github.com/vosen/ZLUDA)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)

## Liên quan
- [[Radar — Hạ Tầng AI Gateway, Tối Ưu Inference & Chạy Mô Hình Cục Bộ]]