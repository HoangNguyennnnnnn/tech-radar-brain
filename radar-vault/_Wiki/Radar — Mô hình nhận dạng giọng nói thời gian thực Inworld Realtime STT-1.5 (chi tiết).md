---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-20
---

# Mô hình nhận dạng giọng nói thời gian thực Inworld Realtime STT-1.5 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nhận dạng giọng nói thời gian thực Inworld Realtime STT-1.5]] · 1 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

[[Radar — Mô hình nhận dạng giọng nói thời gian thực Inworld Realtime STT-1.5|Inworld AI]] ra mắt [[Radar — Mô hình nhận dạng giọng nói thời gian thực Inworld Realtime STT-1.5|Realtime STT-1.5]], mô hình nhận dạng giọng nói chuyển đổi thành văn bản (speech-to-text) dạng luồng (streaming) thiết kế cho các agent voice AI thời gian thực như tổng đài tự động, trợ lý gia sư và ứng dụng đồng hành. Mô hình kết hợp công cụ nhận dạng nâng cấp cùng bộ phát hiện lượt nói SAVA (25.5M tham số, phát hành mã nguồn mở theo giấy phép Apache 2.0).

Trong các thử nghiệm độc lập của Coval, độ trễ trả về văn bản hoàn chỉnh của mô hình đạt xấp xỉ 58 ms. Tỷ lệ lỗi từ (WER) đối với tiếng Anh đàm thoại được giảm đáng kể xuống còn 2.53%. Bộ phát hiện SAVA giúp xác định điểm kết thúc lượt nói dưới 500 ms trong 48% trường hợp, cho phép các nhà phát triển điều chỉnh ngưỡng phản hồi hoặc thiết lập cơ chế push-to-talk.

Dịch vụ được cung cấp qua Cloud API hỗ trợ kết nối WebSocket và REST với mức phí $0.10/giờ âm thanh (áp dụng chung cho cả xử lý luồng trực tiếp và các file âm thanh bất đồng bộ). Mô hình hỗ trợ 30 ngôn ngữ, tính năng tự động phát hiện ngôn ngữ, ghi mốc thời gian và phân tách người nói.

---

## Nguồn (1)
- [[2026-12-20_radar_Inworld_AI_releases_Realtime_S|Inworld AI releases Realtime STT-1.5 with 58 ms latency and $0.10 per hour pricing]] · [link](https://digestai.news/story/inworld-ai-releases-realtime-stt-1-5-with-58-ms-latency-and-0-10-per-h?utm_source=rss) · 📅 Sat, 19 Dec 2026 18:34:00 GMT