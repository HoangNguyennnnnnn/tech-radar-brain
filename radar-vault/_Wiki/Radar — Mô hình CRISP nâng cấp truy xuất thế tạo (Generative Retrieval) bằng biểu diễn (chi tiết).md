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

# Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Các [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy|hệ thống gợi ý]] thế hệ mới ([[Radar — Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn|Generative Retrieval]] - GR) thường nén sản phẩm thành các chuỗi mã token ([[Radar — Mô hình CRISP nâng cấp truy xuất thế tạo (Generative Retrieval) bằng biểu diễn|Semantic IDs]]) rồi dùng LLM để dự đoán. Tuy nhiên cách làm này khiến độ dài chuỗi tăng vọt, làm chậm tốc độ hệ thống. Mô hình CRISP đưa ra cải tiến quan trọng: giữ nguyên biểu diễn chuỗi dạng liên tục (continuous representation) trong quá trình xử lý lịch sử người dùng, và chỉ chuyển đổi sang mã SID ở đầu ra cuối cùng. Sự tách biệt này giúp CRISP đạt độ chính xác gợi ý sản phẩm vượt trội đồng thời tăng tốc độ xử lý lên gấp 4 lần.

---

## Nguồn (1)
- [[2026-12-22_radar_Generative_Recommendation_Is_N|Generative Recommendation Is Not Language Processing: Decoupling Item Sequences from Discrete Tokens in Generative Retrieval]] · [link](https://arxiv.org/abs/2612.29693) · 📅 Mon, 21 Dec 2026 00:00:00 -0500