---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Định kiến vị trí khiến các LLM đánh giá trở nên không tin cậy trong các bài kiểm tra trắc nghiệm hoặc xếp hạng. Nghiên cứu phát hiện ra rằng việc chỉ áp dụng attention mask không đủ giải quyết vấn đề trên các kiến trúc hiện đại có các lớp tính toán tuần hoàn như GDN. Mô hình Rev khắc phục triệt để bằng cách cô lập trạng thái nội tại của GDN cho từng phương án trả lời trong cây tiền tố, giúp mô hình đưa ra đánh giá khách quan tuyệt đối bất kể đáp án nằm ở vị trí A, B, C hay D.

---

## Nguồn (1)
- [[2026-12-15_radar_Removing_Position_Bias_in_Deci|Removing Position Bias in Decision Models]] · [link](https://arxiv.org/abs/2612.17970) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
