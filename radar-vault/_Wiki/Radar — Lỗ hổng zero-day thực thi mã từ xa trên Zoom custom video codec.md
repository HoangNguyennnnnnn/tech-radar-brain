---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Zoom
- Zero-day
- RCE
- Custom Video Codec
- IDA Pro
- Reverse Engineering
updated: '2026-12-08'
status: draft
source_count: 1
---

# Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-08

## Vấn đề

- Tồn tại lỗ hổng RCE zero-day trong thành phần custom video codec của Zoom hiện vẫn chưa được phát hành bản vá. · 🗓 2026-12-08
- Tiến trình phân tích ngược mã nguồn gặp trở ngại do file binary của Zoom trên Linux có dung lượng vượt quá 300 MB với hơn 500.000 hàm. · 🗓 2026-12-08

## Điểm chính

- Một nhà nghiên cứu bảo mật đã phát hiện lỗ hổng thực thi mã từ xa (RCE) zero-day chưa được vá trong bộ mã hóa/giải mã video (custom video codec) của Zoom.
- Nghiên cứu được thực hiện độc lập trong 4 ngày liên tục (khoảng 60–70 giờ làm việc) nhằm so sánh tốc độ tìm lỗi giữa chuyên gia con người và AI.
- Tác giả tận dụng kiến trúc mô-đun trên các nền tảng Windows, macOS, Android để khoanh vùng 70.000 tên hàm xuất (exported functions) từ 148 tập tin thay vì chỉ phân tích file binary đơn khối trên Linux.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec (chi tiết)|Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec — chi tiết]]

## Nguồn (1)
- [[2026-12-08_radar_Finding_a_zero-day_RCE_in_Zoom|Finding a zero-day RCE in Zoom's custom video codec]] · [link](https://mrbruh.com/zoom/) · 📅 Tue, 08 Dec 2026 01:32:55 +0000

## Liên quan
- [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer]]