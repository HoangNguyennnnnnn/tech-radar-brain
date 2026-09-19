---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Hướng nghiên cứu sử dụng tổng hợp đa tác nhân để xử lý ngữ cảnh nhiễu trong Retrieval Augmented Generation."
aliases: ["Multi-Agent Synthesis for Noisy Context RAG"]
---

# MASS-RAG

**MASS-RAG** (Multi-Agent Synthesis for Noisy Context RAG) là một hướng nghiên cứu tiên tiến trong [[Retrieval Augmented Generation]] (RAG), được đề xuất vào năm 2026, tập trung vào việc sử dụng tổng hợp đa tác nhân để xử lý ngữ cảnh nhiễu.

## Mục tiêu
*   **Xử lý ngữ cảnh nhiễu**: Cải thiện khả năng của hệ thống RAG trong việc tạo ra câu trả lời chính xác và đáng tin cậy ngay cả khi các tài liệu được truy xuất chứa thông tin không liên quan, mâu thuẫn hoặc chất lượng thấp.
*   **Tổng hợp thông tin hiệu quả**: Sử dụng nhiều [[AI Agent]] để phân tích, đánh giá và tổng hợp thông tin từ các nguồn nhiễu một cách có cấu trúc.
*   **Giảm Hallucination**: Giảm thiểu [[Hallucination (LLM)]] bằng cách đảm bảo rằng thông tin được sử dụng để tạo sinh đã được xác minh và làm sạch bởi các tác nhân.

## Cách thức hoạt động
MASS-RAG tận dụng kiến trúc đa tác nhân (tương tự như [[Agentic RAG]]) để xử lý ngữ cảnh nhiễu. Mỗi tác nhân có một vai trò chuyên biệt:
*   **Tác nhân truy xuất**: Tìm kiếm các tài liệu liên quan.
*   **Tác nhân đánh giá**: Đánh giá chất lượng, độ tin cậy và mức độ liên quan của từng tài liệu hoặc đoạn văn.
*   **Tác nhân xác minh**: Kiểm tra tính nhất quán của thông tin giữa các nguồn khác nhau, phát hiện mâu thuẫn.
*   **Tác nhân tổng hợp**: Tổng hợp thông tin đã được làm sạch và xác minh thành một ngữ cảnh mạch lạc cho [[Large Language Model]] (LLM) tạo sinh.

Bằng cách phân chia nhiệm vụ xử lý ngữ cảnh nhiễu cho nhiều tác nhân chuyên biệt, MASS-RAG có thể đạt được khả năng phục hồi và độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] hơn so với các hệ thống [[RAG truyền thống]] trong các môi trường dữ liệu thực tế thường xuyên có nhiễu.

## Liên quan
- [[A-RAG]]
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]
- [[Agentic RAG Taxonomy]]