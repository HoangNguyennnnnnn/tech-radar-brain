---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Giải pháp Tự lưu trữ và Quản lý Thiết bị Cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp Tự lưu trữ và Quản lý Thiết bị Cá nhân]] · 9 nguồn · 🗓 2026-09-16

## Tổng hợp đầy đủ

- **Quản lý Đa phương tiện và Giám sát an ninh**: Immich là giải pháp thay thế Google Photos tự lưu trữ mạnh mẽ, hỗ trợ hiển thị siêu dữ liệu EXIF, bản đồ, nhận diện khuôn mặt và sao lưu nền trên di động. Frigate tối ưu hóa tài nguyên giám sát bằng cách chỉ chạy nhận diện vật thể bằng AI (TensorFlow) khi phát hiện chuyển động, tích hợp sâu với Home Assistant và hỗ trợ truyền phát WebRTC độ trễ thấp.
- **Điều khiển và Kết nối thiết bị**: JetKVM sử dụng ngôn ngữ Golang trên Linux để truyền tải video 1080p@60FPS qua WebRTC hoặc Tailscale, cho phép quản trị viên cài đặt hệ điều hành hoặc sửa lỗi khởi động từ xa. OpenDisplay giải quyết hạn chế của Apple Sidecar khi hỗ trợ cả iPhone làm màn hình phụ Retina HiDPI có cảm ứng mà không cần tài khoản Apple ID hay dongle phần cứng. AndroidMic và iloader hỗ trợ tối đa hóa công năng của thiết bị di động cũ (làm micro cho PC hoặc hỗ trợ cài đặt SideStore trên iOS).
- **Tri thức ngoại tuyến và Chia sẻ dữ liệu**: Project NOMAD được thiết kế để chạy trên phần cứng sở hữu cá nhân (khuyến nghị Ubuntu 26.04 LTS), chứa hàng ngàn cuốn sách, bản đồ và khóa học có thể truy cập qua trình duyệt mà không cần Internet. Để di chuyển dữ liệu giữa các thiết bị này, LocalSend sử dụng REST API và mã hóa HTTPS trong mạng nội bộ để truyền tệp tin an toàn với tốc độ cao.

## Nguồn (9)
- [[2026-09-16_radar_immich-appimmich|immich-app/immich]] · [link](https://github.com/immich-app/immich)
- [[2026-09-16_radar_blakeblackshearfrigate|blakeblackshear/frigate]] · [link](https://github.com/blakeblackshear/frigate)
- [[2026-09-16_radar_jetkvmkvm|jetkvm/kvm]] · [link](https://github.com/jetkvm/kvm)
- [[2026-09-16_radar_peetzwegopendisplay|peetzweg/opendisplay]] · [link](https://github.com/peetzweg/opendisplay)
- [[2026-09-16_radar_Crosstalk-Solutionsproject-nom|Crosstalk-Solutions/project-nomad]] · [link](https://github.com/Crosstalk-Solutions/project-nomad)
- [[2026-09-16_radar_localsendlocalsend|localsend/localsend]] · [link](https://github.com/localsend/localsend)
- [[2026-09-14_radar_teamcloudayAndroidMic|teamclouday/AndroidMic]] · [link](https://github.com/teamclouday/AndroidMic)
- [[2026-09-13_radar_nab138iloader|nab138/iloader]] · [link](https://github.com/nab138/iloader)
- [[2026-09-13_radar_SonarrSonarr|Sonarr/Sonarr]] · [link](https://github.com/Sonarr/Sonarr)

## Liên quan
- [[Radar — Công cụ và Nền tảng Quản lý Ảnh & Video]]
- [[Radar — Công cụ và Nền tảng Quản lý Dữ liệu & Lưu trữ]]
- [[Radar — Quản lý Dữ liệu Cá nhân và Riêng tư]]