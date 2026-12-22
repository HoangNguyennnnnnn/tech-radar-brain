---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["CRISP", "Generative Retrieval", "Semantic IDs", "Continuous Representations", "Sequence Modeling", "RecIF-Bench"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- CRISP giải quyết hạn chế của hệ thống Truy xuất Thế tạo (GR) cũ vốn phải nén mục thành Semantic IDs (SIDs) rời rạc làm tốn chi phí tính toán $O(N^2L^2)$.
- Tách rời quá trình mô hình hóa chuỗi mục khỏi việc sinh mã SID rời rạc thông qua cơ chế chú ý cô lập đoạn (span-isolated attention) và con trỏ lịch sử phân cấp (HHP).
- Giữ nguyên khả năng truy xuất thế tạo không cần tìm kiếm hàng xóm gần nhất (ANN-free) đồng thời tận dụng khả năng học trong ngữ cảnh (in-context learning).
- Đạt hiệu suất vượt trội SOTA: tăng trung bình +33.8% Recall@32 trên RecIF-Bench và +9.6% HR@10 trên Amazon.
- Tăng tốc độ suy luận hơn 4 lần so với các khung truy xuất thế tạo truyền thống.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn (chi tiết)|Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Generative_Recommendation_Is_N|Generative Recommendation Is Not Language Processing: Decoupling Item Sequences from Discrete Tokens in Generative Retrieval]] · [link](https://arxiv.org/abs/2612.29693) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
