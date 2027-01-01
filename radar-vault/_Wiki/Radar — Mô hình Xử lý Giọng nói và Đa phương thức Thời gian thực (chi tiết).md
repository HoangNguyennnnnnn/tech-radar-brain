---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2027-01-01
status: draft
source_count: 4
---

# Mô hình Xử lý Giọng nói và Đa phương thức Thời gian thực — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Xử lý Giọng nói và Đa phương thức Thời gian thực]] · 4 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Lĩnh vực AI giọng nói đạt nhiều bước tiến về khả năng tối ưu phần cứng và tính mở. Kanti TTS chạy hoàn toàn trên C99 không cấp phát bộ nhớ, hỗ trợ nhúng trực tiếp vào vi điều khiển như ESP32-C3, Raspberry Pi và thiết bị y tế. Dự án `tinyasr.blood` ứng dụng ngôn ngữ Blood và Metal trên GPU Apple Silicon giúp nhận dạng giọng nói nhanh gấp 190 lần thời gian thực.

Ở phân khúc mô hình đa phương thức, OpenBMB cung cấp bản phát hành mã nguồn mở Apache-2.0 cho MiniCPM-o 5.5 giúp xử lý luồng live stream âm thanh/hình ảnh. Đồng thời, cộng đồng phát triển ứng dụng VoiceDive viết bằng Swift tinh khiết cho phép người dùng macOS ra lệnh điều khiển hệ thống bằng giọng nói thông qua API OpenRouter mà không cần đăng ký gói ChatGPT Pro/Business đắt đỏ.

---

## Nguồn (4)
- [[2027-01-01_radar_Show_HN_Kanti_TTS_254KB_CPU-On|Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model]] · [link](https://kantiai.com/) · 📅 Tue, 29 Dec 2026 14:34:56 +0000
- [[2027-01-01_radar_The_Daily_Thursday_31_December|The Daily · Thursday 31 December 2026 — OpenBMB releases open weights for full-duplex MiniCPM-o 5.5]] · [link](https://ai.info/daily/2026-12-31) · 📅 Thu, 31 Dec 2026 00:33:05 GMT
- [[2027-01-01_radar_mahimairajatinyasrblood|mahimairaja/tinyasr.blood]] · [link](https://github.com/mahimairaja/tinyasr.blood) · 📅 2026-12-30T13:20:49Z
- [[2027-01-01_radar_KinGao294voicedive|KinGao294/voicedive]] · [link](https://github.com/KinGao294/voicedive) · 📅 2026-12-31T04:28:19Z
