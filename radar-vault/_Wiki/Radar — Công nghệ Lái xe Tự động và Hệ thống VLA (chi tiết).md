---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-06-25
status: draft
source_count: 3
---

# Công nghệ Lái xe Tự động và Hệ thống VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Lái xe Tự động và Hệ thống VLA]] · 3 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Các mô hình Hành động - Ngôn ngữ - Thị giác (VLA) đang chuyển đổi mô hình lái xe tự động bằng cách kết hợp tri thức thế giới và khả năng tuân thủ hướng dẫn ngôn ngữ của các mô hình ngôn ngữ lớn (VLM).

Tuy nhiên, các mô hình VLA hiện tại thường thiếu trí tuệ không gian định hướng lái xe do phụ thuộc quá nhiều vào token hình ảnh phối cảnh và tiền nghiệm ngôn ngữ. Để giải quyết vấn đề này, **DriveStack-VLA** (arXiv:2606.24051v1) đưa ra hai thành phần mô hình hóa thị giác kép. Hệ thống đưa biểu diễn Bird-Eye-View (BEV) vào bộ giải mã LLM thông qua kết nối kiểu DeepStack, đồng thời đề xuất cơ chế Render-Teacher Alignment để căn chỉnh tiêu điểm cảm nhận của hình ảnh thực tế với hình ảnh raster hóa. Để thu hẹp khoảng cách trong việc lựa chọn quỹ đạo đa phương thức, mô hình tích hợp một mô-đun tự phê bình dựa trên đầu (head-based self-critique) để xếp hạng các quỹ đạo được lấy mẫu và tinh chỉnh quỹ đạo tốt nhất. DriveStack-VLA đạt hiệu suất ấn tượng với 91,6 PDMS trên NAVSIMv1, 91,0 EPDMS trên NAVSIMv2 và điểm lái xe 79,49 (tỷ lệ thành công 56,36%) trên Bench2Drive.

## Nguồn (3)
- [[2026-06-24_radar_A_Geometry-Informed_Computer_V|A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle]] · [link](https://arxiv.org/abs/2606.23699) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Bayer_Task-Optimal_Sens|Beyond Bayer: Task-Optimal Sensor Co-Design for Robust Autonomous-Driving Segmentation]] · [link](https://arxiv.org/abs/2606.24096) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DriveStack-VLA_Render-Teacher_|DriveStack-VLA: Render-Teacher Alignment for BEV-Based DeepStack Vision-Language-Action Model]] · [link](https://arxiv.org/abs/2606.24051) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
