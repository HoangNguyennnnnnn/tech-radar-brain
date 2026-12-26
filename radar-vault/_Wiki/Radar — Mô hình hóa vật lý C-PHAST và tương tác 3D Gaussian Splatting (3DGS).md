---
type: note
aliases:
- C-PHAST
- ARISE-GS
- World Models
- 3DGS
- Boston Dynamics Spot
- Parameterized 3DGS
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-26'
---

# Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS)

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- C-PHAST là mô hình thế giới tuân theo cơ học Port-Hamiltonian, cho phép dự đoán động lực học vật lý khi thay đổi cấu trúc hệ thống mà không cần huấn luyện lại.
- Thử nghiệm trên chó robot Boston Dynamics Spot cho thấy C-PHAST dự đoán chi phí năng lượng pin chính xác tương đương các mô hình hộp đen lớn hơn nhiều lần.
- Khung ARISE-GS biến các vật thể 3DGS tĩnh thành mô hình động có tham số (Part-Joint-Motion) thông qua [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent|LLM Agent]] và học tăng cường replay.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS) (chi tiết)|Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS) — chi tiết]]

## Nguồn (2)
- [[2026-12-04_radar_C-PHAST_Compositional_Port-Ham|C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer]] · [link](https://arxiv.org/abs/2612.03677) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Articulating_Static_Splats_Ski|Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement]] · [link](https://arxiv.org/abs/2612.03233) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot Manipulation & World Models]]