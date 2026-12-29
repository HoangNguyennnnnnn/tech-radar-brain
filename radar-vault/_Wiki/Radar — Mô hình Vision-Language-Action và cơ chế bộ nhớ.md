---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- VLA Model
- Gaia-VLA
- GPS-VLA
- BRIDGE
- RoboMemo
- Physical-Action Distillation
updated: '2026-12-29'
status: draft
source_count: 5
---

# Mô hình Vision-Language-Action và cơ chế bộ nhớ

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Gaia-VLA tích hợp nhúng hình học không gian vào hệ tọa độ đầu gắp (end-effector) giúp nâng cao khả năng thao tác khi góc quay camera và tư thế vật thể thay đổi.
- GPS-VLA đề xuất cơ chế bộ nhớ kép (kết hợp bộ nhớ thị giác nén và bộ nhớ ký hiệu cấu trúc) giải quyết các tác vụ dài hạn không mang tính Markov.
- Quy trình BRIDGE tăng cường khả năng học trong ngữ cảnh (In-Context Learning) cho mô hình VLA thông qua ràng buộc token hành động với quan sát và tái thiết lập hành động minh họa.
- Phương pháp Physical-Action Distillation (PAD) cho phép chắt lọc tri thức từ các mô hình giáo viên hộp đen (black-box) khác nhau vào mô hình VLA tổng quát mà không phụ thuộc vào chuẩn hóa hành động.
- Framework RoboMemo sử dụng Status Head nhẹ để duy trì và truy xuất bộ nhớ ngữ nghĩa trực tuyến, nâng cao tỷ lệ thành công khi thao tác chuỗi hành động dài.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ (chi tiết)|Mô hình Vision-Language-Action và cơ chế bộ nhớ — chi tiết]]

## Nguồn (5)
- [[2026-12-10_radar_Gaia-VLA_A_Geometric_Spatial-A|Gaia-VLA: A Geometric Spatial-Adaptive Vision-Language-Action Model]] · [link](https://arxiv.org/abs/2612.14139) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_GPS-VLA_Grounded_Perceptual_an|GPS-VLA: Grounded Perceptual and Symbolic Memory for Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.14078) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Bind-and-Reconstruct_Post-Trai|Bind-and-Reconstruct Post-Training for VLA In-Context Learning]] · [link](https://arxiv.org/abs/2612.14355) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Physical-Action_Distillation_L|Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers]] · [link](https://arxiv.org/abs/2612.14407) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_RoboMemo_Semantic-Guided_Onlin|RoboMemo: Semantic-Guided Online Memory for Long-Horizon Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.14388) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung bộ nhớ CrossMemVLA hỗ trợ mô hình Vision-Language-Action trong thao tác]]
- [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA]]
- [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA (chi tiết)]]
- [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action (chi tiết)]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA (chi tiết)]]
- [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA]]
- [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action]]