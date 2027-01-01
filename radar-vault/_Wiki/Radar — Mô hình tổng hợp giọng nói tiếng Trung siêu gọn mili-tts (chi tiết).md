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

# Mô hình tổng hợp giọng nói tiếng Trung siêu gọn mili-tts — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình tổng hợp giọng nói tiếng Trung siêu gọn mili-tts]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Dự án mili-tts giới thiệu giải pháp tổng hợp giọng nói (TTS) tiếng Phổ Thông (Mandarin) kích thước siêu nhỏ nhưng đạt chất lượng đầu ra âm thanh 24 kHz. Toàn bộ mã nguồn chạy được xây dựng bằng ngôn ngữ Rust và tận dụng định dạng nén GGUF, hỗ trợ thực thi trực tiếp trên thiết bị cá nhân hoặc nhúng vào trang web mà không phụ thuộc vào Python runtime lúc suy luận.

Bộ trọng số công bố trên Hugging Face gồm 3 giọng nói chất lượng cao với dung lượng chỉ 5,1 MB cho mỗi mô hình giọng (bản nén Q8_0). Mô hình phụ trách đọc từ đa âm và ngắt câu (mili-yomi-zh) chỉ chiếm 2,0 MB. Với giấy phép Apache-2.0 hoàn toàn tự do, mili-tts cho phép các nhà phát triển tích hợp thẳng vào sản phẩm thương mại hoặc sử dụng checkpoint gốc chứa 165 giọng nói để tự huấn luyện giọng đọc riêng.

---

## Nguồn (1)
- [[2026-12-30_radar_kevinzhowmili-tts|kevinzhow/mili-tts]] · [link](https://github.com/kevinzhow/mili-tts) · 📅 2026-12-28T07:32:55Z

## Liên quan
- [[Radar — Mô hình Xử lý Giọng nói và Đa phương thức Thời gian thực]]