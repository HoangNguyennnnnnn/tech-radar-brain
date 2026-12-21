---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-21
status: draft
source_count: 3
---

# Mô hình AI Tự lái và Lập bản đồ Xe tự hành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI Tự lái và Lập bản đồ Xe tự hành]] · 3 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Các công nghệ AI phục vụ xe tự hành và robot di động đạt nhiều bước tiến quan trọng về tính an toàn và khả năng thích ứng môi trường. Mô hình tự lái end-to-end FlowGuide xử lý bài toán tự lái từ camera đơn mà không cần đến hệ thống LiDAR, nhiều camera hay mô hình ngôn ngữ phức tạp. Khác với các phương pháp trước đây chỉ xem dòng quang học (optical flow) là dữ liệu đầu vào, FlowGuide dự báo dòng quang học tương lai đa quy mô để hướng sự chú ý không gian vào các vùng sắp có thay đổi chuyển động, đồng thời trích xuất tín hiệu nguy hiểm để kích hoạt phanh sớm. Thử nghiệm khép kín trên phần mềm CARLA cho thấy FlowGuide nâng chỉ số Driving Score thêm 28%, giảm 57% va chạm với vật thể chuyển động và giảm 63% va chạm với người đi xe đạp.

Trong bài toán lập bản đồ và định vị lại (relocalization) của robot di động, hệ thống CROSS 2 giải quyết thách thức thay đổi ánh sáng, thời tiết và kết cấu môi trường qua nhiều phiên làm việc. CROSS 2 tinh chỉnh mô hình nền tảng VGGT-X để dự báo độ đồng quan sát và đăng ký vị trí tương đối, khôi phục tỷ lệ mét từ cảm biến onboard và xác minh thống kê trước khi nạp vào bản đồ. Trên tập dữ liệu thực tế ROVER kéo dài 14 tháng (bao gồm cả ban đêm), CROSS 2 đạt tỷ lệ định vị lại thành công 95-96%, vượt trội so với mức 76% của đối chiếu đặc trưng truyền thống và 33% của các hệ thống SLAM khác.

Cuối cùng, trong mảng quản lý giao thông đô thị, mô hình H2MTP (Hierarchical Hyperbolic Learning) giải quyết bài toán dự báo quỹ đạo từ vết GPS bị phân bố không đều. H2MTP duy trì động học liên tục trong không gian Euclidean nhưng nhúng các lưới đa quy mô vào quả cầu Poincaré Hyperbolic để biểu diễn cấu trúc nhánh đường phố, giúp phân tách chính xác các quỹ đạo chung hành lang trước khi rẽ.

## Nguồn (3)
- [[2026-12-17_radar_H2MTP_Hierarchical_Hyperbolic_|H2MTP: Hierarchical Hyperbolic Learning with Predictive Route Contrast for Trajectory Prediction]] · [link](https://arxiv.org/abs/2612.23073) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_FlowGuide_Future_Motion-Aware_|FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving]] · [link](https://arxiv.org/abs/2612.27577) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CROSS_2_Multi-Session_Mapping_|CROSS 2: Multi-Session Mapping with Change-Robust Relocalization]] · [link](https://arxiv.org/abs/2612.23926) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
