---
aliases:
- Kỹ thuật AI mới
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-24'
---

# Nghiên cứu Khoa học và Kỹ thuật AI mới

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🆕 Mới 2026-07-13

## Điểm chính

- Nghiên cứu chưng cất mô hình dưới 1 tỷ tham số (như Qwen3-0.6B từ DeepSeek-R1 8B) giúp giảm thời gian xử lý văn bản từ 39 giây xuống 0,8 giây mà vẫn giữ được chất lượng tóm tắt.
- Môi trường ảo "MentalHospital" và bộ đánh giá "MentalEval" được phát triển để mô phỏng và chấm điểm các cuộc hội thoại lâm sàng tâm thần của LLM dựa trên 1.193 ca bệnh thực tế.
- Nghiên cứu về mô hình thị giác-ngôn ngữ (VLM) chỉ ra rằng entropy của chuỗi suy nghĩ (thinking chain) là chỉ số dự báo độ tin cậy tốt hơn so với entropy của token câu trả lời cuối cùng.
- Các [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI|kỹ thuật tối ưu hóa]] phần cứng như Host Offloading trong JAX và Kernel Fusion trong [[NVIDIA]] [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] giúp giảm nghẽn băng thông bộ nhớ [[Radar — Hạ tầng dữ liệu và phần cứng AI|HBM]] khi huấn luyện LLM lớn.
- Hệ thống "AutoPersonas" giải quyết lỗi "tự khóa" (self-locking) trong các agent có tính cách dài hạn bằng cách sử dụng vòng lặp đa mốc thời gian để duy trì sự tiến hóa tính cách mở.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu Khoa học và Kỹ thuật AI mới (chi tiết)|Nghiên cứu Khoa học và Kỹ thuật AI mới — chi tiết]]

## Nguồn (15)
- [[2026-07-13_radar_How_to_Evaluate_General-Purpos|How to Evaluate General-Purpose Robot Policies for Real-World Deployment]] · [link](https://developer.nvidia.com/blog/how-to-evaluate-general-purpose-robot-policies-for-real-world-deployment/feed/) · 📅 2026-07-12T01:20:49Z
- [[2026-07-11_radar_Reducing_High-Bandwidth_Memory|Reducing High-Bandwidth Memory Bottlenecks in JAX-Based LLM Training with Host Offloading]] · [link](https://developer.nvidia.com/blog/reducing-high-bandwidth-memory-bottlenecks-in-jax-based-llm-training-with-host-offloading/feed/) · 📅 2026-07-10T18:17:58Z
- [[2026-07-11_radar_Kernel_Fusion_in_NVIDIA_CUDA_O|Kernel Fusion in NVIDIA CUDA: Optimizing Memory Traffic and Launch Overhead]] · [link](https://developer.nvidia.com/blog/kernel-fusion-in-nvidia-cuda-optimizing-memory-traffic-and-launch-overhead/feed/) · 📅 2026-07-10T16:41:17Z
- [[2026-07-11_radar_AI_Model_Co-Design_Hardware-Fr|AI Model Co-Design: Hardware-Friendly LLM Design]] · [link](https://developer.nvidia.com/blog/ai-model-co-design-hardware-friendly-llm-design/feed/) · 📅 2026-07-10T16:36:19Z
- [[2026-07-11_radar_MentalHospital_A_Virtual_Envir|MentalHospital: A Virtual Environment for Evaluating Psychiatric Clinical Encounters]] · [link](https://arxiv.org/abs/2607.08257) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Different_Teachers_Different_C|Different Teachers, Different Capabilities: Sub-1B On-Device Distillation for Structured Text Enrichment]] · [link](https://arxiv.org/abs/2607.08268) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_SHAP-Weighted_Cross-Modal_Expe|SHAP-Weighted Cross-Modal Expert Fusion for Emotion and Sentiment Recognition: Evidence and Limits]] · [link](https://arxiv.org/abs/2607.08573) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Contrastive_Order_Learning_A_G|Contrastive Order Learning: A General Framework for Ordinal Regression]] · [link](https://arxiv.org/abs/2607.08109) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_AutoPersonas_A_Multi-Timescale|AutoPersonas: A Multi-Timescale Loop Engine for Open-Ended Persona Evolution]] · [link](https://arxiv.org/abs/2607.08252) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_When_Thinking_Hurts_Epistemic_|When Thinking Hurts: Epistemic Signals in the Reasoning Chains of Visual Language Models]] · [link](https://arxiv.org/abs/2607.08059) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_TMI_Text-to-Image_Meets_Image-|TMI: Text-to-Image Meets Image-to-Image for Complementary Data Synthesis to Boost Long-Tailed Instance Segmentation]] · [link](https://arxiv.org/abs/2607.08201) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Cognitive-structured_Multimoda|Cognitive-structured Multimodal Agent for Multimodal Understanding, Generation, and Editing]] · [link](https://arxiv.org/abs/2607.08497) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_VectorizationLLM_Smart_Vectori|VectorizationLLM: Smart Vectorization Based AI Assistant]] · [link](https://arxiv.org/abs/2607.07846) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Answer_Set_Programming_Energis|Answer Set Programming Energised! End-to-End Neurosymbolic Reasoning and Learning with ASP and Energy Based Models]] · [link](https://arxiv.org/abs/2607.08136) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_OmniFood-Bench_Evaluating_VLMs|OmniFood-Bench: Evaluating VLMs for Nutrient Reasoning and Personalized Health Advice]] · [link](https://arxiv.org/abs/2607.08423) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Khai thác dữ liệu Web, Tìm kiếm & RAG thế hệ mới]]
- [[Radar — AI trong Tài chính & Nghiên cứu Chuyên sâu]]
- [[Radar — AI Đa phương tiện & Thị giác Máy tính]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]]
- [[Radar — Nghiên cứu AI- Tác nhân Thông minh (Agents) & Đánh giá Đa phương thức (chi tiết)]]
- [[Radar — Nghiên cứu AI- Tác nhân Thông minh (Agents) & Đánh giá Đa phương thức]]