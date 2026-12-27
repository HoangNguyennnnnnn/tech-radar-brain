---
type: note
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
---

# Ứng dụng Tiện ích & Tự động hóa Mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Tiện ích & Tự động hóa Mã nguồn mở]] · 10 nguồn · 🗓 2026-09-20

## Tổng hợp đầy đủ

- **EchoMuse**: Thay thế firmware Alexa trên Echo Dot Gen 2 bằng một Go server nhẹ kết hợp Python controller. Thiết bị hoạt động như một vệ tinh ESPHome cục bộ cho Home Assistant, hỗ trợ nhận diện từ khóa kích hoạt (wake word) tùy chỉnh qua openwakeword, tính năng ngắt lời (barge-in) nhờ bộ khử tiếng vọng speexdsp tích hợp.
- **Stirling-PDF**: Nền tảng biên tập PDF toàn diện hỗ trợ gộp, chia tách, ký tên, xóa thông tin nhạy cảm (redact), chuyển đổi, OCR và nén. Hỗ trợ quy trình tự động hóa không cần code (no-code pipelines) trực tiếp trên giao diện và cung cấp REST API cho doanh nghiệp.
- **Remotion**: Cho phép lập trình viên và AI Agent tạo video bằng mã nguồn React. Hỗ trợ kết xuất hàng loạt (batch rendering) hàng triệu video trên hạ tầng tự có (AWS Lambda, Vercel) và thiết kế các hệ thống hoạt ảnh động.
- **Hyperswitch (Juspay)**: Hạ tầng thanh toán có thể tùy biến, đạt chuẩn PCI. Cho phép doanh nghiệp tích hợp và định tuyến thông minh giữa nhiều nhà cung cấp thanh toán, phát hiện phí ẩn và giảm thiểu tỷ lệ bỏ giỏ hàng nhờ cơ chế tự động thử lại (retry).
- **Các tiện ích cá nhân & Cộng đồng**:
  - **OhMyKeymint**: Bản thực thi keystore tùy chỉnh cho Android Keystore Spoofer (Android 12+), giúp tăng độ ẩn nạp trước các công cụ phát hiện root/unlock.
  - **py12306**: Trợ lý mua vé tàu 12306 (Trung Quốc) hỗ trợ chạy phân tán, đa tài khoản, đa tác vụ và quản lý qua giao diện Web/Docker.
  - **Actual Budget**: Ứng dụng quản lý tài chính cá nhân ưu tiên cục bộ (local-first), miễn phí 100%, viết bằng NodeJS và hỗ trợ đồng bộ hóa giữa các thiết bị.
  - **[[Radar — Ứng dụng Local-first và Đời sống|Fugleramme]]**: Khung tranh e-ink chạy trên [[Radar — Thiết bị thông minh và Dự án phần cứng cục bộ|Raspberry Pi]] giúp phát hiện chim trong vườn theo thời gian thực bằng âm thanh (qua BirdNET-Go) và hiển thị dưới dạng tranh minh họa phong cách thế kỷ 19.
  - **Tinycast**: Trình khởi chạy (launcher) siêu nhẹ cho macOS (<100MB RAM) viết bằng SwiftUI/AppKit, hỗ trợ lịch sử clipboard, phím tắt và chạy các tiện ích mở rộng của Raycast.
  - **freeCodeCamp**: Nền tảng học lập trình, toán học và khoa học máy tính miễn phí thông qua các chứng chỉ thực hành tự điều phối.

## Nguồn (10)
- [[2026-09-20_radar_qwq233OhMyKeymint|qwq233/OhMyKeymint]] · [link](https://github.com/qwq233/OhMyKeymint)
- [[2026-09-20_radar_pjialinpy12306|pjialin/py12306]] · [link](https://github.com/pjialin/py12306)
- [[2026-09-19_radar_wilbowesEchoMuse|wilbowes/EchoMuse]] · [link](https://github.com/wilbowes/EchoMuse)
- [[2026-09-19_radar_freeCodeCampfreeCodeCamp|freeCodeCamp/freeCodeCamp]] · [link](https://github.com/freeCodeCamp/freeCodeCamp)
- [[2026-09-19_radar_arnegiacomofugleramme|arnegiacomo/fugleramme]] · [link](https://github.com/arnegiacomo/fugleramme)
- [[2026-09-19_radar_actualbudgetactual|actualbudget/actual]] · [link](https://github.com/actualbudget/actual)
- [[2026-09-19_radar_Stirling-ToolsStirling-PDF|Stirling-Tools/Stirling-PDF]] · [link](https://github.com/Stirling-Tools/Stirling-PDF)
- [[2026-09-18_radar_remotion-devremotion|remotion-dev/remotion]] · [link](https://github.com/remotion-dev/remotion)
- [[2026-09-18_radar_juspayhyperswitch|juspay/hyperswitch]] · [link](https://github.com/juspay/hyperswitch)
- [[2026-09-18_radar_abue-ammartinycast|abue-ammar/tinycast]] · [link](https://github.com/abue-ammar/tinycast)

## Liên quan
- [[Radar — Biến loa Amazon Echo thành vệ tinh giọng nói Home Assistant nội bộ]]
- [[Radar — Hệ sinh thái công cụ mã nguồn mở và dự án tự host]]
- [[Radar — Thiết bị thông minh và Dự án phần cứng cục bộ]]
- [[Radar — Ứng dụng Local-first và Đời sống]]