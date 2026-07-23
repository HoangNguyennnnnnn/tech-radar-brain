---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# Structured Knowledge Compilation

[[Structured Knowledge Compilation]] là một phương pháp tổ chức tài liệu thành các biểu diễn trung gian phong phú hơn (richer intermediate representations) trước khi truy xuất hoặc tạo sinh bởi [[Large Language Model]]. Mục tiêu là tạo ra một cấu trúc tri thức có tổ chức, dễ truy cập và hiệu quả hơn.

**Các phương pháp tiêu biểu:**
*   **RAPTOR (Sarthi et al. [2024]):** Đệ quy nhóm (recursively clusters) và tóm tắt các đoạn tài liệu thành một cấu trúc cây, cho phép truy xuất thông tin ở nhiều cấp độ trừu tượng khác nhau.
*   **[[GraphRAG]] (Edge et al. [2024]):** Trích xuất các đồ thị thực thể-quan hệ (entity-relation graphs) từ tài liệu và tạo ra các bản tóm tắt cộng đồng (community summaries), hỗ trợ các truy vấn toàn cầu có thể trải rộng nhiều tài liệu.
*   **Tóm tắt phân cấp cổ điển (Classical hierarchical summarization) (Chang et al. [2023]):** Xây dựng các bản tóm tắt từ dưới lên (bottom-up) với độ chi tiết tăng dần.

**Điểm khác biệt của WiCER:**
Các phương pháp [[Structured Knowledge Compilation]] truyền thống thường tạo ra các biên dịch tĩnh (static compilations); một khi cấu trúc (cây, đồ thị, hệ thống phân cấp tóm tắt) được xây dựng, nó sẽ cố định. [[WiCER]] khác biệt ở hai khía cạnh chính:
1.  **Mục tiêu tạo phẩm:** [[WiCER]] nhắm mục tiêu đến một tạo phẩm wiki phẳng (flat wiki artifact) được tối ưu hóa đặc biệt cho việc phục vụ [[KV Cache]], thay vì một chỉ mục truy xuất.
2.  **Cơ chế phản hồi lặp lại:** [[WiCER]] đóng vòng lặp bằng cách đánh giá tạo phẩm đã biên dịch dựa trên các thăm dò chẩn đoán (diagnostic probes) và tinh chỉnh nó một cách lặp lại thông qua [[Fact Pinning]]. Đây là một cơ chế phản hồi vắng mặt trong hầu hết các quy trình biên dịch tĩnh.

**Liên quan:** [[WiCER]], [[GraphRAG]], [[Knowledge Graph]], [[KV Cache]], [[Large Language Model]], [[Retrieval Augmented Generation]].

## Liên quan
- [[Knowledge Integration (AI)]]
- [[Modular RAG]]
- [[Sentence-BERT]]
- [[KV Cache Optimization]]
- [[Wiki Compiler]]
- [[Compilation Gap]]
- [[RepLiQA]]