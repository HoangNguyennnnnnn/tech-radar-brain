---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Tiến trình cập nhật Asahi Linux 7.4 cho chip Apple Silicon — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiến trình cập nhật Asahi Linux 7.4 cho chip Apple Silicon]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Dự án Asahi Linux vừa phát hành báo cáo tiến độ 7.4 song song với bản phát hành chính thức của nhân Linux 7.4. Trong đợt cập nhật này, nhóm phát triển tiếp tục đóng góp nhiều bản vá trực tiếp lên kernel mailing list. Đáng chú ý, các DeviceTree đầu tiên cho dòng chip Apple M5 đã được gửi lên, giúp các thiết bị này khởi động được giao diện hiển thị framebuffer cơ bản. Đối với hệ chip M3, thông tin điểm hoạt động CPU (operating point) đã được bổ sung nhằm hỗ trợ cơ chế lập lịch nhận biết năng lượng (Energy-Aware Scheduling) và quản lý tần số CPU. Các thảo luận để chuyển upstream cho các trình điều khiển cốt lõi như AVD driver, macaudio driver và hỗ trợ giao tiếp USB cho chip M3 vẫn đang được tiến hành.

Về mảng âm thanh, hệ thống máy Mac sử dụng nhiều loại chip khuếch đại loa khác nhau: phần lớn dùng vi mạch Texas Instruments TAS2764, riêng M1 MacBook Air và M1 MacBook Pro 13" (phiên bản Touch Bar) sử dụng TAS2770, còn giắc cắm tai nghe dùng hai biến thể của Cirrus Logic CS42L42. Trước đây, tần số lấy mẫu phần cứng bị khóa cố định ở mức 48 kHz để mô phỏng hành vi của macOS, nhưng nhóm nghiên cứu đang điều chỉnh để tối ưu hóa quá trình xử lý tín hiệu âm thanh này.

---

## Nguồn (1)
- [[2026-12-28_radar_Asahi_Linux_Progress_Linux_74|Asahi Linux Progress Linux 7.4]] · [link](https://asahilinux.org/2026/12/progress-report-7-4/) · 📅 Sun, 27 Dec 2026 10:13:54 +0000
