---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-17
status: draft
source_count: 2
---

# Điều khiển di chuyển robot bốn chân vượt địa hình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển di chuyển robot bốn chân vượt địa hình]] · 2 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Các robot bốn chân đang ngày càng hoàn thiện khả năng vận động khéo léo trên địa hình phức tạp bất chấp các giới hạn về cảm biến thực tế. Phương pháp TrustLoco giải quyết rủi ro khi robot di chuyển trong môi trường thực tế bị nhiễu camera độ sâu, lừa bóng hoặc lóa sáng. Khung này chia làm hai phần: Module VTE phát hiện và loại bỏ các vùng thị giác không đáng tin cậy, trong khi module TCF kết hợp dữ liệu cảm biến bản thể (proprioception) với dữ liệu thị giác sạch. Thử nghiệm trên robot bốn chân gắn bánh xe cho thấy máy vẫn vận hành ổn định, nhảy qua khoảng trống 0,9 m và vượt chướng ngại vật cao 0,8 m (gấp đôi chiều cao đứng).

Đối với tác vụ di chuyển kết hợp thao tác không kẹp giữ (non-prehensile loco-manipulation), nghiên cứu See2Push đề xuất phương pháp huấn luyện cho robot Spot đẩy và sắp xếp đồ đạc. Bằng cách kết hợp chiến lược reset tiếp xúc (contact-reset) lúc huấn luyện chính sách giáo viên, sau đó chưng cất (distill) tri thức sang chính sách sinh viên nhận đầu vào là đám mây điểm (point cloud) từ camera gắn trên robot, hệ thống giúp Spot di chuyển và đẩy chính xác các vật thể cồng kềnh, vật thể có khớp nối hoặc có bánh xe mà không cần hệ thống đo đạc trạng thái bên ngoài.

---

## Nguồn (2)
- [[2026-12-17_radar_See2Push_Distilling_Privileged|See2Push: Distilling Privileged Policies into Point-Cloud Policies for Non-Prehensile Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.23528) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_TrustLoco_Robust_Quadrupedal_P|TrustLoco: Robust Quadrupedal Parkour via Trust-Aware Vision-Proprioception Fusion]] · [link](https://arxiv.org/abs/2612.23745) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
