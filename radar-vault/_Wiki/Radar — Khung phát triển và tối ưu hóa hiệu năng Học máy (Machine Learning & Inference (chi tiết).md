---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-23
---

# Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference]] · 5 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Tối ưu hóa tính toán và biên dịch**:
  - `JAX` (30) là thư viện của Google dành cho tính toán mảng hướng tăng tốc và biến đổi chương trình. JAX cho phép tự động tính đạo hàm (autodiff) qua các vòng lặp, nhánh rẽ, đệ quy và biên dịch các hàm thuần túy sang GPU/TPU bằng XLA thông qua `jax.jit`.
  - `ONNX Runtime` (40) của Microsoft là bộ tăng tốc huấn luyện và suy luận học máy chéo nền tảng. Nó tương thích với nhiều phần cứng, trình điều khiển và hệ điều hành, giúp giảm chi phí và tăng tốc độ trải nghiệm cho các mô hình PyTorch, TensorFlow, scikit-learn, v.v.
  - `Modular Platform` (60) bao gồm MAX Framework và ngôn ngữ lập trình Mojo. Dự án cung cấp trình biên dịch Mojo, thư viện chuẩn Mojo, thư viện tăng tốc MAX kernels và máy chủ suy luận MAX tương thích với API của OpenAI.
- **Tăng tốc tạo video và huấn luyện GPT**:
  - `FastVideo` (35) là khung hậu huấn luyện và suy luận thời gian thực cho các mô hình sinh video dạng DiT (Diffusion Transformers). Khung này hỗ trợ MLX trên Apple Silicon với các mô hình FastMetal-QAD (1.3B, 5B, 14B) tối ưu riêng cho Mac, và kỹ thuật chưng cất thưa (Sparse-Distillation).
  - `nanoGPT` (14) của Andrej Karpathy là kho lưu trữ đơn giản và nhanh nhất để huấn luyện/tinh chỉnh các mô hình GPT kích thước trung bình (tái hiện GPT-2 124M trên OpenWebText). Tác giả lưu ý dự án hiện đã cũ và khuyên dùng phiên bản cải tiến mới là `nanochat`.

## Nguồn (5)
- [[2026-08-23_radar_karpathynanoGPT|karpathy/nanoGPT]] · [link](https://github.com/karpathy/nanoGPT)
- [[2026-08-22_radar_jax-mljax|jax-ml/jax]] · [link](https://github.com/jax-ml/jax)
- [[2026-08-22_radar_hao-ai-labFastVideo|hao-ai-lab/FastVideo]] · [link](https://github.com/hao-ai-lab/FastVideo)
- [[2026-08-22_radar_microsoftonnxruntime|microsoft/onnxruntime]] · [link](https://github.com/microsoft/onnxruntime)
- [[2026-08-21_radar_modularmodular|modular/modular]] · [link](https://github.com/modular/modular)