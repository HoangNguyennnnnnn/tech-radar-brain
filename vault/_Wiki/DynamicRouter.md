---
aliases:
- Dynamic Router
- Dynamic Query Router
source_count: 1
sources:
- '[[2026-07-26|2026-07-26]]'
status: draft
summary: Thành phần cốt lõi trong NexusFramework đảm nhiệm chuyển đổi linh hoạt giữa
  GraphRAG và VectorSearch.
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# DynamicRouter

Thành phần cốt lõi trong [[NexusFramework]] đảm nhiệm chuyển đổi linh hoạt giữa [[GraphRAG]] và VectorSearch.

## Phương pháp và Chức năng Cốt lõi
DynamicRouter là thành phần then chốt trong kiến trúc [[NexusFramework]]. Phương pháp hoạt động của DynamicRouter tập trung vào khả năng phân tích đặc trưng truy vấn để chuyển đổi linh hoạt giữa [[GraphRAG]] (truy xuất dựa trên cấu trúc đồ thị) và VectorSearch (truy xuất dựa trên không gian nhúng vector / [[Vector Database]]).

## Bảng So sánh Chế độ Truy xuất Điều phối
| Chế độ Truy xuất | Cơ chế Trích xuất Tri thức | Trường hợp Sử dụng Tối ưu |
| :--- | :--- | :--- |
| **[[GraphRAG]]** | Khai thác mối quan hệ thực thể, cộng đồng ngữ nghĩa và tri thức cấu trúc | Truy vấn [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop), tổng hợp thông tin quan hệ phức tạp |
| **VectorSearch** | Tìm kiếm độ tương đồng ngữ nghĩa trong không gian nhúng vector | Truy vấn ngữ nghĩa ngắn, truy xuất văn bản phẳng trực tiếp |

Nhờ khả năng chuyển đổi linh hoạt này, DynamicRouter giúp [[NexusFramework]] tối ưu hóa đáng kể độ chính xác và hiệu năng truy xuất tri thức trước khi chuyển giao ngữ cảnh cho các ứng dụng như [[Antigravity]].

## Liên quan
- [[Hybrid Retrieval (GraphRAG)]]
- [[NetworkX]]