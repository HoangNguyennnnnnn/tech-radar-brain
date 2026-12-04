---
aliases:
- SGLang-Omni
- exo
- vLLM
- NeMo AutoModel
- Distributed Training
- Multi-stage Decoding
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-09-12'
---

# Hạ tầng Phục vụ và Huấn luyện Mô hình AI Hiệu năng cao

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-08-16

## Điểm chính

- `vLLM` tiếp tục tối ưu hóa hiệu năng [[LLM Serving|phục vụ LLM]] với các kỹ thuật PagedAttention, continuous batching, và hỗ trợ các định dạng định lượng (FP8, INT4, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]]).
- `SGLang-Omni` là runtime phục vụ đa giai đoạn (multi-stage serving) chuyên biệt cho các mô hình âm thanh, TTS (IndexTTS-2.5, MiniMax Music 3).
- `exo` cho phép kết hợp nhiều thiết bị cá nhân (như Mac Studio) thành một cụm máy tính AI (AI cluster) để chạy các mô hình biên giới (frontier models) cục bộ.
- `NVIDIA NeMo AutoModel` hỗ trợ huấn luyện phân tán (PyTorch Distributed) nguyên bản cho các mô hình cực lớn như Kimi K3 (2.8T [[Radar — Nghiên cứu & Huấn luyện mô hình nền tảng (Foundation Models)|MoE]]) và [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].8 (2.4T).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng Phục vụ và Huấn luyện Mô hình AI Hiệu năng cao (chi tiết)|Hạ tầng Phục vụ và Huấn luyện Mô hình AI Hiệu năng cao — chi tiết]]

## Nguồn (4)
- [[2026-08-16_radar_sgl-projectsglang-omni|sgl-project/sglang-omni]] · [link](https://github.com/sgl-project/sglang-omni)
- [[2026-08-15_radar_exo-exploreexo|exo-explore/exo]] · [link](https://github.com/exo-explore/exo)
- [[2026-08-14_radar_vllm-projectvllm|vllm-project/vllm]] · [link](https://github.com/vllm-project/vllm)
- [[2026-08-14_radar_NVIDIA-NeMoAutomodel|NVIDIA-NeMo/Automodel]] · [link](https://github.com/NVIDIA-NeMo/Automodel)

## Liên quan
- [[Radar — Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng]]
- [[Radar — AI và Tối ưu hóa Mô hình Ngôn ngữ Lớn (LLM)]]
- [[Radar — Nền tảng và Cơ sở hạ tầng cho AI-LLM]]
- [[Radar — Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI]]
- [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)]]
- [[Radar — Mô hình nền tảng và Khung huấn luyện AI]]
- [[Radar — Tối ưu hóa Hiệu năng & Hạ tầng Tính toán LLM]]
- [[Radar — Tối ưu hóa Hiệu năng & Hạ tầng Tính toán LLM (chi tiết)]]
- [[Radar — Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán]]