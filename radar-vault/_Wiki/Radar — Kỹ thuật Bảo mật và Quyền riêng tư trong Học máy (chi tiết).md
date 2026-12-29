---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Kỹ thuật Bảo mật và Quyền riêng tư trong Học máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Bảo mật và Quyền riêng tư trong Học máy]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Khung PATE (Private Aggregation of Teacher Ensembles) truyền thống phụ thuộc lớn vào tập dữ liệu công khai có cùng phân phối với dữ liệu nhạy cảm—điều hiếm khi khả thi trong thực tế. Khung DIET-PATE khắc phục triệt để rào cản này bằng cách kết hợp hai kỹ thuật: (1) sử dụng dữ liệu tổng hợp sinh ra từ thuật toán để huấn luyện sơ bộ mô hình giáo viên và học sinh mà không đụng đến ngân sách vi phân (privacy budget), và (2) sử dụng chưng cất tri thức không cần dữ liệu (data-free knowledge distillation) để giảm thiểu lệch phân phối khi chuyển giao tri thức qua các truy vấn ngoài phân phối. Mở rộng sang bài toán học cộng tác đa bên, DIET-CaPC giúp giảm nghẽn tính toán suy luận bảo mật mà vẫn duy trì cam kết bảo vệ dữ liệu chuẩn PATE.

## Nguồn (1)
- [[2026-12-15_radar_DIET-PATE_PATE_without_Public_|DIET-PATE: PATE without Public In-Distribution Data for Centralized and Distributed Private Learning]] · [link](https://arxiv.org/abs/2612.17707) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
