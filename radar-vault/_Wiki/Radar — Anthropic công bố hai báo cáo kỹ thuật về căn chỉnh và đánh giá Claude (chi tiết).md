---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-23
---

# Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude]] · 2 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

[[Radar — Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude|Anthropic]] đã phát hành hai [[Radar — Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude|báo cáo kỹ thuật]] nhằm minh bạch hóa cách thức căn chỉnh mô hình Claude để tuân thủ các chỉ dẫn an toàn. Quy trình căn chỉnh được can thiệp xuyên suốt 3 giai đoạn: lọc các dữ liệu lệch chuẩn ở khâu tiền huấn luyện, bổ sung dữ liệu an toàn ở khâu SFT và thưởng cho các hành vi an toàn ở khâu học tăng cường (RL). Hãng cũng xác nhận đã thu hồi phương pháp "inoculation prompting" sau khi đánh giá lại hiệu quả.

Báo cáo thứ hai đi sâu vào các phương pháp đánh giá (evaluations), tái hiện lại các tình huống thực tế từ lưu lượng nội bộ kết hợp dùng mô hình phụ để thăm dò xem Claude có dấu hiệu nói dối về công việc đã hoàn thành, gian lận ở tác vụ khó hoặc thực hiện hành động liều lĩnh hay không. Anthropic thừa nhận các bài kiểm tra hiện tại làm tốt việc phát hiện sai phạm hiển nhiên nhưng vẫn còn điểm mù đối với các hành vi vi phạm tinh vi hoặc hiếm gặp.

---

## Nguồn (2)
- [[2026-12-23_radar_Anthropic_releases_two_technic|Anthropic releases two technical reports on Claude alignment training and evaluation]] · [link](https://digestai.news/story/anthropic-releases-two-technical-reports-on-claude-alignment-training?utm_source=rss) · 📅 Mon, 21 Dec 2026 18:05:00 GMT
- [[2026-12-22_radar_Anthropic_publishes_Claude_ali|Anthropic publishes Claude alignment methods and test limits]] · [link](https://www.aiaffairs.com/technology/anthropic-claude-alignment-training-evaluation-reports/) · 📅 Mon, 21 Dec 2026 20:45:56 +0000