---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS)]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

- **[[Radar — Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS)|C-PHAST]] (Bài 1):** Tách biệt [[Radar — Hạ tầng, Phần cứng và Năng lượng|năng lượng]] lưu trữ/tiêu hao của linh kiện với cách chúng liên kết với nhau. Đối với các cấu hình mới (như đấu nối máy phát điện mới hoặc gắn chân robot sang thân khác), [[Radar — Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS)|C-PHAST]] bảo toàn quy luật vật lý cục bộ và suy luận trạng thái ẩn, vượt trội hơn các mô hình hộp đen vốn bị phá vỡ khi thay đổi tải trọng hay mô-men xoắn.
- **ARISE-GS (Bài 14):** Giải quyết hạn chế của mô hình 3DGS tĩnh trong tương tác thực tế ảo. Hệ thống kết hợp bộ đánh giá cấu trúc 3D với Agent phát triển kỹ năng dựa trên trải nghiệm sửa chữa (replay-validated skill evolution), giúp tích lũy và tái sử dụng quy trình điều khiển khớp động của vật thể 3D.

---

## Nguồn (2)
- [[2026-12-04_radar_C-PHAST_Compositional_Port-Ham|C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer]] · [link](https://arxiv.org/abs/2612.03677) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Articulating_Static_Splats_Ski|Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement]] · [link](https://arxiv.org/abs/2612.03233) · 📅 Thu, 03 Dec 2026 00:00:00 -0500