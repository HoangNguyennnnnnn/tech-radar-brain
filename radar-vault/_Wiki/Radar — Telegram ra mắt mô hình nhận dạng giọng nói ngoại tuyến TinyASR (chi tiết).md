---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2027-01-01'
status: draft
source_count: 1
---

# Telegram ra mắt mô hình nhận dạng giọng nói ngoại tuyến TinyASR — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Telegram ra mắt mô hình nhận dạng giọng nói ngoại tuyến TinyASR]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Telegram đã chính thức trình làng TinyASR, giải pháp chuyển đổi giọng nói thành văn bản (ASR) ngoại tuyến siêu nhẹ dành cho điện thoại, máy tính bảng và trình duyệt web. Mô hình hỗ trợ 75 ngôn ngữ với dung lượng bộ cài cực gọn, chỉ khoảng 30 đến 38 MiB cho mỗi gói ngôn ngữ nhờ áp dụng kỹ thuật lượng hóa INT4.

TinyASR được viết trên nền tảng Rust và biên dịch sang WebAssembly, cho phép xử lý âm thanh 2 lượt (xuất ra văn bản có dấu câu, viết hoa và nhãn thời gian) mà chỉ tiêu tốn tài nguyên CPU. Theo thử nghiệm nội bộ và độc lập, TinyASR vượt qua Whisper Small trên đa số tập dữ liệu và đặc biệt mạnh ở các ngôn ngữ phi phương Tây (như tiếng Hindi đạt WER 10,4%). Tuy nhiên, mô hình vẫn có hạn chế ở một số tiếng địa phương hiếm và độ chính xác hội thoại nhóm vẫn đứng sau Apple Speech hoặc Whisper Large v3.

---

## Nguồn (1)
- [[2026-12-30_radar_Telegram_releases_TinyASR_a_34|Telegram releases TinyASR, a 34 MB offline speech model]] · [link](https://digestai.news/story/telegram-releases-tinyasr-a-34-mb-offline-speech-model?utm_source=rss) · 📅 Tue, 29 Dec 2026 22:26:25 GMT

## Liên quan
- [[Radar — Mô hình Xử lý Giọng nói và Đa phương thức Thời gian thực]]