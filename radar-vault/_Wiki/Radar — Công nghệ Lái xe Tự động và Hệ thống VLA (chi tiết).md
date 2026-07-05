---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-05'
---

# Công nghệ Lái xe Tự động và Hệ thống VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Lái xe Tự động và Hệ thống VLA]] · 6 nguồn · 🗓 2026-07-03

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới)

**Công nghệ Lái xe tự động & Mô hình hóa quỹ đạo**
*   **Mô hình VLA trong lái xe tự động**: Các mô hình Hành động - Ngôn ngữ - Thị giác (VLA) đang chuyển đổi mô hình lái xe tự động bằng cách kết hợp tri thức thế giới và khả năng tuân thủ hướng dẫn ngôn ngữ của các mô hình ngôn ngữ lớn (VLM).
*   **Hạn chế hiện tại**: Các mô hình VLA hiện tại thường thiếu trí tuệ không gian định hướng lái xe do phụ thuộc quá nhiều vào token hình ảnh phối cảnh và tiền nghiệm ngôn ngữ.
*   **Giải pháp DriveStack-VLA (arXiv:2606.24051v1)**: 
    *   Đưa biểu diễn Bird-Eye-View (BEV) vào bộ giải mã LLM thông qua kết nối kiểu DeepStack.
    *   Đề xuất cơ chế Render-Teacher Alignment để căn chỉnh tiêu điểm cảm nhận của hình ảnh thực tế với hình ảnh raster hóa.
    *   Tích hợp một mô-đun tự phê bình dựa trên đầu (head-based self-critique) để xếp hạng các quỹ đạo được lấy mẫu và tinh chỉnh quỹ đạo tốt nhất nhằm thu hẹp khoảng cách trong việc lựa chọn quỹ đạo đa phương thức.
    *   *Hiệu suất*: Đạt 91,6 PDMS trên NAVSIMv1, 91,0 EPDMS trên NAVSIMv2 và điểm lái xe 79,49 (tỷ lệ thành công 56,36%) trên Bench2Drive.
*   **Giải pháp kiểm định quỹ đạo DriveVer**: Đề xuất DriveVer, một bộ xác thực thời gian thử nghiệm (Test-Time Verifier) siêu nhẹ chỉ với 34 triệu tham số cho các mô hình lái xe tự hành đầu-cuối (end-to-end). DriveVer kết hợp quỹ đạo ứng viên với hình ảnh đa góc nhìn và đặc tính động học của xe để chấm điểm an toàn và tinh chỉnh hình học quỹ đạo, giúp cải thiện đáng kể độ an toàn mà không tốn chi phí huấn luyện lại mô hình gốc.

**Thị trường Xe điện & Hàng không tự hành**
*   **Tesla lội ngược dòng doanh số**: Tesla đã bàn giao hơn 480.000 xe trong Q2 (sản xuất 451.758 xe, giao 467.762 xe Model 3/Y và 12.364 xe khác bao gồm Cybertruck, Model S/X). Đây là quý Q2 có số lượng bàn giao thực tế tốt nhất lịch sử của hãng, giúp Tesla tạm thời đẩy lùi đà suy giảm doanh số kéo dài hai năm qua nhờ vào việc mở rộng địa lý và tung ra các phiên bản giá rẻ hơn.
*   **Bê bối an toàn tại Wisk Aero**: Briahna O’Neill, cựu quản lý phần mềm tại hãng taxi bay điện Wisk Aero (thuộc Boeing), đã đệ đơn kiện công ty lên Tòa án Thượng thẩm Santa Clara. Cô cáo buộc mình bị sa thải oan uổng chỉ vài tuần sau khi gửi hai báo cáo an toàn nội bộ chỉ ra việc Wisk cắt giảm quy trình kiểm thử phần mềm theo yêu cầu của FAA để kịp tiến độ bay thử nghiệm vào năm 2025. Wisk hiện là một trong 8 công ty được FAA phê duyệt tham gia chương trình thử nghiệm taxi bay tự hành 3 năm.

## Nguồn (6)
- [[2026-07-03_radar_Boeing-owned_Wisk_Aero_accused|Boeing-owned Wisk Aero accused of firing manager who raised safety concerns]] · [link](https://techcrunch.com/2026/07/02/boeing-owned-wisk-aero-accused-of-firing-manager-who-raised-safety-concerns/) · 📅 Thu, 02 Jul 2026 17:30:04 +0000
- [[2026-07-03_radar_Tesla_saw_a_massive_sales_jump|Tesla saw a massive sales jump in the second quarter]] · [link](https://techcrunch.com/2026/07/02/tesla-saw-a-massive-sales-jump-in-the-second-quarter/) · 📅 Thu, 02 Jul 2026 13:20:15 +0000
- [[2026-07-03_radar_DriveVer_Lightweight_Trajector|DriveVer: Lightweight Trajectory Evaluator as Test-Time Verifier for Autonomous Driving]] · [link](https://arxiv.org/abs/2607.00399) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Geometry-Informed_Computer_V|A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle]] · [link](https://arxiv.org/abs/2606.23699) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Bayer_Task-Optimal_Sens|Beyond Bayer: Task-Optimal Sensor Co-Design for Robust Autonomous-Driving Segmentation]] · [link](https://arxiv.org/abs/2606.24096) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DriveStack-VLA_Render-Teacher_|DriveStack-VLA: Render-Teacher Alignment for BEV-Based DeepStack Vision-Language-Action Model]] · [link](https://arxiv.org/abs/2606.24051) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Hạ tầng đám mây, Trung tâm dữ liệu và Thách thức về năng lượng, bảo mật]]