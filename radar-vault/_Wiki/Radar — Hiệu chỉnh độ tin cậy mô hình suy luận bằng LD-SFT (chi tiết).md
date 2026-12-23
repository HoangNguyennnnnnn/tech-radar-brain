---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-23'
---

# Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Các mô hình suy luận hiện nay thường mắc lỗi "tự tin vô căn cứ" – đưa ra lời giải sai nhưng với thái độ rất khẳng định. Việc huấn luyện AI tự suy nghĩ về độ không chắc chắn của mình bằng văn bản tốn rất nhiều tài nguyên. [[Radar — Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT|LD-SFT]] chứng minh rằng xác suất nội tại của các token đầu ra chính là "máy phát hiện nói dối" tốt nhất. Bằng cách tinh chỉnh nhẹ trên các logits này, mô hình học được cách đưa ra điểm độ tin cậy chính xác tuyệt đối mà không làm ảnh hưởng đến khả năng giải toán hay suy luận logic vốn có.

---

## Nguồn (1)
- [[2026-12-15_radar_Logits_Dont_Lie_Simple_Supervi|Logits Don't Lie: Simple Supervision Rapidly Calibrates Reasoning Models]] · [link](https://arxiv.org/abs/2612.18000) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM]]