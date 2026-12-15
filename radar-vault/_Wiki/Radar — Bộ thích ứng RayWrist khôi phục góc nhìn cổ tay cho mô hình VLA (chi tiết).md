---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các mô hình robot VLA tiền huấn luyện phụ thuộc lớn vào hình ảnh từ camera gắn ở cổ tay robot, nhưng thiết bị này thường bị hỏng hoặc thiếu khi lắp đặt thực địa. Adapter [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA|RayWrist]] giải quyết vấn đề bằng cách dùng dữ liệu hình học robot và camera toàn cảnh còn lại để dựng lại các token đặc trưng của góc nhìn cổ tay bị mất. Vì không can thiệp vào trọng số mô hình gốc, [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA|RayWrist]] giúp robot linh hoạt bật/tắt bộ thích ứng tùy theo trạng thái phần cứng thực tế mà vẫn giữ được độ chính xác thao tác cao trên các bộ thử nghiệm [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA|LIBERO]] và [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA|RoboTwin]].

---

## Nguồn (1)
- [[2026-12-10_radar_RayWrist_Geometry-Guided_Wrist|RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.14342) · 📅 Thu, 10 Dec 2026 00:00:00 -0500