---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Mất ổn định kết hợp thuộc tính trong Diffusion Transformer — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mất ổn định kết hợp thuộc tính trong Diffusion Transformer]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Mặc dù các mô hình sinh ảnh bằng văn bản đạt độ chân thực cao, chúng vẫn thường xuyên thất bại trong việc gán đúng thuộc tính cho từng đối tượng tương ứng (ví dụ: gán sai màu sắc giữa hai vật thể). Nghiên cứu theo dõi hình học của token qua các block và bước thời gian khử nhiễu trong MMDiT, phát hiện ra rằng liên kết đúng bị phá vỡ dần trong quá trình sinh ảnh. Bằng cách sử dụng tín hiệu phản hồi từ sự thay đổi nội tại này để can thiệp trong quá trình suy luận, phương pháp giúp ổn định liên kết và nâng cao độ chính xác tạo ảnh theo prompt phức tạp.

---

## Nguồn (1)
- [[2026-12-23_radar_Tracing_Compositional_Instabil|Tracing Compositional Instability: Temporal Dynamics of Attribute-Object Correspondence in Diffusion Transformers]] · [link](https://arxiv.org/abs/2612.31664) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
