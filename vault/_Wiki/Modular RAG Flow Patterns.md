---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-26'
summary: "Các mẫu luồng điều phối tương tác giữa các module trong kiến trúc Modular RAG, bao gồm các dạng tuyến tính, có điều kiện và phân nhánh."
aliases: ["Modular RAG Patterns"]
---

# Modular RAG Flow Patterns

[[Modular RAG]] được xây dựng trên kiến trúc linh hoạt, cho phép kết hợp các module như các khối LEGO. Để quản lý sự tương tác và luồng dữ liệu giữa các module này, có sáu flow pattern (mẫu luồng) chính được xác định:

1.  **Linear (Tuyến tính):**
    *   **Mô tả:** Các module được thực thi theo một trình tự cố định, từng bước một.
    *   **Ví dụ:** Index → Retrieve → [[Thuật toán — Reranker (Cross-Encoder)|Re-rank]] → Generate. Đây là luồng cơ bản nhất, tương tự như [[Naive RAG]] nhưng với khả năng tùy chỉnh các module ở mỗi bước.

2.  **Conditional (Có điều kiện):**
    *   **Mô tả:** Luồng thực thi phụ thuộc vào một điều kiện hoặc kết quả của một module trước đó.
    *   **Ví dụ:** Nếu kết quả truy xuất có độ tin cậy cao, chuyển thẳng đến Generate; nếu độ tin cậy thấp, kích hoạt [[Query Rewriting (RAG)]] hoặc [[Corrective RAG]].

3.  **Branching (Phân nhánh):**
    *   **Mô tả:** Luồng có thể phân chia thành nhiều nhánh thực thi song song hoặc lựa chọn một trong số các nhánh dựa trên một tiêu chí.
    *   **Ví dụ:** Truy vấn có thể được xử lý đồng thời bởi một bộ truy xuất văn bản và một bộ truy xuất hình ảnh (trong [[Multimodal RAG]]), sau đó kết quả được tổng hợp.

4.  **Looping (Lặp lại):**
    *   **Mô tả:** Một hoặc nhiều module được thực thi lặp đi lặp lại cho đến khi một điều kiện dừng được thỏa mãn.
    *   **Ví dụ:** [[FLARE]] là một ví dụ điển hình, nơi quá trình tạo sinh và truy xuất được lặp lại có điều kiện cho đến khi đạt được độ tin cậy nhất định.

5.  **Tuning (Điều chỉnh):**
    *   **Mô tả:** Các tham số hoặc cấu hình của một module được điều chỉnh động trong quá trình thực thi để tối ưu hóa hiệu suất.
    *   **Ví dụ:** Điều chỉnh ngưỡng [[Re-ranking (RAG)]] hoặc số lượng chunks được truy xuất dựa trên độ phức tạp của truy vấn.

6.  **Hierarchical (Phân cấp):**
    *   **Mô tả:** Các module được tổ chức theo cấu trúc phân cấp, với các module cấp cao điều phối các module cấp thấp hơn.
    *   **Ví dụ:** Một [[AI Agent]] cấp cao (trong [[Agentic RAG]]) có thể lên kế hoạch và giao nhiệm vụ cho các sub-agent hoặc các module RAG cụ thể.

Các flow pattern này cung cấp sự linh hoạt cần thiết để xây dựng các hệ thống [[Retrieval Augmented Generation]] phức tạp và hiệu quả, cho phép các nhà phát triển tùy chỉnh quy trình RAG để phù hợp với các yêu cầu cụ thể của ứng dụng.

## Liên quan
- [[NexusFramework]]
- [[Knowledge Graph]]
- [[GraphRAG]]
- [[Query Decomposition (RAG)]]
- [[Agentic RAG Taxonomy]]
- [[Bản đồ — Các biến thể RAG SOTA]]