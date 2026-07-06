---
source_count: 22
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-06'
---

# Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI

> 🔬 Nghiên cứu · 22 nguồn · 🗓 🔄 Cập nhật 2026-07-04

## Điểm chính

- **Chạy LLM cục bộ**: Hướng dẫn của jamesob cho thấy cấu hình phần cứng từ $2k (chạy Qwen) đến $40k (gần đạt mức Opus) sử dụng GPU RTX PRO 6000 và CPU EPYC cũ để tự vận hành các mô hình SOTA tại nhà.
- **Kiến trúc Wiola**: Mô hình ngôn ngữ nhỏ (SLM) hoàn toàn mới, không kế thừa từ GPT/LLaMA, giới thiệu các cải tiến như SRPE, GCLA, ATM, DSFF và WiolaRMSNorm.
- **DeadPool**: Giải pháp huấn luyện LLM có khả năng phục hồi lỗi phần cứng bằng cơ chế "hot-swapping" (thay nóng node lỗi) và checkpoint trong bộ nhớ không gây hao tổn tài nguyên (zero-overhead).
- **FADE & SDPO**: FADE tự thích ứng trọng số gradient trong RL giúp tăng tốc độ hội tụ của LLM thêm 20k bước ở quy mô 7B; trong khi SDPO (tự chưng cất on-policy) cảnh báo nguy cơ quên kiến thức cũ và sụp đổ mô hình khi hậu huấn luyện liên tục.
- **NightVision & WARP**: NightVision ước tính kích thước ẩn, độ sâu và số lượng tham số của LLM thông qua các API bị hạn chế nghiêm ngặt; WARP khôi phục tỷ lệ dữ liệu huấn luyện trực tiếp từ trọng số của mô hình đã fine-tune.
- **HECATE**: Công cụ đầu tiên đánh giá độ phức tạp của ứng dụng tích hợp LLM ở cả lớp code và lớp prompt (Prompt-as-Specification).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI (chi tiết)|Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI — chi tiết]]

## Nguồn (22)
- [[2026-07-04_radar_Jamesobs_guide_to_running_SOTA|Jamesob's guide to running SOTA LLMs locally]] · [link](https://github.com/jamesob/local-llm) · 📅 Fri, 03 Jul 2026 15:03:43 +0000
- [[2026-07-04_radar_Procedural_Memory_Distillation|Procedural Memory Distillation: Online Reflection for Self-Improving Language Models]] · [link](https://arxiv.org/abs/2607.01480) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_with_Confidence_Calibr|Scaling with Confidence: Calibrating Confidence of LLMs for Adaptive Test Time Scaling]] · [link](https://arxiv.org/abs/2607.01612) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Black-Box_Inference_of_LLM_Arc|Black-Box Inference of LLM Architectural Properties with Restrictive API Access]] · [link](https://arxiv.org/abs/2607.01313) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_WARP_Weight-Space_Analysis_for|WARP: Weight-Space Analysis for Recovering Training Data Portfolios]] · [link](https://arxiv.org/abs/2607.01686) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_DeadPool_Resilient_LLM_Trainin|DeadPool: Resilient LLM Training with Hot-Swapping via Zero-Overhead Checkpoint]] · [link](https://arxiv.org/abs/2607.01646) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_How_to_Allocate_Your_Tokens_Sc|How to Allocate Your Tokens? Scaling Laws with Training Steps and Batch Size]] · [link](https://arxiv.org/abs/2607.01487) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_Trends_for_Lie_Detecto|Scaling Trends for Lie Detector Oversight in Preference Learning]] · [link](https://arxiv.org/abs/2607.01567) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Wiola_Architecture_for_Eff|The Wiola Architecture for Efficient Small Language Models]] · [link](https://arxiv.org/abs/2607.01394) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Epistemic_Goggles_A_Pretrained|Epistemic Goggles: A Pretrained Module that Induces an Epistemic Frame via Gradient Editing]] · [link](https://arxiv.org/abs/2607.01690) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Rethinking_Complexity_Metrics_|Rethinking Complexity Metrics for LLM-Integrated Applications: Beyond Source Code]] · [link](https://arxiv.org/abs/2607.01903) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Revisiting_Chain-of-Thought_Re|Revisiting Chain-of-Thought Reasoning under Limited Supervision: Semi-supervised Chain-of-Thought Learning]] · [link](https://arxiv.org/abs/2607.01511) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Dont_Let_Gains_FADE_Breaking_D|Don't Let Gains FADE: Breaking Down Policy Gradient Weights in RL]] · [link](https://arxiv.org/abs/2607.01490) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Denser_neq_Better_Limits_of_On|Denser $\neq$ Better: Limits of On-Policy Self-Distillation for Continual Post-Training]] · [link](https://arxiv.org/abs/2607.01763) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Revocable_Learned_State_via_Pr|Revocable Learned State via Process Sidecars]] · [link](https://arxiv.org/abs/2606.30788) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Hierarchical_Global_Attention_|Hierarchical Global Attention (HGA)]] · [link](https://arxiv.org/abs/2606.30709) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Fora_From_Weight-Space_to_Func|Fora: From Weight-Space to Function-Space Protection in Capability-Preserving Fine-Tuning]] · [link](https://arxiv.org/abs/2606.31092) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Gradient_Smoothing_Coupling_La|Gradient Smoothing: Coupling Layer-wise Updates for Improved Optimization]] · [link](https://arxiv.org/abs/2606.30813) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Zero-Shot_Quantization_for_Obj|Zero-Shot Quantization for Object Detectors using Off-the-Shelf Generative Models]] · [link](https://arxiv.org/abs/2606.31456) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Knowledge_Distillation_from_La|Knowledge Distillation from Large Reasoning Models to Compact Student Models: A Case Study on the John O Bryan Mathematics Competition]] · [link](https://arxiv.org/abs/2606.31048) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Mixture-of-Control_State-Aware|Mixture-of-Control: State-Aware Fine-Tuning for Transformer-based Models]] · [link](https://arxiv.org/abs/2606.31397) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ISMSelf-Improving_Strategy_Mem|ISM:Self-Improving Strategy Memory for Continual Mathematical Reasoning]] · [link](https://arxiv.org/abs/2606.31191) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Thiết bị Phần cứng AI Thế hệ mới]]
- [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]]
- [[Radar — Chính sách công nghệ, Pháp lý & Dự án hạ tầng]]
- [[Radar — Cạnh tranh thị trường LLM, Tác động lao động và Giám sát từ Chính phủ (chi tiết)]]
- [[Radar — Đánh giá, Thử nghiệm Đỏ và Tính An toàn của Mô hình Lớn (chi tiết)]]
- [[Radar — Thị trường Bán dẫn, Hạ tầng Phần cứng & Tản nhiệt AI]]