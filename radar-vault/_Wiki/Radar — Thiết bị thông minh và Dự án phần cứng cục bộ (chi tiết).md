---
type: note
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
---

# Thiết bị thông minh và Dự án phần cứng cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thiết bị thông minh và Dự án phần cứng cục bộ]] · 2 nguồn · 🗓 2026-09-24

## Tổng hợp đầy đủ

- **EchoMuse**: Thay thế firmware Alexa gốc bằng một máy chủ Go siêu nhẹ kết hợp với bộ điều khiển Python. Thiết bị hoạt động như một vệ tinh thoại cục bộ kết nối với tính năng Assist của Home Assistant. Quá trình nhận diện từ khóa kích hoạt (wake word) chạy trên bộ điều khiển thông qua thư viện `openwakeword`, hỗ trợ tính năng ngắt lời (barge-in) nhờ bộ khử tiếng vọng SpeexDSP và cơ chế điều phối đa phòng thông minh.
- **Fugleramme**: Sử dụng công cụ phân loại âm thanh BirdNET-Go để lắng nghe qua microphone của Raspberry Pi 5. Khi phát hiện tiếng chim hót trong vườn, hệ thống sẽ đối chiếu loài chim với kho tranh minh họa thế kỷ 19, sau đó dựng hình và cập nhật lên màn hình e-ink Inky Impression (hoặc hiển thị qua giao diện web kiosk cục bộ).

---

## Nguồn (2)
- [[2026-09-19_radar_wilbowesEchoMuse|wilbowes/EchoMuse]] · [link](https://github.com/wilbowes/EchoMuse)
- [[2026-09-19_radar_arnegiacomofugleramme|arnegiacomo/fugleramme]] · [link](https://github.com/arnegiacomo/fugleramme)

## Liên quan
- [[Radar — Biến loa Amazon Echo thành vệ tinh giọng nói Home Assistant nội bộ]]
- [[Radar — Hệ sinh thái công cụ mã nguồn mở và dự án tự host]]
- [[Radar — Dự án Phần cứng DIY và Tái sử dụng Thiết bị Cũ]]