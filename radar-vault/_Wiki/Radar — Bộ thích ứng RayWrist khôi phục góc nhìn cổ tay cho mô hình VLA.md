---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- RayWrist
- VLA Models
- Wrist-View Completion
- Robot Geometry
- LIBERO
- RoboTwin
updated: '2026-12-30'
status: draft
source_count: 1
---

# Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Ra mắt RayWrist, bộ thích ứng (adapter) học cách tái tạo góc nhìn camera cổ tay robot bị thiếu khi triển khai thực tế.
- Giữ nguyên toàn bộ encoder thị giác và chính sách (policy) VLA đã huấn luyện tiền kỳ.
- Dùng hình học robot - camera để cắt vùng tương tác cục bộ và tổng hợp thông tin dọc theo các tia camera cổ tay.
- Vượt qua phương pháp fine-tune gốc khi mất camera cổ tay thêm 7.7% (mô hình $\pi_{0.5}$) và 5.15% (mô hình GR00T N1.7).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA (chi tiết)|Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_RayWrist_Geometry-Guided_Wrist|RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.14342) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa suy luận thời gian thực 60 Hz cho mô hình robot pi_0.5]]
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]
- [[Radar — Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot]]
- [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action (chi tiết)]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]
- [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action]]