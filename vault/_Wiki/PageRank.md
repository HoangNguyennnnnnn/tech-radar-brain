---
type: concept
source_count: 2
sources:
- PageRank
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Thuật toán đánh giá tầm quan trọng của trang web dựa trên cấu trúc liên kết
  đồ thị, được sử dụng để tối ưu hóa truy hồi thông tin.
aliases:
- PR
- Thuật toán PageRank
---

# PageRank

[[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|Thuật toán]] đánh giá độ quan trọng của trang web dựa trên cấu trúc liên kết đồ thị.

## Tổng quan và Nguồn gốc

PageRank là một thuật toán cốt lõi được sử dụng bởi Google Search nhằm xếp hạng các trang web trong kết quả tìm kiếm. Tên gọi của thuật toán này bắt nguồn từ cả hai ý nghĩa: thuật ngữ "web page" (trang web) và nhà đồng sáng lập Google — Larry Page. Bản chất của PageRank hoạt động dựa trên phương pháp đếm số lượng và chất lượng các [[Knowledge Graph|đường dẫn liên kết (links)]] trỏ đến một trang, từ đó đưa ra ước tính sơ bộ về tầm quan trọng của trang web đó. 

## Giả định cơ bản và Cơ chế hoạt động

Nền tảng triết lý và giả định cơ bản của PageRank là những trang web quan trọng hơn thường có xu hướng nhận được nhiều liên kết hơn từ các trang web khác trên không gian mạng. Quá trình tính toán này có thể được tích hợp vào các hệ thống tìm kiếm hiện đại, [[Thuật toán — Graph Boost (PPR)|Thuật toán — Graph Boost (PPR)]], [[Personalized PageRank (PPR)]], cũng như các mô hình [[Knowledge Graph|đồ thị tri thức]] như [[GraphRAG]] hoặc [[Microsoft GraphRAG]] nhằm tối ưu hóa hiệu suất truy hồi thông tin.