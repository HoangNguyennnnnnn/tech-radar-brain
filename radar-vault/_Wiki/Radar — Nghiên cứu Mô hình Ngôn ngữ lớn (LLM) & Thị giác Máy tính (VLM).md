---
aliases:
- Nghiên cứu Mô hình Ngôn ngữ lớn (LLM)
- Thị giác Máy tính (VLM)
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-19'
---

# Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM)

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-06-25

## Điểm chính

- [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] giới thiệu thư viện NeMo AutoModel giúp tăng tốc độ tinh chỉnh (fine-tuning) các mô hình Mixture-of-Experts (MoE) lên 3,4 - 3,7 lần.
- Đề xuất PointVG-R, mô hình ngôn ngữ lớn đa phương thức ([[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|MLLM]]) tích hợp suy luận hình học cho tác vụ định vị điểm chỉ tay.
- Xây dựng khung đánh giá độ diễn giải của Sparse Autoencoders (SAEs) thông qua các tập dữ liệu tổng hợp synCUB và synCOCO.
- Đề xuất XConv, giải pháp thay thế cho các lớp tích chập 2D/3D giúp giảm bộ nhớ kích hoạt (activation memory) từ 2 lần trở lên khi huấn luyện CNN.
- Đánh giá 12 mô hình VLM nguồn mở trên bộ dữ liệu Metric VQA, phát hiện các mô hình lớn vẫn chưa biết cách tận dụng hình học không gian toàn cục.
- Đề xuất mô hình dự đoán Koopman kết hợp khối bộ nhớ không chú ý (AFT) giúp giảm tích tụ sai số trong các dự báo dài hạn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM) (chi tiết)|Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM) — chi tiết]]

## Nguồn (8)
- [[2026-06-25_radar_Accelerating_Transformers_Fine|Accelerating Transformers Fine-Tuning with NVIDIA NeMo AutoModel]] · [link](https://huggingface.co/blog/nvidia/accelerating-fine-tuning-nvidia-nemo-automodel) · 📅 Wed, 24 Jun 2026 16:00:13 GMT
- [[2026-06-25_radar_PointVG-R_Internalizing_Geomet|PointVG-R: Internalizing Geometric Reasoning in MLLMs for Precise Pointing Localization via Visual Chain of Thought]] · [link](https://arxiv.org/abs/2606.24539) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_Evaluating_the_Interpretabilit|Evaluating the Interpretability of Sparse Autoencoders with Concept Annotations]] · [link](https://arxiv.org/abs/2606.24716) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_XConv_Low-memory_stochastic_ba|XConv: Low-memory stochastic backpropagation for convolutional layers]] · [link](https://arxiv.org/abs/2106.06998) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_Ill-Posed_by_Design_Probing_Ev|Ill-Posed by Design: Probing Evidence Use in VLMs]] · [link](https://arxiv.org/abs/2606.24335) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Learning_the_Koopman_Operator_|Learning the Koopman Operator using Attention Free Transformers]] · [link](https://arxiv.org/abs/2606.23957) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Autonomous_Video_Generation_wi|Autonomous Video Generation with Counterfactual Controllability for Self-Evolving World Models]] · [link](https://arxiv.org/abs/2606.24152) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_Understanding_Deep_Representat|Understanding Deep Representation Learning via Layerwise Feature Compression and Discrimination]] · [link](https://arxiv.org/abs/2311.02960) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM]]
- [[Radar — Tiến bộ trong Mô hình ngôn ngữ lớn (LLM) và AI tạo sinh]]
- [[Radar — Nghiên cứu Khoa học máy tính, Tối ưu hóa Thuật toán và Lưu trữ dữ liệu]]
- [[Radar — Các nghiên cứu tối ưu hóa, nén và kiến trúc kỹ thuật của mô hình ngôn ngữ lớn (L]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]
- [[Radar — Xử lý Ngôn ngữ Tự nhiên và Biểu diễn Tri thức]]
- [[Radar — Nghiên cứu Thị giác máy tính, Xử lý Video & Mô hình Thế giới (Computer Vision, V]]
- [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính]]
- [[Radar — Đánh giá, Thử nghiệm Đỏ và Tính An toàn của Mô hình Lớn]]
- [[Radar — Đánh giá, Thử nghiệm Đỏ và Tính An toàn của Mô hình Lớn (chi tiết)]]
- [[Radar — Công cụ Lập trình & Hệ sinh thái Phát triển Phần mềm]]