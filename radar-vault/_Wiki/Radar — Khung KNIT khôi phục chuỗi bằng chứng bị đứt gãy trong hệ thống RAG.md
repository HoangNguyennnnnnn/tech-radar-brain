---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- KNIT
- Retrieval-Augmented Generation
- RAG
- Evidence Chain
- Top-k Selection
- Multi-hop QA
updated: '2026-12-22'
status: draft
source_count: 1
---

# Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- KNIT là lớp xử lý không cần huấn luyện (training-free) giúp chọn tập hợp top-k đoạn văn mang tính liên kết chuỗi cho các câu hỏi đa bước (multi-hop).
- Khắc phục điểm yếu của top-k truyền thống: thường bỏ sót đoạn văn chứa "thực thể cầu nối" (bridge entity) do đoạn đó không chứa từ khóa trùng với câu hỏi.
- Bổ sung các liên kết giữa các đoạn văn có chung thực thể dựa trên đồ thị tri thức trích xuất một lần từ tập dữ liệu.
- Bước đồ thị chọn ra 2k đoạn văn liên kết, sau đó dùng 1 lượt gọi LLM để tinh lọc lại đúng k đoạn văn hoàn chỉnh nhất.
- Nâng cao tỷ lệ hoàn thành chuỗi bằng chứng trên toàn bộ 25 cặp đường ống-tập dữ liệu thử nghiệm (tăng từ 10.6 đến 13.7 điểm trên Wikipedia).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG (chi tiết)|Khung KNIT khôi phục chuỗi bằng chứng bị đứt gãy trong hệ thống RAG — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_KNIT_Recovering_the_Passage_Th|KNIT: Recovering the Passage That Top-k Truncation Cuts]] · [link](https://arxiv.org/abs/2612.30020) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lập trình máy dệt công nghiệp với bộ dữ liệu KnitDraft]]