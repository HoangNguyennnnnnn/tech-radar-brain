---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-30'
status: draft
source_count: 1
---

# Định vị 3D tầm xa trong game bằng bộ nhớ toàn cục AnchorNav — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Định vị 3D tầm xa trong game bằng bộ nhớ toàn cục AnchorNav]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Định vị tự động trong game 3D thế giới mở rất khó do không gian rộng, tầm nhìn dài và thiếu tọa độ GPS tuyệt đối. AnchorNav kết hợp hai cơ chế: (1) Local Visual Anchor chiếu điểm đến tiếp theo thành một 2D waypoint ngay trên giao diện nhìn của agent để phối hợp với bộ điều khiển visuomotor và lệnh ngôn ngữ; (2) Global Anchor dựa vào bộ nhớ địa mạo (topological memory) dùng nhận dạng vị trí thị giác để định kỳ định vị lại các sai số tích tụ của Odometry. Mô hình thể hiện khả năng di chuyển chính xác và ổn định qua các quãng đường dài trong môi trường game phức tạp.

---

## Nguồn (1)
- [[2026-12-19_radar_AnchorNav_Long-Horizon_3D_Game|AnchorNav: Long-Horizon 3D Game Navigation with Persistent Memory and Waypoint-Conditioned Control]] · [link](https://arxiv.org/abs/2612.27251) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán]]