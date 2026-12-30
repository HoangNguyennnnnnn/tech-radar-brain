---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- FetchBench++
- Cluttered Manipulation
- Collision-Free Retrieval
- Robotic Arm
- Computer-Use Agents
- VLA Models
updated: '2026-12-30'
status: draft
source_count: 1
---

# Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Các mô hình Vision-Language-Action (VLA) zero-shot hiện tại thất bại hoàn toàn (đạt 0.0% tỷ lệ thành công) khi thực hiện gắp vật thể trong môi trường kệ/hộp bị tắc nghẽn và che khuất. · 🗓 2026-12-18
- Các agent sử dụng giao diện máy tính (computer-use agents) chỉ dựa vào thao tác click GUI trên ảnh chụp 2D đạt tỷ lệ thành công gần như bằng 0 (0.0% đến 3.8%) và không giải được bất kỳ tác vụ kệ sâu nào. · 🗓 2026-12-18
- Việc thiếu đám mây điểm (point cloud) hoàn chỉnh và không có thông tin tư thế gắp chuẩn (ground-truth grasps) làm giảm hiệu suất của ngay cả các đường ống xử lý mô-đun tốt nhất xuống chỉ còn 21.2%. · 🗓 2026-12-18

## Điểm chính

- Kiểm kiểm toán 6 trường phái thao tác robot trên 52 tác vụ FetchBench++ với 74 lượt chạy thực nghiệm.
- Mô hình lập kế hoạch OMPL RRT-Connect kết hợp thông tin hình thể chính xác (exact mesh) đạt kết quả tốt nhất là 63.5%.
- Việc bổ sung tư thế tiền gắp dựa trên độ sâu, căn chỉnh chiều ngang và kế hoạch VAMP giúp nâng tỷ lệ gắp thành công của mô hình gpt-6.3-astra qua Codex CLI từ 3.8% lên 25.0%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không (chi tiết)|Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Where_Does_Cluttered_Manipulat|Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++]] · [link](https://arxiv.org/abs/2612.25782) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa suy luận thời gian thực 60 Hz cho mô hình robot pi_0.5]]
- [[Radar — Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]
- [[Radar — Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội]]
- [[Radar — Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế]]