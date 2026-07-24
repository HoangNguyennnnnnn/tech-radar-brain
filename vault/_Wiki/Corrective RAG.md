---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Corrective RAG (CRAG)

**Corrective RAG** thêm một lớp **đánh giá chất lượng** sau khi retrieve:
- Relevance score **cao** → dùng trực tiếp.
- Relevance score **thấp** → tinh chỉnh query và tìm kiếm thêm từ web.
- **Mơ hồ** → kết hợp cả hai nguồn.

Đặc biệt hữu ích khi [[Knowledge base|knowledge base]] nội bộ không đủ phủ.

Liên quan: [[Self-RAG]], [[FLARE]], [[Agentic RAG]].

## Nguồn
- arXiv 2501.09136

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136>

## Liên quan
- [[RAG Research Links Collection]]
- [[Retrieval-Augmented Generation]]
- [[Multimodal RAG]]
- [[GraphRAG-Bench]]
- [[Naive RAG]]
- [[RAG-RL]]
- [[Advanced RAG]]
- [[Knowledge Graph]]
- [[Microsoft GraphRAG]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Query Decomposition (RAG)]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Re-ranking (RAG)]]
- [[Query Expansion (RAG)]]
- [[Query Rewriting (RAG)]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[Modular RAG]]


Corrective RAG (CRAG) là một biến thể của [[Retrieval Augmented Generation]] (RAG) tập trung vào việc đánh giá chất lượng của các tài liệu được truy xuất và điều chỉnh chiến lược truy xuất dựa trên đánh giá đó.

**Mục tiêu:**
*   **Đánh giá chất lượng truy xuất:** Tự động đánh giá mức độ hữu ích và liên quan của các đoạn văn (chunks) được truy xuất.
*   **Điều chỉnh chiến lược:** Thay đổi cách hệ thống xử lý thông tin dựa trên chất lượng của kết quả truy xuất.
*   **Cải thiện độ tin cậy:** Đảm bảo rằng [[Large Language Model]] (LLM) chỉ sử dụng thông tin chất lượng cao để tạo sinh câu trả lời.

**Cách thức hoạt động:**
Corrective RAG hoạt động theo một quy trình có điều kiện sau khi truy xuất ban đầu:
1.  **Truy xuất ban đầu:** Hệ thống thực hiện truy xuất các đoạn văn liên quan đến truy vấn.
2.  **Đánh giá chất lượng:** Một module đánh giá sẽ gán một "score" (điểm số) cho chất lượng của các đoạn văn được truy xuất. Điểm số này có thể dựa trên độ liên quan, độ tin cậy, hoặc tính đầy đủ của thông tin.
3.  **Điều chỉnh chiến lược dựa trên điểm số:**
    *   **Điểm cao:** Nếu điểm số cao, các đoạn văn được coi là chất lượng tốt và được sử dụng trực tiếp bởi LLM để tạo sinh câu trả lời.
    *   **Điểm thấp:** Nếu điểm số thấp, hệ thống nhận thấy thông tin truy xuất không đủ tốt. Nó có thể kích hoạt một chiến lược thay thế, ví dụ như tìm kiếm thông tin trên web (web search) để bổ sung hoặc thay thế các nguồn ban đầu.
    *   **Điểm mơ hồ:** Nếu điểm số nằm trong vùng "mơ hồ" (không quá cao cũng không quá thấp), hệ thống có thể quyết định kết hợp thông tin từ nhiều nguồn hoặc sử dụng các kỹ thuật khác để làm rõ.

**Ưu điểm:**
*   **Khả năng thích ứng:** Hệ thống có thể thích nghi với các tình huống truy xuất khác nhau, từ thông tin rõ ràng đến thông tin khó tìm.
*   **Giảm Hallucination:** Bằng cách loại bỏ hoặc bổ sung thông tin kém chất lượng, CRAG giúp giảm [[Hallucination (LLM)]].
*   **Tăng cường độ tin cậy:** Đảm bảo rằng LLM luôn có được thông tin tốt nhất có thể.

Corrective RAG là một ví dụ về [[Modular RAG]] với mẫu luồng [[Modular RAG Flow Patterns#Conditional (Có điều kiện)]], nơi luồng thực thi phụ thuộc vào kết quả đánh giá chất lượng.


- **Type:** Automation / Process
- **Summary:** Quy trình tự động hóa hàng đêm giúp tổng hợp các nguồn tài liệu thô thành [[Knowledge base|cơ sở tri thức]] vĩnh viễn.
- **Aliases:** [[CLAUDE]] Routine, [[Claude Code]] Routines, Nightly Routine


- Type: RAG Verification Mechanism
- Aliases: Corrective RAG, CRAG