---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Trong các bộ thích ứng chuyên gia thị giác thưa (sparse expert adapters), các hình ảnh bị biến dạng nhẹ thường bị điều hướng (route) sang các chuyên gia khác nhau, làm mất đi sự ổn định tính toán. Phương pháp [[Radar — Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác|Ordered CESE]] giải quyết bằng cách lấy kết quả định tuyến của ảnh sạch làm mốc chuẩn (anchor) trong lúc huấn luyện, sau đó ép xác suất điều hướng của các ảnh bị nhiễu/che khuất phải tuân theo thứ tự ưu tiên đối với chuyên gia sạch đó. Kỹ thuật này giúp mô hình chống chịu tốt hơn với các biến dạng hình ảnh thực tế mà không làm tăng chi phí chạy thực tế.

---

## Nguồn (1)
- [[2026-12-10_radar_Perturbation-Prior_Routing_Reg|Perturbation-Prior Routing Regularization for Sparse Visual Expert Adapters]] · [link](https://arxiv.org/abs/2612.14334) · 📅 Thu, 10 Dec 2026 00:00:00 -0500