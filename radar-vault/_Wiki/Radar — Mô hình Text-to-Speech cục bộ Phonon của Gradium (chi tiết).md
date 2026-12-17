---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Mô hình Text-to-Speech cục bộ Phonon của Gradium — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Text-to-Speech cục bộ Phonon của Gradium]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Radar — Mô hình Text-to-Speech cục bộ Phonon của Gradium|Gradium]] chính thức phát hành mã nguồn mở ba mô hình chuyển đổi văn bản thành giọng nói (TTS) tiếng Anh với dung lượng tải xuống cực nhỏ, chỉ từ 11,5 MB (nhỏ hơn 5 lần so với bản 31M phát hành tháng 10). Ba phiên bản bao gồm: Phonon 4.5M (tích hợp 9 giọng nói sẵn trong trọng số), Phonon 6.8M và Phonon 13M. Hai phiên bản lớn hơn cho phép người dùng tùy chỉnh giọng nói từ mô tả văn bản hoặc nhân bản từ một đoạn ghi âm ngắn thông qua Gradium Studio.

Về hiệu năng, thử nghiệm trên các câu khó (chứa số, ngày tháng, tiền tệ, tên riêng) cho thấy Phonon 13M giảm tỷ lệ lỗi từ (WER) xuống 1,83% (so với 2,08% của bản Phonon 31M). Trong bài kiểm tra mù (blind test), 89/152 đánh giá ưu tiên giọng phát ra từ mô hình 13M so với 31M (điểm Elo 1563 so với 1512). Hệ thống hoạt động hoàn toàn cục bộ, đáp ứng nhu cầu tích hợp AI giọng nói trực tiếp vào vi điều khiển, phần cứng tiêu tốn ít năng lượng và trình duyệt web.

---

## Nguồn (1)
- [[2026-12-17_radar_Phonon_gets_smaller_open-sourc|Phonon gets smaller: open-sourcing three Text-to-Speech models from 12 MB to 22 MB]] · [link](https://huggingface.co/blog/phonon-small) · 📅 Tue, 15 Dec 2026 00:00:00 GMT