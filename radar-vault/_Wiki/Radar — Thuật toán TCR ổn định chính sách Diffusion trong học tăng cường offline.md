---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Trajectory Consistency Rectification", "TCR", "Offline RL", "Diffusion Policy", "Reinforcement Learning"]
updated: 2026-12-30
status: draft
source_count: 1
---

# Thuật toán TCR ổn định chính sách Diffusion trong học tăng cường offline

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Xác định sự cố quỹ đạo nới nhiễu không ổn định trong các chính sách Diffusion Policy tiêu chuẩn dùng cho Học tăng cường offline (Offline RL).
- Các ứng viên hành động trung gian/cuối cùng dễ bị lệch sang các vùng thiếu dữ liệu hỗ trợ, khiến bộ đánh giá (critic) đưa ra lựa chọn không chính xác.
- Đề xuất giải pháp Trajectory Consistency Rectification (TCR) nhằm ổn định quá trình nới nhiễu trong cả giai đoạn huấn luyện và suy luận.
- Lúc suy luận, TCR tổng hợp các ứng viên hành động có giá trị cao, nhất quán cục bộ để loại bỏ các điểm dị biệt.
- Cải thiện vượt trội hiệu năng trên các bộ dữ liệu benchmark D4RL và OGBench.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thuật toán TCR ổn định chính sách Diffusion trong học tăng cường offline (chi tiết)|Thuật toán TCR ổn định chính sách Diffusion trong học tăng cường offline — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_Trajectory-Consistent_Diffusio|Trajectory-Consistent Diffusion Policies for Offline Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.44457) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
