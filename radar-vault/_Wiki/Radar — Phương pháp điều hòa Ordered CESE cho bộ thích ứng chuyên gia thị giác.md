---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Ordered CESE
- Sparse Visual Expert Adapters
- ViT-B/16
- CIFAR-100-C
- Routing Regularization
updated: '2026-12-27'
status: draft
source_count: 1
---

# Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Đề xuất Ordered CESE, kỹ thuật điều hòa tuyến đường (routing regularizer) theo tầng cho các bộ thích ứng chuyên gia thị giác thưa.
- Neo các góc quan sát bị nhiễu/che khuất vào danh tính chuyên gia xử lý góc nhìn sạch (clean view).
- Áp dụng các ràng buộc xác suất lên router trước khi thực hiện chọn top-k cứng.
- Cải thiện 0.50% độ chính xác ảnh sạch và 0.96% độ chính xác trung bình trên 95 điều kiện biến dạng CIFAR-100-C với ViT-B/16.
- Chỉ áp dụng khi huấn luyện; quá trình suy luận không tốn thêm chi phí tính toán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác (chi tiết)|Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Perturbation-Prior_Routing_Reg|Perturbation-Prior Routing Regularization for Sparse Visual Expert Adapters]] · [link](https://arxiv.org/abs/2612.14334) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp]]