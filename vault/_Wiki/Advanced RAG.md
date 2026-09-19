---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
summary: Thế hệ thứ hai của RAG tập trung tối ưu hóa quá trình tiền và hậu xử lý để
  cải thiện độ chính xác thông qua các kỹ thuật như Query Rewriting và HyDE.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["RAG thế hệ thứ hai"]
---

# Advanced RAG

**Advanced RAG** là thế hệ thứ hai của [[Retrieval Augmented Generation]], tập trung vào việc tối ưu hóa quá trình [[Information retrieval|truy xuất thông tin]] thông qua các kỹ thuật tiền xử lý (pre-retrieval) và hậu xử lý (post-retrieval). Mục tiêu là cải thiện độ chính xác và liên quan của các tài liệu được truy xuất, từ đó nâng cao chất lượng câu trả lời của [[Large Language Model]] (LLM).

Advanced RAG đã cải thiện đáng kể hiệu suất so với [[Naive RAG]] bằng cách giải quyết các vấn đề về hiểu truy vấn và nhiễu truy xuất, mở đường cho sự phát triển của [[Modular RAG]] và [[Agentic RAG]].

## Các kỹ thuật Pre-retrieval (Tiền truy xuất)
Các kỹ thuật này được áp dụng trước khi thực hiện bước truy xuất chính để cải thiện chất lượng của truy vấn hoặc chuẩn bị dữ liệu:
*   **[[Query Rewriting (RAG)]] (RRR):** Sử dụng một [[Large Language Model]] nhỏ hơn (ví dụ: T5-large) để viết lại truy vấn ban đầu, thường được tối ưu hóa bằng [[Học tăng cường]] (RL).
*   **HyDE:** Tạo ra một tài liệu giả định (hypothetical document) dựa trên truy vấn, sau đó sử dụng embedding của tài liệu giả định này để thực hiện truy xuất.
*   **[[Query Expansion (RAG)]]:** Mở rộng truy vấn ban đầu thành nhiều truy vấn con hoặc các từ khóa liên quan để tăng khả năng tìm thấy các tài liệu phù hợp. Kỹ thuật này có liên quan đến [[Query Decomposition (RAG)]].

## Các kỹ thuật Post-retrieval (Hậu truy xuất)
Các kỹ thuật này được áp dụng sau khi các tài liệu đã được truy xuất nhưng trước khi chúng được đưa vào LLM để tạo sinh:
*   **[[Re-ranking (RAG)]]:** Sắp xếp lại thứ tự các kết quả truy xuất để ưu tiên các tài liệu có liên quan cao nhất. Kỹ thuật này thường sử dụng các mô hình [[Re-ranking]] chuyên biệt.
*   **[[Chunk Compression (RAG)]]:** Loại bỏ các token dư thừa hoặc không cần thiết từ các đoạn văn (chunks) được truy xuất để giảm kích thước ngữ cảnh, ví dụ sử dụng [[LLMLingua]].
*   **[[Small-to-Big Retrieval]]:** Ban đầu truy xuất các chunks nhỏ để xác định sự liên quan, sau đó cung cấp các chunks lớn hơn, đầy đủ ngữ cảnh hơn cho giai đoạn tạo sinh của LLM.

## Liên quan
- [[Semantic Search]]
- [[FLARE]]
- [[Self-RAG]]
- [[Multimodal RAG]]
- [[RAG-RL]]
- [[Corrective RAG]]
- [[Retrieval Augmented Generation]]
- [[Naive RAG]]
- [[Modular RAG]]
- [[Agentic RAG]]

## Tổng quan
Advanced RAG tối ưu hóa quá trình truy hồi bằng cách bổ sung các bước tiền xử lý (pre-processing) và hậu xử lý (post-processing) như viết lại truy vấn (Query Rewriting) và sắp xếp lại kết quả ([[Re-ranking (RAG)]]). Cụ thể, thao tác Query Rewriting trong Advanced RAG sử dụng một mô hình ngôn ngữ nhỏ (như T5-large) kết hợp với [[Học tăng cường]] ([[Học tăng cường]]). Ngoài ra, [[Chunk compression]] sử dụng [[LLMLingua]] để loại bỏ các token dư thừa trong giai đoạn hậu truy hồi.

Liên kết hữu ích: [[Modular RAG]], [[Nén KV Cache]], [[RAG truyền thống]].

---