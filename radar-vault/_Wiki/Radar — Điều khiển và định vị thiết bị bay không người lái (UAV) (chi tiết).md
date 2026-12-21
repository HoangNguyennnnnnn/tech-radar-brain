---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-21
status: draft
source_count: 4
---

# Điều khiển và định vị thiết bị bay không người lái (UAV) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển và định vị thiết bị bay không người lái (UAV)]] · 4 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Ứng dụng AI cho UAV trong môi trường phức tạp (rừng rậm, trong nhà, trên biển) đạt nhiều bước tiến mới:
- **Động lực học nhận biết vật lý (Physics-Informed):** Việc kết hợp tổn thất trạng thái cuối và điểm kiểm tra vận tốc vào mạng HybridKAN giúp khắc phục sự tích tụ sai số lực/mô-men xoắn trên tập dữ liệu bay NeuroBEM.
- **Định vị thị giác dưới vòm cây (MonoS6VO):** Thay thế cơ chế chú ý tự thân (self-attention) bằng mô hình không gian trạng thái SelectiveGlue (dựa trên Mamba-3), giúp tính toán ngữ cảnh có độ phức tạp tuyến tính theo số lượng điểm đặc trưng, đồng thời khôi phục trực tiếp vận tốc tuyệt đối (metric motion).
- **Tìm kiếm cứu hộ hàng hải:** Hệ thống UAV hoàn toàn tự động dự đoán vùng trôi dạt dựa trên thời tiết, cập nhật bản đồ xác suất vị trí nạn nhân theo thời gian thực từ dữ liệu cảm biến onboard (RGB, NIR, Thermal), thử nghiệm thành công 68.4 phút trên biển thực tế.
- **Mô phỏng bay trong nhà quy mô lớn (IndoorUAV-v2):** Cung cấp 2.7 triệu tác vụ định vị tầm xa và 3.1 triệu tác vụ VLA trong Unreal Engine 5, giúp đánh giá chính xác khả năng tuân thủ lệnh và né va chạm của các mô hình điều khiển UAV.

---

## Nguồn (4)
- [[2026-12-16_radar_Physics-Informed_Learning_for_|Physics-Informed Learning for Quadrotor Dynamics]] · [link](https://arxiv.org/abs/2612.19549) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Autonomous_Aerial_Man-Overboar|Autonomous Aerial Man-Overboard Search Operations]] · [link](https://arxiv.org/abs/2612.28444) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_MonoS6VO_Efficient_Mamba-Based|MonoS6VO: Efficient Mamba-Based Monocular Visual Odometry for Forest Environments]] · [link](https://arxiv.org/abs/2612.20047) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_IndoorUAV-v2_Benchmarking_Indo|IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity]] · [link](https://arxiv.org/abs/2612.20084) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
