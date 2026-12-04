---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-14'
---

# Công nghệ Robot và Mô hình Dự báo Khoa học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Robot và Mô hình Dự báo Khoa học]] · 2 nguồn · 🗓 2026-08-12

## Tổng hợp đầy đủ

- **Điều khiển [[Radar — Robot nhân hình và làn sóng đổ vốn từ thị trường tài chính|Robot nhân hình]]**: Nền tảng `GR00T-WholeBodyControl` của NVIDIA hỗ trợ các mô hình điều khiển tách biệt (Decoupled WBC - học máy củng cố cho thân dưới và động học ngược IK cho thân trên) được sử dụng trong các dòng robot GR00T N1.5, N1.6 và GEAR-SONIC. Checkpoint SONIC v1.1 mới nhất được huấn luyện với kỹ thuật tăng cường tư thế cổ tay (wrist-pose augmentation) phục vụ cho việc vận hành từ xa 3 điểm (3-point teleoperation). Ngoài ra, hệ thống còn hỗ trợ thiết lập CloudXR/DeviceIO giảm độ trễ truyền tín hiệu.
- **Dự báo thời tiết bằng AI**: `WeatherNext 2` (WN2) kế thừa và phát triển từ các mô hình thế hệ trước là [[Radar — AI cho năng lượng, khí hậu và ô nhiễm — toà nhà, carbon, phát thải, thời tiết|GraphCast]] (dựa trên mạng thần kinh đồ thị) và GenCast (dựa trên mô hình khuếch tán ensemble). Mô hình đạt được những bước đột phá trong việc dự báo quỹ đạo bão nhiệt đới và các hiện tượng thời tiết cực đoan, cung cấp các tệp dữ liệu dự báo xác suất chính xác cao phục vụ cho nghiên cứu khí tượng toàn cầu.

## Nguồn (2)
- [[2026-08-11_radar_NVlabsGR00T-WholeBodyControl|NVlabs/GR00T-WholeBodyControl]] · [link](https://github.com/NVlabs/GR00T-WholeBodyControl)
- [[2026-08-09_radar_google-deepmindweathernext|google-deepmind/weathernext]] · [link](https://github.com/google-deepmind/weathernext)

## Liên quan
- [[Radar — Điều khiển Robot và Mô phỏng chuyển động]]