---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Hạ tầng & Gateway cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng & Gateway cho LLM]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các dự án này giải quyết bài toán [[LLM Serving|triển khai LLM]] ở quy mô lớn hoặc cục bộ. Shepherd Model Gateway (SMG) và Otari cung cấp khả năng định tuyến thông minh giữa các nhà cung cấp (OpenAI, Anthropic, Gemini, vLLM), giúp doanh nghiệp kiểm soát chi phí và bảo mật. Ở cấp độ phần cứng, Uzu tận dụng bộ nhớ thống nhất trên thiết bị Apple, trong khi BitNet tiếp tục đẩy mạnh công nghệ 1-bit LLM để tăng tốc độ suy luận trên CPU, giúp việc chạy các mô hình lớn trở nên khả thi hơn trên các thiết bị phổ thông.
- **Inference Engines**: `uzu` là engine suy luận hiệu năng cao viết bằng Rust cho phép [[LLM Serving|triển khai LLM]] trực tiếp trên ứng dụng không độ trễ, tối ưu hóa bộ nhớ hợp nhất (unified memory) trên thiết bị Apple. Microsoft phát hành cập nhật cho `bitnet.cpp` – framework suy luận cho mô hình 1-bit, bổ sung mô hình nhúng BitNet-embedding (0.6B và 270M) và công nghệ VibeASR.cpp giúp nhận dạng giọng nói [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] thời gian thực trên CPU.
- **LLM Gateways**: [[Radar — Hạ tầng & Gateway cho LLM|Shepherd Model Gateway]] ([[Radar — Hạ tầng & Gateway cho LLM|SMG]]) viết bằng Rust, tương thích hoàn toàn API của OpenAI & Anthropic, hỗ trợ điều hướng thông minh dựa trên trạng thái KV-cache (radix tree) qua vLLM, TRT-LLM, SGLang. Otari (từ Mozilla AI) cung cấp một endpoint duy nhất kết nối hơn 40 nhà cung cấp mô hình, cho phép quản lý khóa ảo, thiết lập ngân sách trước khi chi tiêu và theo dõi mức độ sử dụng.
- **Công cụ điều khiển & Tương thích phần cứng**: OpenClaude cung cấp giao diện CLI thống nhất chạy trên nhiều backend (OpenAI, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Ollama, Codex OAuth). Dự án ZLUDA tiếp tục cung cấp thư viện dịch ngược cho phép ứng dụng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] chạy trực tiếp trên GPU [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AMD]] mà không cần sửa mã nguồn.
---
Hạ tầng AI tập trung vào việc giảm độ trễ, tối ưu chi phí và quản lý đa nhà cung cấp:
- **Shepherd Model Gateway (SMG) (Bài 20) & Otari (Bài 23):** SMG là cổng định tuyến mô hình bằng Rust, sử dụng gRPC pipeline và KV cache-aware routing giúp tối đa hóa hiệu suất GPU trên vLLM, SGLang, TRT-LLM. Otari giúp doanh nghiệp quản lý hơn 40 nhà cung cấp AI qua 1 endpoint duy nhất, cho phép cấp key ảo, giới hạn ngân sách và theo dõi lưu lượng.
- **Uzu (Bài 13):** Engine suy luận hiệu năng cao viết bằng Rust cho ứng dụng cục bộ, tận dụng bộ nhớ hợp nhất (unified memory) trên thiết bị Apple để đạt độ trễ bằng 0.
- **BitNet (bitnet.cpp) từ Microsoft (Bài 55):** Phát hành VibeASR.cpp (nhận dạng giọng nói đa ngôn ngữ thời gian thực trên CPU) và các mô hình BitNet-embedding (0.6B và 270M) định dạng lượng hóa I2_S 1-bit, tăng tốc suy luận từ 1.32x đến 2.28x so với F16 trên CPU x86 và ARM.

## Nguồn (8)
- [[2026-10-23_radar_trymiraiuzu|trymirai/uzu]] · [link](https://github.com/trymirai/uzu)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-16_radar_vosenZLUDA|vosen/ZLUDA]] · [link](https://github.com/vosen/ZLUDA)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)