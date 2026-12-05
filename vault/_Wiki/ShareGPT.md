---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["ShareGPT dataset", "Tập dữ liệu ShareGPT", "ShareGPT corpus"]
summary: "ShareGPT là tập dữ liệu hội thoại thực tế có chuỗi ngữ cảnh dài, sở hữu độ dài đầu vào và đầu ra vượt trội so với Alpaca."
---

# ShareGPT

ShareGPT là tập dữ liệu hội thoại thực tế có đặc trưng chuỗi ngữ cảnh dài, sở hữu độ dài đầu vào và đầu ra trung bình vượt trội so với các tập dữ liệu instruction-tuning truyền thống như Alpaca.

## Thống kê Độ dài Ngữ cảnh và So sánh với Alpaca

Trong các bài đánh giá hiệu năng [[LLM Serving]] và quản lý bộ nhớ [[KV Cache]], tập dữ liệu ShareGPT thể hiện phân bố độ dài ngữ cảnh vượt trội so với tập dữ liệu Alpaca ở cả hai chiều dữ liệu:

- **Độ dài đầu vào trung bình (Average Input Length):** ShareGPT có độ dài đầu vào trung bình dài hơn Alpaca $8.4\times$.
- **Độ dài đầu ra trung bình (Average Output Length):** ShareGPT có độ dài đầu ra trung bình dài hơn Alpaca $5.8\times$.

### Bảng So sánh Tương quan Độ dài Chuỗi

| Chiều dữ liệu ngữ cảnh | Tỷ lệ độ dài trung bình của ShareGPT so với Alpaca |
| :--- | :--- |
| Độ dài đầu vào (Input Length) | $8.4\times$ |
| Độ dài đầu ra (Output Length) | $5.8\times$ |