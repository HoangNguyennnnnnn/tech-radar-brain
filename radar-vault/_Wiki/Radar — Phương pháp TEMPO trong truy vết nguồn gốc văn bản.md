---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["TEMPO", "Span-to-Span Attribution", "Black-box Attribution", "Probabilistic Mask Optimization", "Hallucination Auditing"]
updated: 2026-12-15
status: draft
source_count: 1
---

# Phương pháp TEMPO trong truy vết nguồn gốc văn bản

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- TEMPO là phương pháp hộp đen (black-box) giúp truy xuất nguồn gốc một đoạn văn bản phát sinh (target span) về đoạn văn bản gốc (source span) ở xa phía trước.
- Tối ưu hóa một mặt nạ xác suất (probabilistic mask) trên các đơn vị nguồn dựa trên khả năng xuất hiện của mục tiêu dưới các can thiệp giải mã.
- Cố định số lượng đường chuyền tiến (forward passes) bất kể độ dài đầu vào hay khoảng cách giữa nguồn và mục tiêu.
- Đạt chỉ số AUC xóa (deletion AUC) cao nhất trên 4 nhóm bài toán gồm truy xuất, suy luận đa bước, toán học và câu hỏi phản thực tế.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp TEMPO trong truy vết nguồn gốc văn bản (chi tiết)|Phương pháp TEMPO trong truy vết nguồn gốc văn bản — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Text-Enhanced_Mask_Probability|Text-Enhanced Mask Probability Optimization for Long-Horizon Span-to-Span Attribution]] · [link](https://arxiv.org/abs/2612.17469) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
