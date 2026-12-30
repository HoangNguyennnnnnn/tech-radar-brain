---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Telegram", "TinyASR", "Offline ASR", "WebAssembly", "Whisper Small", "INT4"]
updated: 2026-12-30
status: draft
source_count: 1
---

# Telegram ra mắt mô hình nhận dạng giọng nói ngoại tuyến TinyASR

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Telegram phát hành TinyASR, mô hình nhận dạng giọng nói ngoại tuyến nhẹ chỉ từ 30–38 MiB mỗi gói ngôn ngữ, hỗ trợ 75 ngôn ngữ.
- Chạy hoàn toàn trên CPU thông qua WebAssembly và runtime bằng Rust, định dạng INT4, không cần GPU.
- Telegram báo cáo TinyASR đánh bại Whisper Small trên 193/197 tập dữ liệu thử nghiệm chung.
- Đạt tỷ lệ lỗi từ (WER) 9,01% trên tiếng Anh FLEURS (so với 10,93% của Whisper Base) và 10,4% trên tiếng Hindi (so với 26,1% của Apple Speech).
- Mã nguồn phát hành dưới giấy phép Apache 2.0 (riêng crate trên crates.io thuộc GPL-3.0).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Telegram ra mắt mô hình nhận dạng giọng nói ngoại tuyến TinyASR (chi tiết)|Telegram ra mắt mô hình nhận dạng giọng nói ngoại tuyến TinyASR — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_Telegram_releases_TinyASR_a_34|Telegram releases TinyASR, a 34 MB offline speech model]] · [link](https://digestai.news/story/telegram-releases-tinyasr-a-34-mb-offline-speech-model?utm_source=rss) · 📅 Tue, 29 Dec 2026 22:26:25 GMT
