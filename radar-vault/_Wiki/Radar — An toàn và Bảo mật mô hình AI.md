---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Attention Manipulation
- AI Forgery
- InpaintTrace
updated: '2026-12-26'
status: draft
source_count: 3
---

# An toàn và Bảo mật mô hình AI

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-26

## Vấn đề

- Các mô hình ngôn ngữ mở (open-weight) dễ bị tấn công bằng cách thao túng cơ chế chú ý (attention) tại thời điểm suy luận để vượt qua các rào cản an toàn (refusal). · 🗓 2026-12-26
- Các công cụ tạo ảnh AI hiện nay tạo ra các sản phẩm giả mạo rất khó phát hiện bằng các phương pháp truyền thống dựa trên nhiễu vật lý. · 🗓 2026-12-26
- Thiếu các benchmark chuẩn hóa để kiểm tra khả năng phát hiện các thao tác chỉnh sửa ảnh (inpainting) từ nhiều mô hình khác nhau. · 🗓 2026-12-26

## Điểm chính

- Tấn công thao túng chú ý (Attention Manipulation) cho phép kẻ tấn công vượt qua sự từ chối của mô hình mà không cần thay đổi prompt hay huấn luyện lại.
- Các mô hình AI tạo ảnh tạo ra các "khoảng trống năng lượng" (energy gap) khác biệt với nhiễu tự nhiên, là cơ sở để phát hiện giả mạo.
- InpaintTrace cung cấp bộ dữ liệu 24.000 thao tác chỉnh sửa để đánh giá khả năng định vị giả mạo của các mô hình bảo mật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — An toàn và Bảo mật mô hình AI (chi tiết)|An toàn và Bảo mật mô hình AI — chi tiết]]

## Nguồn (3)
- [[2026-12-26_radar_Inference-Time_Attention_Manip|Inference-Time Attention Manipulation]] · [link](https://arxiv.org/abs/2612.39943) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Order_within_Chaos_Capturing_I|Order within Chaos: Capturing Intrinsic Energy Anomalies for AI-Manipulated Image Forgery Localization]] · [link](https://arxiv.org/abs/2606.02178) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_InpaintTrace_An_Object-Level_B|InpaintTrace: An Object-Level Benchmark for Inpainting Localization Across Time]] · [link](https://arxiv.org/abs/2612.40548) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro và bảo mật trong AI]]
- [[Radar — Kiểm chứng, Bảo mật và Quản trị AI]]
- [[Radar — Bảo mật và An toàn mô hình AI]]