---
source_count: 3
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|Hermes Agent README (GitHub)]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-07-12_tekniumOpenHermes-25_Datasets_at_Hugging.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-26'
summary: "Thế hệ đầu tiên của Retrieval Augmented Generation với quy trình tuyến tính: lập chỉ mục, truy xuất dựa trên độ tương đồng và tạo câu trả lời bằng LLM."
aliases: ["Vanilla RAG"]
---

# Naive RAG

**Naive RAG** là thế hệ đầu tiên của [[Retrieval Augmented Generation]], đại diện cho nền tảng ban đầu của kiến trúc này.

### Kiến trúc
Quy trình của Naive RAG là tuyến tính và đơn giản:
1. **Index (Chỉ mục)**: Tạo chỉ mục cho kho tài liệu.
2. **Retrieve (Truy xuất)**: Truy xuất các đoạn văn (chunks) liên quan nhất đến truy vấn (query) của người dùng. Việc này thường dựa trên độ tương đồng [[Cosine similarity]] giữa embedding của truy vấn và các chunks.
3. **Generate (Tạo câu trả lời)**: Đưa các chunks được truy xuất ($D_q$) cùng với truy vấn ($q$) vào một [[Large Language Model]] (LLM) để tạo ra câu trả lời ($y$). 
   Công thức khái quát: 
   $$y = \text{LLM}([D_q, q])$$

### Hạn chế
* **Shallow query understanding**: Khả năng hiểu truy vấn còn hạn chế, không xử lý được các truy vấn phức tạp hoặc đa nghĩa.
* **Retrieval noise**: Dễ bị nhiễu bởi các tài liệu không liên quan hoặc kém chất lượng được truy xuất.
* **Rigid pipeline**: Quy trình cố định, thiếu linh hoạt để điều chỉnh hoặc tối ưu hóa các bước.

Sự phát triển từ Naive RAG đã dẫn đến các thế hệ [[Advanced RAG]] và [[Modular RAG]] nhằm khắc phục những hạn chế này.

## Liên quan
- [[NexusFramework]]
- [[GraphRAG]]
- [[Knowledge base]]
- [[Re-ranking (RAG)]]
- [[Agentic RAG Taxonomy]]
- [[RAG truyền thống]]
- [[Corrective RAG]]

## Tổng quan
Naive RAG là mô hình [[Retrieval Augmented Generation]] cơ bản nhất, đi theo một pipeline tuyến tính gồm ba bước: Lập chỉ mục (Index), Truy hồi (Retrieve), và Sinh văn bản (Generate). Trong giai đoạn sinh, mô hình sử dụng công thức $y = \text{LLM}([D_q, q])$, trong đó $D_q$ biểu diễn các phân đoạn top-k (chunks) dựa trên độ đo [[Cosine similarity]].

Xem thêm các biến thể tiên tiến hơn tại [[Advanced RAG]], [[Modular RAG]], và [[Bản đồ — Các biến thể RAG SOTA]].

---