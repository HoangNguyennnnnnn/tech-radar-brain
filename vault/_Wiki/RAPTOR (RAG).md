---
source_count: 2
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
summary: Phương pháp xây dựng bản tóm tắt phân cấp theo cấu trúc cây để cải thiện
  hiệu suất truy xuất và giảm nhiễu cho Retrieval Augmented Generation.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Recursive Abstractive Processing for Tree-Organized Retrieval"]
---

# RAPTOR (RAG)

**RAPTOR (RAG)** (Recursive Abstractive Processing for Tree-Organized Retrieval) là một phương pháp xây dựng các bản tóm tắt phân cấp (hierarchical summaries) để cải thiện [[Retrieval Augmented Generation|RAG]]. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một trong những phương pháp biên dịch tri thức liên quan.

### Đặc điểm chính
*   **Tóm tắt phân cấp:** RAPTOR (RAG) xây dựng các bản tóm tắt theo cấu trúc cây, cho phép tổ chức thông tin ở nhiều cấp độ trừu tượng khác nhau. Điều này giúp hệ thống [[Information retrieval|truy xuất thông tin]] ở mức độ chi tiết phù hợp với truy vấn.
*   **Xử lý trừu tượng đệ quy:** Quá trình này có thể liên quan đến việc tóm tắt các đoạn văn bản nhỏ hơn thành các bản tóm tắt lớn hơn, sau đó tóm tắt các bản tóm tắt đó, tạo ra một cấu trúc phân cấp.
*   **Cải thiện [[Retrieval Augmented Generation|RAG]]:** Bằng cách cung cấp một cấu trúc tri thức được tổ chức tốt hơn, RAPTOR (RAG) nhằm mục đích giảm "retrieval noise" (nhiễu truy xuất) và cải thiện chất lượng của các tài liệu được truy xuất, từ đó nâng cao hiệu suất của [[Retrieval Augmented Generation|RAG]].

### Liên quan đến [[Streaming Knowledge Compilation]]
RAPTOR (RAG) được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Biên dịch tri thức:** Giống như [[Online WiCER]], RAPTOR (RAG) là một phương pháp biên dịch tri thức. Tuy nhiên, RAPTOR (RAG) tập trung vào việc xây dựng các bản tóm tắt phân cấp, trong khi [[Online WiCER]] tập trung vào việc quản lý tri thức trong môi trường streaming và chủ động ghim thông tin quan trọng vào [[KV Cache]].
*   **Giả định corpus tĩnh:** Các phương pháp như RAPTOR (RAG), [[GraphRAG]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống đều giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục.

RAPTOR (RAG) đại diện cho một hướng nghiên cứu trong việc cấu trúc hóa tri thức để tối ưu hóa việc truy xuất và tạo sinh của [[Large Language Model|LLM]], nhưng nó không trực tiếp giải quyết thách thức của các corpus thông tin động mà [[Streaming Knowledge Compilation]] nhắm đến.

## Liên quan
- [[Hippocampus (HippoRAG)]]