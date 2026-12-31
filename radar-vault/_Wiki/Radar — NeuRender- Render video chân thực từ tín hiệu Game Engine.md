---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- NeuRender
- Generative Rendering
- Game Engine
- G-buffer
- Real-Time Rendering
updated: '2026-12-31'
status: draft
source_count: 1
---

# NeuRender: Render video chân thực từ tín hiệu Game Engine

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Giới thiệu NeuRender, trình render sinh video trực tuyến chuyển đổi tín hiệu từ Game Engine thành video có độ chân thực như đời thực.
- Nhận dữ liệu đầu vào từ G-buffer (bản đồ hình học/vật liệu) hoặc ảnh render thô của đồ họa máy tính.
- Mô hình Diffusion được huấn luyện trên các cặp video thực tế được trích xuất G-buffer và độ bóng ước tính.
- Xử lý nhân quả (causally) trong vài bước suy luận, cân bằng giữa độ chân thực và độ bám sát dữ liệu đầu vào.
- Chấp nhận các dữ liệu G-buffer không hoàn chỉnh và hoạt động tốt trên công cụ Unreal Engine.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — NeuRender- Render video chân thực từ tín hiệu Game Engine (chi tiết)|NeuRender: Render video chân thực từ tín hiệu Game Engine — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_NeuRender_Photorealistic_Gener|NeuRender: Photorealistic Generative Rendering from Engine Signals]] · [link](https://arxiv.org/abs/2612.31579) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình và engine tạo video, đồ họa 3D]]
- [[Radar — RetakeBench- Đánh giá chuyển hướng camera trong video 4D]]
- [[Radar — Sinh video, chuyển động và nội dung 3D]]