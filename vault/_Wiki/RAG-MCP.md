---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-26'
summary: "Hướng nghiên cứu RAG tập trung giải quyết vấn đề Prompt Bloat khi hệ thống cần lựa chọn và sử dụng từ hàng ngàn công cụ khác nhau."
aliases: []
---

# RAG-MCP

RAG-MCP là một hướng nghiên cứu trong [[Retrieval Augmented Generation]] (RAG) tập trung vào việc giải quyết vấn đề [[Prompt Bloat]] khi hệ thống cần lựa chọn và sử dụng từ hàng ngàn công cụ (tools) hoặc module khác nhau.

**Mục tiêu:**
*   **Quản lý [[Prompt Bloat]]**: Giảm kích thước và độ phức tạp của prompt khi có quá nhiều công cụ tiềm năng để lựa chọn, tránh làm quá tải cửa sổ ngữ cảnh của [[Large Language Model]] (LLM).
*   **Lựa chọn công cụ hiệu quả**: Phát triển các cơ chế thông minh để LLM có thể lựa chọn công cụ phù hợp nhất từ một tập hợp lớn các lựa chọn.
*   **Cải thiện khả năng mở rộng**: Cho phép hệ thống RAG tích hợp và quản lý một số lượng lớn các công cụ mà không làm giảm hiệu suất.

**Vấn đề [[Prompt Bloat]]:**
Khi một [[AI Agent]] hoặc hệ thống RAG có quyền truy cập vào hàng ngàn công cụ (ví dụ: API, chức năng, module RAG chuyên biệt), việc mô tả tất cả các công cụ này trong prompt đầu vào cho LLM sẽ làm cho prompt trở nên quá dài và phức tạp. Điều này dẫn đến:
*   **Vượt quá giới hạn ngữ cảnh**: Prompt có thể vượt quá giới hạn cửa sổ ngữ cảnh của LLM.
*   **Giảm hiệu suất**: LLM khó khăn hơn trong việc xử lý và lựa chọn công cụ phù hợp từ một prompt quá dài.
*   **Tăng chi phí**: Prompt dài hơn tốn nhiều token hơn, dẫn đến chi phí tính toán cao hơn.

**Cách thức hoạt động (khái quát):**
RAG-MCP tìm cách giải quyết vấn đề này bằng cách:
*   **Truy xuất công cụ**: Thay vì đưa tất cả các mô tả công cụ vào prompt, hệ thống có thể sử dụng một cơ chế truy xuất để chỉ chọn ra các công cụ có liên quan nhất đến truy vấn hiện tại.
*   **Tóm tắt công cụ**: Sử dụng các kỹ thuật nén hoặc tóm tắt để mô tả các công cụ một cách ngắn gọn hơn trong prompt.
*   **Phân cấp công cụ**: Tổ chức các công cụ theo cấu trúc phân cấp, cho phép LLM truy cập các công cụ ở các cấp độ chi tiết khác nhau khi cần.
*   **Học cách lựa chọn công cụ**: Huấn luyện LLM hoặc một module riêng biệt để học cách lựa chọn công cụ tối ưu dựa trên ngữ cảnh và mục tiêu.

RAG-MCP là một hướng nghiên cứu quan trọng để làm cho các hệ thống [[Agentic RAG]] và các hệ thống RAG tích hợp công cụ trở nên thực tế và có khả năng mở rộng hơn trong các ứng dụng phức tạp.

## Liên quan
- [[Antigravity]]
- [[geetansharora (Team RAG & MCP)]]
- [[GraphRAG]]
- [[Modular RAG]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Query Expansion (RAG)]]
- [[Chunk Compression (RAG)]]