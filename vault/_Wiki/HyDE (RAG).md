---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# HyDE (RAG)

HM-RAG (Hierarchical Multi-Agent [[Multimodal AI|Multimodal]] RAG) là một biến thể tiên tiến của [[Retrieval Augmented Generation]] (RAG) được đề xuất vào năm 2025, đại diện cho sự hội tụ của nhiều xu hướng SOTA (State-of-the-Art) trong RAG. Nó kết hợp các yếu tố của truy xuất phân cấp, hệ thống đa tác nhân và khả năng xử lý đa phương thức.

**Mục tiêu:**
*   Giải quyết các truy vấn phức tạp đòi hỏi sự hiểu biết sâu sắc từ nhiều loại dữ liệu (văn bản, hình ảnh, video).
*   Tận dụng khả năng suy luận và phối hợp của nhiều [[AI Agent]] được tổ chức theo cấu trúc phân cấp.
*   Cung cấp một khung làm việc toàn diện cho các ứng dụng RAG đòi hỏi sự linh hoạt và khả năng thích ứng cao.

**Các thành phần chính:**
1.  **Hierarchical (Phân cấp):** Tương tự như [[A-RAG]], HM-RAG sử dụng các giao diện truy xuất và các tác nhân được tổ chức theo cấp bậc. Các tác nhân cấp cao có thể lập kế hoạch chiến lược, trong khi các tác nhân cấp thấp hơn thực hiện các tác vụ truy xuất và xử lý dữ liệu cụ thể.
2.  **Multi-Agent (Đa tác nhân):** Hệ thống bao gồm nhiều [[AI Agent]] chuyên biệt, mỗi tác nhân có thể chịu trách nhiệm cho một phần của quy trình RAG hoặc một loại dữ liệu cụ thể. Các tác nhân này có thể cộng tác với nhau để giải quyết các vấn đề phức tạp. Điều này liên quan đến [[Agentic RAG Taxonomy]].
3.  **[[Multimodal AI|Multimodal]] (Đa phương thức):** HM-RAG có khả năng xử lý và tích hợp thông tin từ nhiều phương thức khác nhau như văn bản, hình ảnh và video, tương tự như [[Multimodal RAG]]. Điều này cho phép hệ thống hiểu và phản hồi các truy vấn đa phương thức.

**Ý nghĩa:**
HM-RAG đại diện cho một kiến trúc RAG rất phức tạp và mạnh mẽ, có khả năng giải quyết các thách thức mà các biến thể RAG đơn lẻ không thể xử lý hiệu quả. Nó là một hướng nghiên cứu đầy hứa hẹn cho tương lai của [[Retrieval Augmented Generation]] trong các môi trường dữ liệu phong phú và phức tạp.

## Liên quan
- [[Retrieval Encoders]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[Query Rewriting (RAG)]]
- [[Query Decomposition (RAG)]]
- [[GraphRAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Tổng quan các biến thể RAG SOTA]]