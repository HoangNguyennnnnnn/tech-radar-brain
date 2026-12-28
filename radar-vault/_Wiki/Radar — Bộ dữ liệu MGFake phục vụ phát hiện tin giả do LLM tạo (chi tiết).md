---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-27
---

# Bộ dữ liệu MGFake phục vụ phát hiện tin giả do LLM tạo — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ dữ liệu MGFake phục vụ phát hiện tin giả do LLM tạo]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Hầu hết các công cụ phát hiện tin giả do AI tạo hiện nay chỉ được huấn luyện trên dữ liệu từ một mô hình duy nhất và bài báo thường chứa các câu từ thừa nhận câu chuyện là bịa đặt. Bộ dữ liệu [[Radar — Bộ dữ liệu MGFake phục vụ phát hiện tin giả do LLM tạo|MGFake]] ([[Radar — Bộ dữ liệu MGFake phục vụ phát hiện tin giả do LLM tạo|Multi-Generator]] Fake News Corpus) khắc phục nhược điểm này bằng cách thu thập phản hồi từ 12 LLM khác nhau trên cùng một bộ câu lệnh thuộc 5 lĩnh vực.

Các nhà nghiên cứu đã tiến hành lọc bỏ các tuyên bố "tự thú" của AI một cách tối thiểu và có ghi vết, giữ nguyên 87% nội dung cốt lõi của bài viết. Kết quả benchmark 5 bộ phát hiện tin giả cho thấy khả năng phân biệt giữa tin thật/tin giả và văn bản do AI/người viết đạt hiệu suất cao, tạo tiền đề cho việc xây dựng các bộ lọc tin giả đa mô hình trong tương lai.

---

## Nguồn (1)
- [[2026-12-23_radar_MGFake_A_Multi-Generator_Corpu|MGFake: A Multi-Generator Corpus of AI-Written Fake News Across Multiple Domains]] · [link](https://arxiv.org/abs/2612.32198) · 📅 Tue, 22 Dec 2026 00:00:00 -0500