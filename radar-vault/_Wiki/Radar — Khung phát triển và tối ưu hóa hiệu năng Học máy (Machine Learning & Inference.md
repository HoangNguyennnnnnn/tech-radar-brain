---
aliases:
- JAX
- ONNX Runtime
- FastVideo
- Modular
- Mojo
- nanoGPT
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-11-21'
---

# Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-08-23

## Điểm chính

- Các thư viện và khung phát triển tập trung vào việc tăng tốc độ huấn luyện, suy luận mô hình trên nhiều loại phần cứng (GPU, [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]], Apple Silicon).
- JAX của Google hỗ trợ các phép biến đổi chương trình Python+NumPy, biên dịch JIT qua XLA và tự động tính đạo hàm.
- ONNX Runtime tối ưu hóa suy luận và huấn luyện đa nền tảng cho các mô hình từ [[Radar — Hạ tầng và Công nghệ AI-ML (AI-ML Infrastructure & Core Tech)|PyTorch]], [[Radar — Thư viện lập trình, Trình biên dịch và Cơ sở hạ tầng hiệu năng cao|TensorFlow]] sang các phần cứng khác nhau.
- [[Radar — Công nghệ Tạo Video và Đa phương tiện bằng AI|FastVideo]] cung cấp khung suy luận và hậu huấn luyện ([[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]]) tăng tốc tạo video, hỗ trợ [[Radar — Công nghệ Tạo Video và Đa phương tiện bằng AI|MLX]] trên Apple Silicon.
- [[Radar — Thư viện và Trình tăng tốc Học máy|Modular]] Platform thúc đẩy ngôn ngữ [[Radar — Thư viện và Trình tăng tốc Học máy|Mojo]] và [[Radar — Thư viện và Trình tăng tốc Học máy|MAX Framework]] nhằm tối ưu hóa hiệu năng chạy mô hình AI.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference (chi tiết)|Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference — chi tiết]]

## Nguồn (5)
- [[2026-08-23_radar_karpathynanoGPT|karpathy/nanoGPT]] · [link](https://github.com/karpathy/nanoGPT)
- [[2026-08-22_radar_jax-mljax|jax-ml/jax]] · [link](https://github.com/jax-ml/jax)
- [[2026-08-22_radar_hao-ai-labFastVideo|hao-ai-lab/FastVideo]] · [link](https://github.com/hao-ai-lab/FastVideo)
- [[2026-08-22_radar_microsoftonnxruntime|microsoft/onnxruntime]] · [link](https://github.com/microsoft/onnxruntime)
- [[2026-08-21_radar_modularmodular|modular/modular]] · [link](https://github.com/modular/modular)

## Liên quan
- [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]]
- [[Radar — Tối ưu hóa hiệu năng phần cứng và bộ nhớ cho LLM (chi tiết)]]
- [[Radar — Thư viện và Trình tăng tốc Học máy (chi tiết)]]
- [[Radar — Thư viện và Trình tăng tốc Học máy]]