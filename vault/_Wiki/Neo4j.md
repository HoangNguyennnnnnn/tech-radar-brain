---
source_count: 2
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- 00_Inbox\Neo4j.md
status: draft
summary: Cơ sở dữ liệu đồ thị (Graph database) sử dụng ngôn ngữ Cypher, tối ưu cho
  việc lưu trữ và truy vấn các mối quan hệ phức tạp trong Knowledge Graph.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Neo4j

Neo4j là một [[Graph database|Cơ sở dữ liệu Đồ thị]] ([[Graph database]]) hàng đầu, được thiết kế để lưu trữ, quản lý và truy vấn dữ liệu dưới dạng đồ thị. Dữ liệu trong Neo4j được biểu diễn dưới dạng các Thực thể (Nodes) và Mối quan hệ (Edges) giữa chúng, cho phép mô hình hóa các mối liên kết phức tạp một cách tự nhiên và hiệu quả.

**Đặc điểm nổi bật:**
*   **Ngôn ngữ truy vấn Cypher**: Một ngôn ngữ khai báo trực quan, được tối ưu hóa cho việc duyệt và phân tích đồ thị.
*   **Hiệu suất cao**: Đặc biệt trong việc xử lý các truy vấn liên quan đến mối quan hệ và đường dẫn trong đồ thị.
*   **Khả năng mở rộng**: Hỗ trợ các ứng dụng từ quy mô nhỏ đến lớn.

**Ứng dụng trong AI:**
*   **[[Knowledge Graph]]**: Neo4j là lựa chọn phổ biến để xây dựng và lưu trữ [[Đồ thị tri thức]], cung cấp nền tảng cho các hệ thống [[AI Agent]] và [[Công nghệ Tạo sinh]].
*   **[[GraphRAG]]**: Trong kiến trúc [[GraphRAG]], Neo4j được đề xuất là một trong những công nghệ khuyên dùng để lưu trữ [[Đồ thị tri thức]]. Nó hỗ trợ các bước như [[Community Detection (GraphRAG)]] và [[Hybrid Retrieval (GraphRAG)]] bằng cách cung cấp khả năng truy vấn đồ thị mạnh mẽ.
*   **Phát hiện gian lận**: Phân tích các mối quan hệ phức tạp để nhận diện các mẫu gian lận.
*   **Hệ thống khuyến nghị**: Xây dựng các mạng lưới sở thích và mối quan hệ giữa người dùng và sản phẩm.

Neo4j là một công cụ mạnh mẽ cho bất kỳ ứng dụng nào cần quản lý và phân tích các mối quan hệ dữ liệu phức tạp.

## Liên quan
- [[Neo4j, Inc]]
- [[Graph database]]
- [[Traditional Database]]
- [[Vector Database]]
- [[Knowledge base]]
- [[FalkorDB]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Neo4j là hệ quản trị cơ sở dữ liệu đồ thị (graph DBMS) hàng đầu, sử dụng mô hình property graph. Ngôn ngữ truy vấn: Cypher. ACID compliant. Lưu trữ native graph (index-free adjacency). Use cases: fraud detection, recommendation engines, knowledge graphs, network analysis. Được dùng phổ biến với [[GraphRAG]] và [[LangChain]].