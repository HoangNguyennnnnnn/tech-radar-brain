---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Khoảng cách giữa mô phỏng và thực tế (sim-to-real gap) là rào cản lớn khi triển khai điều khiển robot người ([[Radar — Robot hình người (Humanoid) và Loco-manipulation|humanoid]]) và robot đa chân. **[[Radar — Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới|WMsysID]]** giải quyết vấn đề này bằng cách xây dựng một mô hình thế giới khả vi giúp suy luận lại các tham số vật lý của robot từ dữ liệu di chuyển thực tế. 
Bằng cách phân tích độ cong của hàm mất mát (loss curvature), WMsysID không chỉ ước tính các tham số như khối lượng, ma sát, độ cứng khớp mà còn đo lường được độ vô định của chính các ước tính đó. Khi áp dụng lên phần cứng robot người thực tế, việc cập nhật các tham số động lực học này vào chính sách điều khiển giúp robot tự thích ứng với việc thay đổi tải trọng tức thì và giảm thiểu tối đa các bước trượt ngã nguy hiểm.

---

## Nguồn (1)
- [[2026-12-18_radar_World-Model-Based_System_Ident|World-Model-Based System Identification and Adaptive Humanoid Control]] · [link](https://arxiv.org/abs/2612.25700) · 📅 Thu, 17 Dec 2026 00:00:00 -0500