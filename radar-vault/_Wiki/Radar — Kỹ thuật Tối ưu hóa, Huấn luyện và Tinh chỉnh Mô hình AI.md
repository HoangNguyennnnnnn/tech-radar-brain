---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-02'
---

# Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-07-02

## Điểm chính

- Kỹ thuật HGA (Hierarchical Global Attention) cho phép chạy mô hình Qwen3-30B với ngữ cảnh 64K token trên một GPU RTX 5090 (32GB) duy nhất mà không cần huấn luyện lại.
- FORA bảo vệ các năng lực sẵn có của LLM trong quá trình tinh chỉnh (fine-tuning) bằng cách chiếu các bản cập nhật ra ngoài không gian kích hoạt của năng lực đó.
- Phương pháp Gradient Smoothing (Làm mịn Gradient) cải thiện hiệu quả tối ưu hóa và khả năng tổng quát hóa trên nhiều kiến trúc (Transformers, ViT, Diffusion).
- Nghiên cứu chưng cất tri thức (knowledge distillation) từ DeepSeek-R1 sang Qwen2.5-7B giúp tăng độ chính xác giải toán thi học sinh giỏi lên trung bình 69,43%.
- Mixture-of-Control (MoC) đề xuất khung tinh chỉnh dựa trên trạng thái (state-based) giúp tiết kiệm bộ nhớ bằng cách tích hợp tín hiệu điều khiển cục bộ và toàn cục.
- Hệ thống ISM (Intelligent Schema Memory) giúp LLM bị đóng băng tự tiến hóa bộ nhớ chiến thuật để giải toán nâng cao dưới các thiết lập reset nghiêm ngặt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI (chi tiết)|Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI — chi tiết]]

## Nguồn (8)
- [[2026-07-02_radar_Revocable_Learned_State_via_Pr|Revocable Learned State via Process Sidecars]] · [link](https://arxiv.org/abs/2606.30788) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Hierarchical_Global_Attention_|Hierarchical Global Attention (HGA)]] · [link](https://arxiv.org/abs/2606.30709) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Fora_From_Weight-Space_to_Func|Fora: From Weight-Space to Function-Space Protection in Capability-Preserving Fine-Tuning]] · [link](https://arxiv.org/abs/2606.31092) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Gradient_Smoothing_Coupling_La|Gradient Smoothing: Coupling Layer-wise Updates for Improved Optimization]] · [link](https://arxiv.org/abs/2606.30813) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Zero-Shot_Quantization_for_Obj|Zero-Shot Quantization for Object Detectors using Off-the-Shelf Generative Models]] · [link](https://arxiv.org/abs/2606.31456) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Knowledge_Distillation_from_La|Knowledge Distillation from Large Reasoning Models to Compact Student Models: A Case Study on the John O Bryan Mathematics Competition]] · [link](https://arxiv.org/abs/2606.31048) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Mixture-of-Control_State-Aware|Mixture-of-Control: State-Aware Fine-Tuning for Transformer-based Models]] · [link](https://arxiv.org/abs/2606.31397) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ISMSelf-Improving_Strategy_Mem|ISM:Self-Improving Strategy Memory for Continual Mathematical Reasoning]] · [link](https://arxiv.org/abs/2606.31191) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất (chi tiết)]]
- [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính]]
- [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI (chi tiết)]]
- [[Radar — Ứng dụng AI trong Y tế và Chăm sóc Sức khỏe]]