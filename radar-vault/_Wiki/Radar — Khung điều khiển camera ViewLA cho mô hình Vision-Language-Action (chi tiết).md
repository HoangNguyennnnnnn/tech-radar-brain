---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-12'
---

# Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các mô hình VLA (Vision-Language-Action) trong robot học thường thất bại khi camera bị xê dịch góc quay hoặc tiêu cự so với dữ liệu huấn luyện ban đầu. Thay vì phải huấn luyện lại VLA, khung [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action|ViewLA]] chủ động điều khiển phần cứng camera (xoay, thu phóng) để tái tạo lại đúng hình học quan sát ban đầu. Sử dụng một bộ dự đoán nhẹ khai thác chính đặc trưng của VLA frozen, ViewLA căn chỉnh lại khung hình trước và trong khi robot gắp vật, giúp robot duy trì tỷ lệ thành công trên 92% ngay cả khi camera bị lệch nghiêm trọng hoặc mục tiêu bị văng khỏi góc nhìn ban đầu.

---

## Nguồn (1)
- [[2026-12-10_radar_ViewLA_Recovering_Frozen_VLA_P|ViewLA: Recovering Frozen VLA Performance through Active Camera Control]] · [link](https://arxiv.org/abs/2612.14488) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ]]
- [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA]]