---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-23'
---

# Thư viện và Trình tăng tốc Học máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thư viện và Trình tăng tốc Học máy]] · 3 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

- **[[Radar — Thư viện và Trình tăng tốc Học máy|JAX]]**: Thư viện nghiên cứu của Google cho phép tính toán mảng hướng tăng tốc và chuyển đổi chương trình quy mô lớn. JAX hỗ trợ vi phân tự động (backpropagation qua `jax.grad` và forward-mode) xuyên suốt các vòng lặp, nhánh rẽ, đệ quy, đồng thời biên dịch mã nguồn bằng XLA để chạy trên GPU/[[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]].
- **ONNX Runtime**: Trình tăng tốc suy luận và huấn luyện chéo nền tảng của Microsoft. Nó tương thích với nhiều phần cứng, driver và hệ điều hành khác nhau, giúp giảm chi phí và tăng tốc độ trải nghiệm khách hàng cho cả mô hình deep learning lẫn machine learning cổ điển.
- **Modular Platform**: Bao gồm MAX Framework (hỗ trợ phục vụ mô hình qua endpoint tương thích OpenAI) và ngôn ngữ Mojo (compiler KGEN và thư viện chuẩn stdlib). Nền tảng này được thiết kế để hợp nhất việc phát triển và triển khai AI với hiệu năng cực cao.

## Nguồn (3)
- [[2026-08-22_radar_jax-mljax|jax-ml/jax]] · [link](https://github.com/jax-ml/jax)
- [[2026-08-22_radar_microsoftonnxruntime|microsoft/onnxruntime]] · [link](https://github.com/microsoft/onnxruntime)
- [[2026-08-21_radar_modularmodular|modular/modular]] · [link](https://github.com/modular/modular)

## Liên quan
- [[Radar — Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference]]