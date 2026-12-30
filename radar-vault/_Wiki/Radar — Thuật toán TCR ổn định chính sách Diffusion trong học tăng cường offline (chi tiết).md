---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Thuật toán TCR ổn định chính sách Diffusion trong học tăng cường offline — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán TCR ổn định chính sách Diffusion trong học tăng cường offline]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Trong Học tăng cường offline (Offline RL), các chính sách dựa trên mô hình khuếch tán (Diffusion Policies) rất mạnh mẽ nhờ khả năng biểu diễn các phân phối hành động đa mốt phức tạp. Tuy nhiên, nhóm nghiên cứu chỉ ra hạn chế: các chính sách này thường tạo ra quỹ đạo khử nhiễu (denoising trajectories) không ổn định. Điều này khiến các ứng viên hành động trôi về các vùng không đáng tin cậy của không gian hành động, làm giảm chất lượng đánh giá critic và ảnh hưởng xấu đến quy trình cất nén một bước (one-step distillation).

Để khắc phục, nghiên cứu đề xuất khung giải pháp Trajectory Consistency Rectification (TCR). Trong quá trình suy luận, TCR thực hiện gộp các ứng viên hành động có giá trị cao và nhất quán cục bộ qua các bước khử nhiễu để loại bỏ ngoại lệ. Trong quá trình huấn luyện, TCR tự động điều chỉnh trọng số các bước khử nhiễu nhằm nâng cao tính đồng nhất của quỹ đạo. Kết quả thực nghiệm trên D4RL và OGBench khẳng định TCR nâng cao độ ổn định và cải thiện hiệu năng vượt trội so với các mô hình baseline.

---

## Nguồn (1)
- [[2026-12-30_radar_Trajectory-Consistent_Diffusio|Trajectory-Consistent Diffusion Policies for Offline Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.44457) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
