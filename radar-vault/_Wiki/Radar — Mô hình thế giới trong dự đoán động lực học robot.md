---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- World Models
- RelWorld
- EgoExoWM
- Latent Graph
- Agent-Environment Factorization
updated: '2026-12-27'
status: draft
source_count: 2
---

# Mô hình thế giới trong dự đoán động lực học robot

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- RelWorld là plug-in dạng đồ thị ẩn giúp tinh chỉnh dự đoán trạng thái vật thể trong mô hình thế giới (World Models) mà không cần huấn luyện lại mô hình gốc.
- RelWorld bổ sung định hướng quan hệ giữa các vật thể, giảm dưới 5% thời gian huấn luyện bổ sung nhưng đạt hiệu quả vượt trội trong dự đoán video và lập kế hoạch.
- EgoExoWM phân tách động lực học hệ thống thành mô hình nội tại của robot (Ego - tính toán đại số) và tương tác môi trường (Exo - học máy).
- EgoExoWM giảm khoảng 2/3 số lượng tham số dự đoán nhưng tăng 13 điểm phần trăm hiệu năng trên OGBench so với các baseline.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình thế giới trong dự đoán động lực học robot (chi tiết)|Mô hình thế giới trong dự đoán động lực học robot — chi tiết]]

## Nguồn (2)
- [[2026-12-10_radar_Back_to_Structure_Refining_Obj|Back to Structure: Refining Object State Predictions in World Models with Latent Graph Representations]] · [link](https://arxiv.org/abs/2612.14321) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_EgoExoWM_Agent-Environment_Fac|EgoExoWM: Agent-Environment Factorization for World Models]] · [link](https://arxiv.org/abs/2612.13857) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phát triển và tối ưu hóa World Model cho Robot và Video]]
- [[Radar — Robot Manipulation & World Models]]
- [[Radar — Mô hình thế giới và học chính sách ẩn cho robot]]
- [[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot]]
- [[Radar — Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới]]
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]
- [[Radar — 1. Hệ thống AI cho Robot & Điều khiển thực tế]]
- [[Radar — Khung thế giới và mô hình hành động thế giới trong robot (chi tiết)]]