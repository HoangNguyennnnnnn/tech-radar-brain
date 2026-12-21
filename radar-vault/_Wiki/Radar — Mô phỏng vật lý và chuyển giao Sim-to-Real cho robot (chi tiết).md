---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-21'
status: draft
source_count: 3
---

# Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot]] · 3 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Thu hẹp khoảng cách từ mô phỏng sang thực tế (Sim-to-Real) là chìa khóa mở rộng quy mô dữ liệu cho robot:
- SLA-TriMix kết hợp lấy mẫu cân bằng độ phủ cùng ngẫu nhiên hóa miền (domain randomization) trên 565 thao tác robot thực tế để tạo dữ liệu tổng hợp. Lịch trình huấn luyện TriMix gồm: huấn luyện đa tác vụ trên dữ liệu tổng hợp, thích ứng đa tác vụ trên dữ liệu thực và tinh chỉnh tác vụ cụ thể. Mô hình đạt tỷ lệ thành công 53% trên robot hai tay ở môi trường thực tế.
- RobotDLSS giải quyết khoảng cách thị giác Sim-to-Real bằng cách nhận đầu vào là ảnh mô phỏng và vài ảnh tham chiếu thực tế để tổng hợp các khung hình video chân thực, giữ nguyên kết cấu hình học. Dữ liệu từ RobotDLSS cho phép huấn luyện các chính sách như Diffusion Policy, $\pi_{0.5}$ và MolmoBot hoàn toàn trong mô phỏng nhưng hoạt động tốt trên thực tế.
- NablaEngine khắc phục hạn chế tính toán đạo hàm tiếp xúc trong mô phỏng vi phân. Bằng cách kết hợp vi phân ẩn của bài toán giải tiếp xúc và kỹ thuật replay từng bit hình học trên GPU, NablaEngine cung cấp đạo hàm chính xác phục vụ lập kế hoạch qua lực ma sát (đạt 90% thành công trong bài toán di chuyển khối hộp trong 0.6 giây tối ưu).

---

## Nguồn (3)
- [[2026-12-10_radar_SLA-TriMix_A_RoboSynChallenge_|SLA-TriMix: A RoboSynChallenge Technical Report]] · [link](https://arxiv.org/abs/2612.14281) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_RobotDLSS_Sim-to-Real_Renderin|RobotDLSS: Sim-to-Real Rendering from Reference Images]] · [link](https://arxiv.org/abs/2612.14021) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_NablaEngine_Efficient_Differen|NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics]] · [link](https://arxiv.org/abs/2612.14423) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real]]