---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-28
---

# Hạ tầng và Công nghệ AI/ML (AI/ML Infrastructure & Core Tech) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)]] · 5 nguồn · 🗓 2026-08-28

## Tổng hợp đầy đủ

- **Hạ tầng tính toán và Huấn luyện**:
  - `pytorch`: Thư viện tính toán tensor và mạng thần kinh động hàng đầu của Python với khả năng tăng tốc GPU mạnh mẽ, hỗ trợ tính toán tự động đạo hàm (autograd) dựa trên băng ghi.
  - `ai-dynamo/dynamo`: Khung phục vụ suy luận phân tán quy mô lớn, hoạt động như một lớp điều phối phía trên các engine như SGLang, TensorRT-LLM hoặc vLLM để tối đa hóa băng thông và giảm độ trễ thông qua định tuyến nhận biết KV-cache, phân tách tác vụ prefill/decode và tự động mở rộng quy mô.
  - `NVIDIA/Megatron-LM`: Thư viện tối ưu hóa GPU để huấn luyện các mô hình Transformer quy mô lớn, cung cấp các khối xây dựng và chiến lược song song hóa tiên tiến (TP, PP, DP, EP, CP) cùng khả năng chuyển đổi checkpoint hai chiều với [[Hugging Face]].
- **Tái tạo 3D và Giọng nói**:
  - `ArthurBrussee/brush`: Công cụ tái tạo 3D sử dụng kỹ thuật [[Gaussian Splatting]], hoạt động trên nhiều hệ điều hành và trình duyệt nhờ công nghệ WebGPU và framework học máy Burn, tạo ra các tệp thực thi độc lập không phụ thuộc vào thư viện CUDA cồng kềnh.
  - `RVC-Boss/GPT-SoVITS`: Giao diện WebUI hỗ trợ chuyển đổi văn bản thành giọng nói (TTS) và nhân bản giọng nói chỉ với 5 giây mẫu thử (zero-shot) hoặc 1 phút dữ liệu huấn luyện (few-shot), hỗ trợ [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] và tích hợp sẵn các công cụ tách nhạc nền, phân đoạn dữ liệu tự động.

---

## Nguồn (5)
- [[2026-08-28_radar_ArthurBrusseebrush|ArthurBrussee/brush]] · [link](https://github.com/ArthurBrussee/brush)
- [[2026-08-28_radar_ai-dynamodynamo|ai-dynamo/dynamo]] · [link](https://github.com/ai-dynamo/dynamo)
- [[2026-08-28_radar_pytorchpytorch|pytorch/pytorch]] · [link](https://github.com/pytorch/pytorch)
- [[2026-08-28_radar_RVC-BossGPT-SoVITS|RVC-Boss/GPT-SoVITS]] · [link](https://github.com/RVC-Boss/GPT-SoVITS)
- [[2026-08-27_radar_NVIDIAMegatron-LM|NVIDIA/Megatron-LM]] · [link](https://github.com/NVIDIA/Megatron-LM)