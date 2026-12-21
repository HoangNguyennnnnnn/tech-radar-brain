---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-24
---

# Tối ưu hóa suy luận và Huấn luyện Mô hình lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa suy luận và Huấn luyện Mô hình lớn]] · 6 nguồn · 🗓 2026-09-24

## Tổng hợp đầy đủ

- **[[NVIDIA]] TensorRT-LLM**: Liên tục cập nhật các [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI|kỹ thuật tối ưu hóa]] hiệu năng cao bao gồm: tối ưu hóa truyền thông MoE ([[Radar — Kiến trúc Transformer và Tối ưu hoá Suy luận LLM|Mixture of Experts]]) qua One-Sided AlltoAll trên [[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|NVLink]], hỗ trợ kiến trúc Blackwell cho [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]], và các giải pháp phục vụ agentic (agentic serving) được đánh giá qua Trace Replay.
- **mistral.rs**: Bộ công cụ [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] nhanh bằng Rust. Phiên bản mới hỗ trợ Muse Glimmer 30B (hỗ trợ gọi công cụ ATEM, kiểm soát suy luận), DiffusionGemma (block-diffusion), và khả năng tải trực tiếp các kỹ năng tương thích OpenAI qua endpoint `/v1/skills`.
- **Higgsfield**: Đóng vai trò là trình quản lý tài nguyên GPU và khung ML hỗ trợ ZeRO-3 Deepspeed và FSDP của PyTorch. Hệ thống giúp tự động hóa việc phân bổ tài nguyên, quản lý hàng đợi thử nghiệm và tích hợp mượt mà với GitHub Actions để huấn luyện các mô hình cực lớn.
- **GLiNER2**: Mô hình trích xuất thực thể (NER), phân loại và trích xuất quan hệ dựa trên schema trong một lượt xử lý duy nhất. GLiNER2 hỗ trợ hai kiến trúc: dạng span (GLiNER2) và dạng boundary (GLiNER2.5), hoạt động hoàn toàn cục bộ và không yêu cầu GPU.
- **[[Hugging Face]] Tokenizers**: Thư viện mã hóa SOTA đang tiến tới phiên bản v1.0.0 với các thay đổi lớn về API (breaking changes) nhằm đồng bộ hóa hoàn toàn API Python với phong cách tương tác của thư viện `transformers`.
- **Train LLM From Scratch**: Hướng dẫn thực hành viết hoàn toàn bằng PyTorch thuần (không dùng thư viện ngoài như `transformers`, `peft`, `trl`). Lộ trình đi từ xử lý văn bản thô, xây dựng Transformer, huấn luyện SFT, xây dựng mô hình phần thưởng (Reward Model) cho đến các thuật toán căn chỉnh nâng cao như PPO, DPO và GRPO.

---

## Nguồn (6)
- [[2026-09-24_radar_huggingfacetokenizers|huggingface/tokenizers]] · [link](https://github.com/huggingface/tokenizers)
- [[2026-09-22_radar_FareedKhan-devtrain-llm-from-s|FareedKhan-dev/train-llm-from-scratch]] · [link](https://github.com/FareedKhan-dev/train-llm-from-scratch)
- [[2026-09-21_radar_higgsfield-aihiggsfield|higgsfield-ai/higgsfield]] · [link](https://github.com/higgsfield-ai/higgsfield)
- [[2026-09-21_radar_NVIDIATensorRT-LLM|NVIDIA/TensorRT-LLM]] · [link](https://github.com/NVIDIA/TensorRT-LLM)
- [[2026-09-21_radar_EricLBuehlermistralrs|EricLBuehler/mistral.rs]] · [link](https://github.com/EricLBuehler/mistral.rs)
- [[2026-09-20_radar_fastino-aiGLiNER2|fastino-ai/GLiNER2]] · [link](https://github.com/fastino-ai/GLiNER2)