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

# LangChain

LangChain là một framework phát triển [[AI Agent]] mạnh mẽ, được thiết kế để giúp các nhà phát triển xây dựng các ứng dụng phức tạp dựa trên [[Large Language Model]] (LLM). Nó cung cấp một bộ công cụ và thành phần để kết nối LLM với các nguồn dữ liệu bên ngoài, các công cụ khác và cho phép tạo ra các chuỗi hành động phức tạp.

**Các thành phần chính:**
*   **Models**: Giao diện chung cho các LLM và mô hình nhúng (embedding models).
*   **Prompts**: Quản lý và tối ưu hóa [[Prompt engineering]].
*   **Chains**: Kết hợp nhiều thành phần lại với nhau thành một chuỗi hành động logic (ví dụ: [[Chain-of-Thought]]).
*   **Retrievers**: Kết nối LLM với các nguồn dữ liệu bên ngoài để thực hiện [[Retrieval Augmented Generation]] (RAG).
*   **Agents**: Cho phép LLM tương tác với môi trường và sử dụng các công cụ để đạt được mục tiêu.
*   **Memory**: Quản lý [[Long-Term Memory (AI)]] và [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]] cho các [[AI Agent]].

**Ứng dụng trong AI:**
*   **[[Retrieval Augmented Generation]] (RAG)**: LangChain là một trong những framework phổ biến nhất để xây dựng các hệ thống RAG, cho phép LLM truy xuất thông tin từ [[Vector Database]] hoặc các nguồn khác.
*   **[[AI Agent]]**: Cung cấp nền tảng để xây dựng các [[AI Agent|tác nhân AI]] có khả năng lập kế hoạch, thực hiện hành động và tương tác với môi trường.
*   **[[GraphRAG]]**: LangChain hỗ trợ triển khai [[GraphRAG]] bằng cách tích hợp các công cụ để xây dựng và truy vấn [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs), giúp LLM xử lý các câu hỏi phức tạp hơn.
*   **[[Tool — Capture (nạp nguồn)]]**: Có thể được sử dụng để xây dựng các quy trình nạp và xử lý dữ liệu.

LangChain là một công cụ quan trọng giúp đơn giản hóa việc phát triển các ứng dụng LLM phức tạp, từ các chatbot đơn giản đến các [[AI Agent]] đa chức năng.

## Liên quan
- [[Sakana Fugu]]
- [[Forge]]
- [[LLM Agents & Frameworks]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Mem0]]
- [[Hermes Agent]]
- [[Prompt Bloat]]
- [[Frontier LLMs]]
- [[AI Hermes (Nous Research)]]
- [[Agentic System with Latent Context]]
- [[LongBench (Benchmark)]]
- [[Long-Context Language Model Inference]]
- [[LlamaIndex]]