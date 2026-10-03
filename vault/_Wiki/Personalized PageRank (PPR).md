---
type: concept
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
summary: Phiên bản mở rộng của PageRank dùng để phân phối trọng số xác suất ưu tiên
  trên đồ thị tri thức dựa trên các nút truy vấn ban đầu.
tags:
- type/concept
updated: '2026-10-03'
aliases:
- PPR algorithm
---

# Personalized PageRank (PPR)

> **Type**: Thuật toán đồ thị và tìm kiếm (Graph Algorithm)  
> **Summary**: Thuật toán [[PageRank]] được cá nhân hóa, dùng để phân phối trọng số xác suất ưu tiên trên [[Knowledge Graph|đồ thị tri thức]] dựa trên các nút truy vấn ban đầu.  
> **Aliases**: PPR algorithm, Topic-sensitive [[PageRank]].

Personalized PageRank (PPR) là phiên bản mở rộng của [[PageRank|thuật toán PageRank]] truyền thống, được nghiên cứu và phát triển tiêu biểu qua công trình của T. H. Haveliwala (2002). [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|Thuật toán]] này đóng vai trò then chốt trong việc mô phỏng quá trình tìm kiếm đồ thị hiệu quả của hồi hải mã trong các hệ thống như [[Hippocampus (HippoRAG)|HippoRAG]]. Khi chạy trên một [[Knowledge Graph|đồ thị tri thức]] gồm $|N|$ nút và $|E| + |E'|$ cạnh, thuật toán Personalized PageRank (PPR) giúp phân phối khối lượng xác suất đến các vùng lân cận có liên quan một cách tối ưu hơn so với các baseline đơn giản trên các tập dữ liệu đánh giá đa chặng.

---

## Liên quan
- [[Parahippocampal Regions (HippoRAG)]]
- [[Query Rewriting (RAG)]]
- [[PageRank]]