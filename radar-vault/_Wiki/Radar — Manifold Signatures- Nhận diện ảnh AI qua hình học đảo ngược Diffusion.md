---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Manifold Signatures
- AI Detection
- Diffusion Inversion
- DDIM
- Image Forensics
updated: '2026-12-27'
status: draft
source_count: 1
---

# Manifold Signatures: Nhận diện ảnh AI qua hình học đảo ngược Diffusion

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất Manifold Signatures giúp phát hiện ảnh do AI tạo ra bằng cách đóng vai trò như một bộ thăm dò (probe) trên mô hình Diffusion đóng đông.
- Giữ lại toàn bộ đường dẫn đảo ngược DDIM để trích xuất hai đặc trưng: Trajectory posture và Spatial drift.
- Trajectory posture phân tích hướng dịch chuyển ẩn qua các bước khử nhiễu; Spatial drift ghi nhận các bất ổn định cục bộ trên lưới không gian.
- Kết hợp hai luồng tín hiệu bằng tổng log-odds mà không cần huấn luyện lại bộ trọng số hoặc tinh chỉnh theo nguồn ảnh.
- Đạt chỉ số AUC trung bình 92.0% và TPR 58.3% ở mức 1% FPR trên 8 mô hình sinh ảnh thương mại và mở (như SD 3.5, Flux.1).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Manifold Signatures- Nhận diện ảnh AI qua hình học đảo ngược Diffusion (chi tiết)|Manifold Signatures: Nhận diện ảnh AI qua hình học đảo ngược Diffusion — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Manifold_Signatures_Detecting_|Manifold Signatures: Detecting AI-Generated Images from Diffusion Inversion Geometry]] · [link](https://arxiv.org/abs/2612.32017) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ xử lý đa phương thức, Diffusion và nhận diện hình ảnh]]