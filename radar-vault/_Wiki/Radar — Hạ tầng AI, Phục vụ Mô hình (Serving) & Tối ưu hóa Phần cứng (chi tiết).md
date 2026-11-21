---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-12
---

# Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng]] · 4 nguồn · 🗓 2026-09-12

## Tổng hợp đầy đủ

- **Quản lý cụm GPU**: `gpustack` là trình quản lý cụm GPU mã nguồn mở giúp phân bổ và điều phối các công cụ suy luận (vLLM, SGLang, TensorRT-LLM) trên hạ tầng on-premises, Kubernetes hoặc đám mây, đồng thời hỗ trợ khởi tạo các instance GPU truy cập qua SSH theo yêu cầu.
- **Suy luận mô hình cực lớn trên phần cứng hạn chế**: `colibri` là một công cụ suy luận viết bằng ngôn ngữ C thuần, không phụ thuộc thư viện ngoài. Nó coi VRAM, RAM và ổ cứng lưu trữ là một hệ thống phân cấp bộ nhớ duy nhất (AI memory multitiering) để stream các expert của mô hình MoE (như Kimi K3 2.8T, GLM-5.2/5.3 744B, DeepSeek V4 Flash 284B) trực tiếp từ đĩa cứng, giúp giảm sự phụ thuộc vào phần cứng đắt đỏ.
- **Xử lý trạng thái phía máy chủ**: `agentic-api` là một cổng kết nối (gateway) viết bằng Rust nằm trước vLLM. Nó chuyển các tác vụ phức tạp như duy trì trạng thái hội thoại, vòng lặp gọi công cụ (tool-call loops) và điều phối đa lượt từ phía client lên phía server thông qua Responses API tương thích với OpenAI.
- **Hệ thống tương tác giọng nói**: Dự án `speech-to-speech` của [[Hugging Face]] cung cấp một pipeline voice-agent độ trễ thấp, mô-đun hóa hoàn toàn (VAD -> STT -> LLM -> TTS) qua giao thức WebSocket và WebRTC. Hệ thống này đang chạy trong môi trường sản xuất cho hàng ngàn robot Reachy Mini.

## Nguồn (4)
- [[2026-09-12_radar_huggingfacespeech-to-speech|huggingface/speech-to-speech]] · [link](https://github.com/huggingface/speech-to-speech)
- [[2026-09-12_radar_gpustackgpustack|gpustack/gpustack]] · [link](https://github.com/gpustack/gpustack)
- [[2026-09-12_radar_JustVuggcolibri|JustVugg/colibri]] · [link](https://github.com/JustVugg/colibri)
- [[2026-09-09_radar_vllm-projectagentic-api|vllm-project/agentic-api]] · [link](https://github.com/vllm-project/agentic-api)