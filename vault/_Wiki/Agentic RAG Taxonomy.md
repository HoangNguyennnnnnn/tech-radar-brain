---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
summary: Hệ thống phân loại các mô hình triển khai Agentic RAG, bao gồm Single-Agent
  Router, Multi-Agent và các cấu trúc phân cấp (Hierarchical).
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Phân loại Agentic RAG"]
---

# Agentic RAG Taxonomy

[[Agentic RAG]] là một biến thể tiên tiến của [[Retrieval Augmented Generation]] tích hợp các [[AI Agent]] tự chủ vào quy trình. Để hiểu rõ hơn về các cách thức triển khai [[Agentic RAG]], một phân loại (taxonomy) đã được đề xuất, bao gồm các loại hình chính:

1.  **Single-Agent Router (Bộ định tuyến tác nhân đơn):**
    *   **Mô tả:** Một tác nhân duy nhất đóng vai trò là bộ điều phối chính, quyết định khi nào và làm thế nào để [[Information retrieval|truy xuất thông tin]], hoặc chọn công cụ/module RAG phù hợp.
    *   **Chức năng:** Hướng dẫn luồng RAG, có thể thực hiện [[Query Rewriting (RAG)]] hoặc [[Re-ranking (RAG)]].

2.  **Multi-Agent (Đa tác nhân):**
    *   **Mô tả:** Nhiều tác nhân hoạt động độc lập hoặc phối hợp với nhau để thực hiện các nhiệm vụ khác nhau trong quy trình RAG.
    *   **Chức năng:** Mỗi tác nhân có thể chuyên trách một phần của quy trình, ví dụ: một tác nhân cho truy xuất, một tác nhân cho tóm tắt, một tác nhân cho đánh giá.

3.  **Hierarchical (Phân cấp):**
    *   **Mô tả:** Các tác nhân được tổ chức theo một cấu trúc phân cấp, với các tác nhân cấp cao hơn giám sát và giao nhiệm vụ cho các tác nhân cấp thấp hơn.
    *   **Chức năng:** Tác nhân cấp cao có thể lập kế hoạch tổng thể, trong khi tác nhân cấp thấp thực hiện các bước chi tiết như truy xuất hoặc xử lý dữ liệu. [[A-RAG]] là một ví dụ về kiến trúc phân cấp.

4.  **Corrective Agentic (Tác nhân điều chỉnh):**
    *   **Mô tả:** Các tác nhân được thiết kế để đánh giá chất lượng của kết quả RAG và thực hiện các hành động điều chỉnh khi cần thiết.
    *   **Chức năng:** Tương tự như [[Corrective RAG]], nhưng với khả năng tự chủ và linh hoạt hơn của tác nhân để quyết định chiến lược điều chỉnh (ví dụ: truy xuất lại, tìm kiếm web, kết hợp thông tin).

5.  **Graph-Based Agentic (Tác nhân dựa trên đồ thị):**
    *   **Mô tả:** Các tác nhân tương tác với [[Knowledge Graph]] để truy xuất, suy luận và cập nhật thông tin.
    *   **Chức năng:** Tận dụng cấu trúc đồ thị để thực hiện [[Multi-hop Question Answering (QA)]] hoặc khám phá các mối quan hệ phức tạp. Có thể kết hợp với [[GraphRAG]].

Ngoài ra, [[Agentic RAG]] còn được đặc trưng bởi bốn design patterns (mẫu thiết kế) chính: Reflection, Planning, Tool Use, và Multi-Agent Collaboration.

## Liên quan
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[Naive RAG]]
- [[Các thế hệ phát triển RAG (SOTA)]]
- [[AutoGPT]]
- [[A-MEM (Agentic Memory)]]
- [[Self-RAG]]
- [[Modular RAG]]
- [[Query Decomposition (RAG)]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Modular RAG Flow Patterns]]
- [[Bản đồ — Các biến thể RAG SOTA]]