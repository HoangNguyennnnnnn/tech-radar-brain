---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-28'
---

# Hạ tầng Huấn luyện, Suy luận & Mô hình AI Siêu nhỏ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Huấn luyện, Suy luận & Mô hình AI Siêu nhỏ]] · 6 nguồn · 🗓 2026-08-14

## Tổng hợp đầy đủ

Hạ tầng kỹ thuật cho AI đang được tối ưu hóa ở cả hai cực: siêu lớn (phân tán) và siêu nhỏ (chạy trên thiết bị rìa). Ở quy mô lớn, **[[Hugging Face]] Transformers** (46) duy trì vai trò là khung định nghĩa mô hình chuẩn mực, kết nối giữa các framework huấn luyện và động cơ suy luận. **vLLM** (11) khẳng định vị thế động cơ [[LLM Serving|phục vụ LLM]] hiệu năng cao nhờ công nghệ PagedAttention, batching liên tục và hỗ trợ các định dạng nén sâu ([[Radar — Tối ưu hóa suy luận mô hình Diffusion trên GPU RTX|FP8]], INT4, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]]). [[NVIDIA]] đóng góp **NeMo AutoModel** (12), thư viện huấn luyện phân tán gốc PyTorch hỗ trợ tinh chỉnh (fine-tuning) các mô hình khổng lồ như Qwen3.8-2.4T, Kimi K3 (3T-class MoE) trên kiến trúc phần cứng mới nhất như GB200.

Ở cực đối lập, **Needle 2** (51) của Cactus Compute là mô hình nền tảng chỉ vỏn vẹn 45 triệu tham số (dung lượng file 14MB, chiếm 28MB RAM) nhưng đạt hiệu năng gọi công cụ và trích xuất cấu trúc tương đương các mô hình lớn hơn gấp hàng chục lần, mở ra tương lai AI chạy trên thiết bị đeo và nhà thông minh.

Về mặt đa phương tiện, **LTX-2** (36) từ Lightricks là mô hình nền tảng dựa trên kiến trúc DiT đầu tiên tạo ra video và âm thanh đồng bộ chất lượng cao. Trong khi đó, **IndexTTS-2.5** (24) mang đến hệ thống chuyển đổi văn bản thành giọng nói zero-shot hiệu quả cao, hỗ trợ 5 ngôn ngữ với khả năng kiểm soát cảm xúc và tốc độ nói tinh tế, tương thích tốt với vLLM để triển khai thực tế.

---

## Nguồn (6)
- [[2026-08-14_radar_vllm-projectvllm|vllm-project/vllm]] · [link](https://github.com/vllm-project/vllm)
- [[2026-08-14_radar_NVIDIA-NeMoAutomodel|NVIDIA-NeMo/Automodel]] · [link](https://github.com/NVIDIA-NeMo/Automodel)
- [[2026-08-13_radar_index-ttsindex-tts|index-tts/index-tts]] · [link](https://github.com/index-tts/index-tts)
- [[2026-08-13_radar_LightricksLTX-2|Lightricks/LTX-2]] · [link](https://github.com/Lightricks/LTX-2)
- [[2026-08-11_radar_huggingfacetransformers|huggingface/transformers]] · [link](https://github.com/huggingface/transformers)
- [[2026-08-11_radar_cactus-computeneedle|cactus-compute/needle]] · [link](https://github.com/cactus-compute/needle)

## Liên quan
- [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)]]
- [[Radar — Nghiên cứu & Huấn luyện mô hình nền tảng (Foundation Models)]]
- [[Radar — Mô hình nền tảng và Khung huấn luyện AI]]