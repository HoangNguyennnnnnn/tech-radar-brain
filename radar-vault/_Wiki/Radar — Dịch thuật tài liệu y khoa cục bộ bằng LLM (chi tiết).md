---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-22'
---

# Dịch thuật tài liệu y khoa cục bộ bằng LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dịch thuật tài liệu y khoa cục bộ bằng LLM]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Nghiên cứu đánh giá khả năng dịch thuật tài liệu bài giảng [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] từ tiếng Nhật sang tiếng Anh thông qua quy trình xử lý cục bộ (On-premises), giải quyết lo ngại rò rỉ dữ liệu riêng tư khi gửi tài liệu lên các dịch vụ đám mây. Thử nghiệm tiến hành trên 6 bộ slide bài giảng y tế (298 slide) so sánh giữa quy trình nội bộ (kết hợp LLM cục bộ, từ điển thuật ngữ chuyên ngành và công cụ sửa lỗi trình bày rule-based), dịch vụ đám mây DeepL, GPT, Gemini và bản dịch thủ công của con người.

Kết quả đánh giá mù (blinded test) cho thấy quy trình cục bộ đạt điểm số cao nhất về độ chính xác nội dung (Adequacy: 4,89/5) và độ mượt mà (Fluency: 4,72/5), vượt qua DeepL (4,70 và 4,63). Chỉ số F1 về độ chính xác thuật ngữ chuyên ngành đạt 0,81 (so với 0,70 của DeepL và 0,72 của con người). Về khối lượng công việc hậu biên tập (post-editing), người kiểm duyệt chỉ phải sửa 1/40 đoạn do hệ thống cục bộ dịch. Hạn chế duy nhất nằm ở khâu trình bày: tỷ lệ lỗi bố cục của hệ thống cục bộ tuy tốt hơn DeepL 14,6% nhưng vẫn phát sinh chữ nhỏ trên 18/120 slide và kém hơn khả năng căn chỉnh của GPT.

---

## Nguồn (1)
- [[2026-12-17_radar_On-premises_machine_translatio|On-premises machine translation of Japanese medical lecture slides into English: a blinded comparison with cloud-based services and human translation]] · [link](https://arxiv.org/abs/2612.23587) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế của LLM trong dịch thuật tin nhắn cảnh báo khẩn cấp]]