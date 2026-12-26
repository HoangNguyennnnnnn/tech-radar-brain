---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Trong các hệ thống RAG giải quyết câu hỏi phức tạp cần suy luận qua nhiều bước, các bộ truy xuất truyền thống thường đánh giá từng đoạn văn độc lập. Điều này khiến các đoạn văn giữ vai trò "cầu nối" ngữ cảnh bị loại khỏi top-k vì chúng không chứa các từ khóa có trong câu hỏi ban đầu. [[Radar — Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG|KNIT]] giải quyết triệt để bằng cách tạo một mạng lưới liên kết thực thể giữa các đoạn văn. Nhờ đó, [[Radar — Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG|KNIT]] gom được toàn bộ các mắt xích thông tin liên quan thành một chuỗi bằng chứng hoàn chỉnh, giúp mô hình đọc (reader) trả lời chính xác hơn hẳn.

---

## Nguồn (1)
- [[2026-12-22_radar_KNIT_Recovering_the_Passage_Th|KNIT: Recovering the Passage That Top-k Truncation Cuts]] · [link](https://arxiv.org/abs/2612.30020) · 📅 Mon, 21 Dec 2026 00:00:00 -0500