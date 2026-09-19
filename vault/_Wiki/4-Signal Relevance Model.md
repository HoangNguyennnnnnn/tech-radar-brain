---
type: concept
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr|2026-06-20 GitHub - nashsullm
  wiki LLM Wiki is a cr]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Mô hình thuật toán sử dụng 4 loại tín hiệu để đánh giá độ liên quan và xếp
  hạng các trang trong Knowledge Graph của LLM Wiki.
aliases: ["4-Signal Relevance Model và Phân tích Đồ thị Tri thức", "Mô hình liên quan 4 tín hiệu"]
---

# 4-Signal Relevance Model

Mô hình tính toán độ liên quan dựa trên 4 loại tín hiệu để xây dựng và xếp hạng [[Knowledge Graph]] trong LLM Wiki.

## Liên quan
- [[LLM Wiki Graph & Search Signals]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[Wiki Index]]
- [[Louvain Community Detection]]

## Cập nhật [2026-09-18]

Mô hình tính toán độ liên quan 4 tín hiệu và thuật toán phân cụm Louvain dùng trong LLM Wiki để quản lý cấu trúc mạng lưới tri thức.

## Mô hình Liên quan 4 Tín hiệu
4-Signal Relevance Model là cơ chế cốt lõi trong hệ thống quản lý tri thức của [[LLM Wiki App (nashsu)]] nhằm đánh giá mức độ liên kết và tương quan giữa các trang wiki dựa trên cấu trúc đồ thị ([[Knowledge Graph]]) 4. Mô hình này phân bổ các trọng số cụ thể cho từng loại liên kết như sau:

| Tín hiệu liên kết | Mô tả đặc trưng | Trọng số áp dụng |
| :--- | :--- | :--- |
| **Direct Wikilinks** | Các trang được kết nối trực tiếp qua liên kết wiki (wikilinks) | $3.0$ 22 |
| **Source Overlap** | Các trang chia sẻ chung cùng một tài liệu nguồn ban đầu ([[Raw sources]]) | $4.0$ 23 |
| **Adamic-Adar Metric** | Các trang có chung các node láng giềng dựa trên chỉ số Adamic-Adar | $1.5$ 24 |
| **Type Affinity** | Điểm thưởng bổ sung cho các trang thuộc cùng một loại phân loại | $1.0$ (bonus) 25 |

## Phát hiện Cụm Tri thức và Phân tích Cấu trúc Đồ thị
Để tự động khám phá các cụm tri thức ([[Knowledge clusters]]) từ cấu trúc topology của mạng lưới, ứng dụng sử dụng thuật toán [[Louvain Community Detection]] kết hợp với việc tính toán điểm số gắn kết ([[Cohesion scoring]]) 5, 28. Giao diện trực quan hóa sử dụng bảng màu gồm 12 màu (12-color palette) nhằm tạo ra sự phân tách rõ ràng giữa các cụm tri thức được phát hiện 30.

Hệ thống định nghĩa và giám sát các cấu trúc đồ thị đặc biệt thông qua các tiêu chí sau:
- **Trang cô lập (Isolated pages):** Các trang được xác định khi có bậc đồ thị (graph degree) bằng 1 hoặc nhỏ hơn 31.
- **Cộng đồng thưa thớt ([[Sparse communities]]):** Khu vực tri thức chứa ít nhất 3 trang nhưng có điểm số gắn kết dưới $0.15$ 32.
- **Node cầu nối (Bridge nodes):** Các trang nút thắt cổ chai quan trọng có nhiệm vụ kết nối từ 3 cụm tri thức trở lên 33.
- **Cảnh báo độ gắn kết:** Các cụm tri thức có điểm số gắn kết thấp hơn $0.15$ sẽ bị gắn cờ cảnh báo để người dùng tinh chỉnh 29.

## Liên quan
- [[Neo4j, Inc]]
- [[LLM Wiki API & Local Server]]
- [[LLM Wiki Compiler]]
- [[LLM Wiki Graph & Search Signals]]