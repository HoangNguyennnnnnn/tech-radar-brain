---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- WMsysID
- System Identification
- Differentiable World Models
- Humanoid Control
- Sim-to-Real
- Domain Randomization
updated: '2026-12-18'
status: draft
source_count: 1
---

# Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- WMsysID tận dụng mô hình thế giới khả vi để thực hiện nhận dạng hệ thống (System ID) bằng đạo hàm không cần chạy bộ mô phỏng trực tiếp.
- Tối ưu hóa tham số động lực học bằng cách giảm sai số dự đoán đa bước trên dữ liệu vận hành thực tế chỉ trong vài giây.
- Mở rộng ước tính đồng thời từ 5 đến 94 tham số xáo trộn miền (Domain Randomization), đạt sai số chỉ 0.073 khi ước tính 65 tham số động lực học robot người.
- Giảm tỷ lệ bước hẫng không mong muốn trên phần cứng robot người từ 24.9% xuống 5.9% nhờ tinh chỉnh xáo trộn miền dựa trên độ tin cậy.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới (chi tiết)|Nhận dạng Hệ thống Tự thích ứng Cho Robot Dựa Trên Mô hình Thế giới — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_World-Model-Based_System_Ident|World-Model-Based System Identification and Adaptive Humanoid Control]] · [link](https://arxiv.org/abs/2612.25700) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình thế giới trong dự đoán động lực học robot]]