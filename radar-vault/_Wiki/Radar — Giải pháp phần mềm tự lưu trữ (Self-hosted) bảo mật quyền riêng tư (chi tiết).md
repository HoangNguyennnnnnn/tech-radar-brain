---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-19'
---

# Giải pháp phần mềm tự lưu trữ (Self-hosted) bảo mật quyền riêng tư — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp phần mềm tự lưu trữ (Self-hosted) bảo mật quyền riêng tư]] · 8 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

Làn sóng phần mềm tự lưu trữ (self-hosted) và ưu tiên dữ liệu cục bộ (local-first) đang bùng nổ, giúp người dùng và doanh nghiệp thoát khỏi sự phụ thuộc vào đám mây và các mô hình đăng ký trả phí:
- **OpenObserve (O2)**: Nền tảng quan sát (observability) đám mây cho log, metric, trace, RUM và LLM. Nhờ thiết kế lưu trữ dạng cột Parquet và tích hợp S3, OpenObserve giảm chi phí lưu trữ tới 140 lần so với Elasticsearch và triển khai chỉ bằng một file binary duy nhất.
- **Quản lý cá nhân (Wealthfolio & SparkyFitness)**: `Wealthfolio` là công cụ theo dõi tài chính cá nhân, tài sản và chi tiêu lưu trữ dữ liệu hoàn toàn trên thiết bị. `SparkyFitness` là giải pháp thay thế tự lưu trữ cho MyFitnessPal, Flo, Hevy để theo dõi dinh dưỡng, tập luyện và chỉ số cơ thể cho cả gia đình mà không chia sẻ dữ liệu với bên thứ ba.
- **Thay thế dịch vụ Big Tech (Immich & LocalSend)**: `Immich` cung cấp giải pháp quản lý ảnh và video tự lưu trữ hiệu năng cao, hỗ trợ sao lưu tự động, nhận diện khuôn mặt/vật thể bằng AI cục bộ. `LocalSend` là giải pháp chia sẻ file đa nền tảng an toàn qua mạng nội bộ bằng REST API và mã hóa HTTPS, thay thế hoàn hảo cho AirDrop mà không cần kết nối Internet.
- **Điều khiển và Giám sát phần cứng (JetKVM & Frigate)**: `JetKVM` là giải pháp KVM over IP mã nguồn mở, truyền video 1080p@60FPS với độ trễ chỉ 30-60ms qua H.264, hỗ trợ WebRTC và Tailscale/Headscale. `Frigate` là hệ thống NVR giám sát camera IP sử dụng OpenCV và Tensorflow để phát hiện vật thể thời gian thực cục bộ, giảm thiểu tài nguyên bằng cách chỉ chạy phát hiện khi có chuyển động.
- **Project NOMAD**: Máy chủ giáo dục và tri thức ngoại tuyến, tích hợp sẵn Wikipedia, hàng ngàn cuốn sách, khóa học, bản đồ và AI cục bộ, hoạt động hoàn toàn không cần Internet trên các thiết bị chạy Debian/Ubuntu.

---

## Nguồn (8)
- [[2026-09-18_radar_openobserveopenobserve|openobserve/openobserve]] · [link](https://github.com/openobserve/openobserve)
- [[2026-09-17_radar_wealthfoliowealthfolio|wealthfolio/wealthfolio]] · [link](https://github.com/wealthfolio/wealthfolio)
- [[2026-09-17_radar_CodeWithCJSparkyFitness|CodeWithCJ/SparkyFitness]] · [link](https://github.com/CodeWithCJ/SparkyFitness)
- [[2026-09-16_radar_immich-appimmich|immich-app/immich]] · [link](https://github.com/immich-app/immich)
- [[2026-09-16_radar_localsendlocalsend|localsend/localsend]] · [link](https://github.com/localsend/localsend)
- [[2026-09-16_radar_jetkvmkvm|jetkvm/kvm]] · [link](https://github.com/jetkvm/kvm)
- [[2026-09-16_radar_blakeblackshearfrigate|blakeblackshear/frigate]] · [link](https://github.com/blakeblackshear/frigate)
- [[2026-09-16_radar_Crosstalk-Solutionsproject-nom|Crosstalk-Solutions/project-nomad]] · [link](https://github.com/Crosstalk-Solutions/project-nomad)

## Liên quan
- [[Radar — Hạ tầng mạng, Giám sát & Bảo mật doanh nghiệp]]