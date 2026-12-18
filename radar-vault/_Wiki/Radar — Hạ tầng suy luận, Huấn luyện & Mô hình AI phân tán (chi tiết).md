---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-15
---

# Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán]] · 6 nguồn · 🗓 2026-08-15

## Tổng hợp đầy đủ

- **[[Radar — Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán|exo]]-explore/exo**: Phần mềm kết nối các thiết bị cá nhân (như Mac Studio, PC) thành một cụm tính toán AI để chạy các mô hình lớn cục bộ. Hỗ trợ phát hiện thiết bị tự động, RDMA qua Thunderbolt 5 giúp giảm 99% độ trễ, tự động phân chia mô hình dựa trên cấu trúc liên kết mạng (topology-aware) và sử dụng MLX làm backend suy luận.
- **vllm-project/vllm**: Thư viện phục vụ và [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] hiệu năng cao. Tối ưu hóa bộ nhớ attention bằng PagedAttention, hỗ trợ continuous batching, [[Radar — Tối ưu hóa chi phí và hiệu năng LLM|speculative decoding]], tự động tạo kernel qua `torch.compile`, và hỗ trợ hàng loạt định dạng lượng hóa ([[Radar — Tối ưu hóa suy luận mô hình Diffusion trên GPU RTX|FP8]], MXFP8/MXFP4, NVFP4, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]], v.v.).
- **[[NVIDIA]]-NeMo/Automodel**: Thư viện huấn luyện phân tán gốc [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)|PyTorch]] dành cho LLM/VLM với sự hỗ trợ của [[Hugging Face]]. Hỗ trợ tinh chỉnh toàn phần (full-parameter) hoặc [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|LoRA]] cho các mô hình cực lớn như [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].8-2.4T-A95B, MuseGlimmer (30B), Nemotron 3.5 Lightning (30B-A3B), Inkling-Small (276B), Kimi K3 (2.8T MoE) và Laguna S 2.1 (118B-A8B).
- **Lightricks/LTX-2**: Mô hình nền tảng tạo âm thanh-video dựa trên kiến trúc DiT (Diffusion Transformer). Cung cấp gói suy luận Python và trình huấn luyện [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|LoRA]], hỗ trợ tạo video và âm thanh đồng bộ, độ trung thực cao.
- **index-[[Radar — Công nghệ Âm thanh & Video AI|tts]]/index-[[Radar — Công nghệ Âm thanh & Video AI|tts]]**: Hệ thống chuyển đổi văn bản thành giọng nói ([[Radar — Công nghệ Âm thanh & Video AI|TTS]]) zero-shot giúp sao chép giọng nói từ một đoạn âm thanh tham chiếu duy nhất. Phiên bản IndexTTS-2.5 hỗ trợ tiếng Trung, Anh, Nhật, Tây Ban Nha, Ả Rập, kiểm soát cảm xúc, tốc độ nói và hỗ trợ triển khai sản xuất qua vLLM.
- **hugohe3/ppt-master**: Công cụ AI chuyển đổi tài liệu hoặc chủ đề thành slide PowerPoint gốc (định dạng `.pptx` có thể chỉnh sửa). Được tài trợ bởi Kimi, sử dụng mô hình Kimi K3 (cửa sổ ngữ cảnh 1 triệu token) để phân tích tài liệu nguồn ([[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], DOCX, web) và cấu trúc nội dung slide.

---

## Nguồn (6)
- [[2026-08-15_radar_exo-exploreexo|exo-explore/exo]] · [link](https://github.com/exo-explore/exo)
- [[2026-08-14_radar_vllm-projectvllm|vllm-project/vllm]] · [link](https://github.com/vllm-project/vllm)
- [[2026-08-14_radar_NVIDIA-NeMoAutomodel|NVIDIA-NeMo/Automodel]] · [link](https://github.com/NVIDIA-NeMo/Automodel)
- [[2026-08-13_radar_index-ttsindex-tts|index-tts/index-tts]] · [link](https://github.com/index-tts/index-tts)
- [[2026-08-13_radar_hugohe3ppt-master|hugohe3/ppt-master]] · [link](https://github.com/hugohe3/ppt-master)
- [[2026-08-13_radar_LightricksLTX-2|Lightricks/LTX-2]] · [link](https://github.com/Lightricks/LTX-2)