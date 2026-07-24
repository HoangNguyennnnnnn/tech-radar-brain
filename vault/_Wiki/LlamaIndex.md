---
source_count: 1
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# LlamaIndex

LlamaIndex là một framework dữ liệu linh hoạt được thiết kế để kết nối [[Large Language Model]] (LLM) với dữ liệu cá nhân hoặc dữ liệu doanh nghiệp. Nó cung cấp một bộ công cụ toàn diện để nạp dữ liệu, lập chỉ mục, truy vấn và tích hợp với các ứng dụng LLM.

**Các tính năng chính:**
*   **Nạp dữ liệu (Data Ingestion)**: Hỗ trợ nhiều nguồn dữ liệu khác nhau (API, PDF, cơ sở dữ liệu, v.v.).
*   **Lập chỉ mục (Indexing)**: Chuyển đổi dữ liệu thành định dạng mà LLM có thể hiểu và truy xuất, thường là thông qua việc tạo [[Vector Database|vector embeddings]].
*   **Truy vấn (Querying)**: Cung cấp các công cụ để xây dựng các truy vấn phức tạp, bao gồm [[Query Decomposition (RAG)]] và các chiến lược truy xuất nâng cao.
*   **Tích hợp LLM**: Dễ dàng kết nối với các LLM khác nhau và các ứng dụng [[Retrieval Augmented Generation]] (RAG).

**Ứng dụng trong AI:**
*   **[[Retrieval Augmented Generation]] (RAG)**: LlamaIndex là một trong những framework hàng đầu để xây dựng các hệ thống RAG, giúp LLM truy xuất thông tin từ kho tri thức bên ngoài.
*   **[[GraphRAG]]**: LlamaIndex hỗ trợ triển khai [[GraphRAG]] bằng cách cung cấp các công cụ để xây dựng và truy vấn [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs), cho phép LLM tận dụng cấu trúc đồ thị để trả lời các câu hỏi phức tạp hơn.
*   **[[AI Agent]]**: Được sử dụng để cung cấp khả năng truy cập dữ liệu và công cụ cho các [[AI Agent]].
*   **[[Personal Knowledge Management]]**: Giúp người dùng xây dựng các hệ thống [[Personal Knowledge Management|quản lý tri thức cá nhân]] dựa trên LLM.

LlamaIndex đóng vai trò quan trọng trong việc thu hẹp khoảng cách giữa LLM và dữ liệu thực tế, cho phép phát triển các ứng dụng AI mạnh mẽ và có khả năng truy xuất thông tin.

## Liên quan
- [[LLM Wiki App (nashsu)]]
- [[LLM Agents & Frameworks]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[AI Hermes (Nous Research)]]
- [[LLM Serving]]
- [[Awesome LLM Knowledge Bases]]
- [[LangChain]]