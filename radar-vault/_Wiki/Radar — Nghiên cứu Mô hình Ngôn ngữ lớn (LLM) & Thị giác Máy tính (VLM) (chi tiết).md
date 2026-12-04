---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-13'
---

# Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM)]] · 8 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

- **[[NVIDIA]] NeMo AutoModel tối ưu hóa MoE**: Thư viện nguồn mở này chạy trên nền HuggingFace Transformers v5, bổ sung các tối ưu hóa như Expert Parallelism và nhân TransformerEngine, giúp giảm 29-32% bộ nhớ GPU khi tinh chỉnh các mô hình MoE mà không cần thay đổi API hiện tại.
- **PointVG-R và suy luận hình học (Bài 44)**: PointVG-R giải quyết điểm yếu của các mô hình trong việc diễn giải các mối quan hệ không gian từ cử chỉ chỉ tay. Nghiên cứu xây dựng tập dữ liệu EgoPoint-CoT cung cấp cả [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] thị giác (visual CoT) kết hợp [[Học tăng cường]] để tối ưu hóa quá trình học.
- **Đánh giá Sparse Autoencoders (Bài 45)**: Khung đánh giá mới sử dụng thuật toán FBMP để ánh xạ các latent của SAE với các khái niệm do con người chú thích, đồng thời đề xuất TAPAScore để kiểm tra xem các khái niệm này có phản hồi chọn lọc khi bị can thiệp thuộc tính hình ảnh hay không.
- **XConv giảm bộ nhớ huấn luyện (Bài 49)**: XConv tận dụng cấu trúc đại số của gradient trọng số tích chập để lưu trữ các hình chiếu nén của kích hoạt thay vì toàn bộ tensor, giúp giải quyết bài toán tiêu tốn bộ nhớ khi huấn luyện mạng CNN quy mô lớn mà không cần thay đổi kiến trúc.
- **Điểm yếu ước tính kích thước vật thể của [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]] (Bài 51)**: Nghiên cứu sử dụng tác vụ ước tính kích thước vật thể đơn mắt (ill-posed task) để kiểm tra cách VLM sử dụng bằng chứng. Kết quả cho thấy ngay cả các mô hình lớn nhất như Qwen3.5-397B vẫn phụ thuộc chủ yếu vào danh mục vật thể thay vì sử dụng hình học không gian của cảnh quay.
- **Tự trị hóa thế giới qua video (Bài 55)**: Bài viết phản biện quan điểm cho rằng chỉ cần mở rộng quy mô dự đoán video là có thể tạo ra các tác nhân vật lý. Nghiên cứu nhấn mạnh tầm quan trọng của "khả năng kiểm soát phản thực tế" (counterfactual controllability) - tức là khả năng tự hỏi điều gì sẽ xảy ra dưới một tác động cụ thể - để xây dựng các mô hình thế giới tự tiến hóa.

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
- [[Radar — Lập trình, Tối ưu hóa và Lưu trữ cho Mô hình Ngôn ngữ lớn]]
- [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ]]
- [[Radar — Tiến bộ trong Mô hình ngôn ngữ lớn (LLM) và AI tạo sinh]]
- [[Radar — Trải nghiệm Người dùng & Dự án Độc đáo]]
- [[Radar — Tối ưu hóa hiệu năng phần cứng và bộ nhớ cho LLM]]
- [[Radar — Nghiên cứu Khoa học máy tính, Tối ưu hóa Thuật toán và Lưu trữ dữ liệu]]
- [[Radar — Nghiên cứu khoa học và giải mã mô hình ngôn ngữ lớn (LLM)]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]
- [[Radar — Nghiên cứu Thị giác máy tính, Xử lý Video & Mô hình Thế giới (Computer Vision, V]]
- [[Radar — Nghiên cứu Tối ưu hóa Kiến trúc Transformer & Học máy (Transformer Optimization]]
- [[Radar — AI vật lý, Robot học và Mô hình Thế giới (World-Action Models)]]
- [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI]]