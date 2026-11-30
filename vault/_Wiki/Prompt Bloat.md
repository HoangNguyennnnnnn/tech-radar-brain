---
type: concept
source_count: 1
sources:
- 2026-06-21_SOTA_RAG_Variants_Overview
status: draft
tags:
- type/concept
updated: '2026-11-30'
summary: Vấn đề phát sinh khi prompt trở nên quá dài và phức tạp do chứa quá nhiều
  công cụ, ngữ cảnh hoặc lịch sử hội thoại, gây giảm hiệu suất LLM.
aliases: []
---

# Prompt Bloat

Prompt Bloat là một vấn đề phát sinh khi [[Prompt engineering]] cho [[Large Language Model]] (LLM) trở nên quá dài và phức tạp, đặc biệt là khi cần cung cấp cho LLM một lượng lớn thông tin ngữ cảnh hoặc danh sách các công cụ (tools) có sẵn.

**Nguyên nhân:**
*   **Nhiều công cụ/chức năng**: Khi một [[AI Agent]] hoặc hệ thống RAG có quyền truy cập vào hàng chục, hàng trăm, hoặc thậm chí hàng ngàn công cụ (ví dụ: API, module RAG chuyên biệt), việc mô tả tất cả các công cụ này trong prompt sẽ làm cho prompt trở nên rất dài.
*   **Ngữ cảnh phức tạp**: Các tác vụ đòi hỏi nhiều thông tin nền tảng, hướng dẫn chi tiết, hoặc các ví dụ phức tạp để LLM có thể hiểu và thực hiện đúng.
*   **Lịch sử hội thoại dài**: Trong các ứng dụng chatbot, lịch sử hội thoại dài cũng góp phần vào Prompt Bloat.

**Hậu quả:**
*   **Vượt quá giới hạn ngữ cảnh ([[Context Bottleneck]])**: Các LLM có giới hạn về độ dài cửa sổ ngữ cảnh. Prompt quá dài có thể vượt quá giới hạn này, buộc hệ thống phải cắt bớt thông tin quan trọng.
*   **Giảm hiệu suất và độ chính xác**: LLM có thể gặp khó khăn trong việc xử lý và tập trung vào thông tin quan trọng nhất trong một prompt quá dài, dẫn đến câu trả lời kém chất lượng hoặc không chính xác. Vấn đề này có thể liên quan đến [[Lost in the Middle Problem]].
*   **Tăng chi phí tính toán**: Prompt dài hơn đòi hỏi nhiều token hơn để xử lý, dẫn đến chi phí API cao hơn và thời gian phản hồi chậm hơn.
*   **Khó khăn trong quản lý**: Việc tạo và duy trì các prompt dài, phức tạp trở nên khó khăn hơn cho các nhà phát triển.

**Giải pháp (liên quan đến RAG):**
Các hướng nghiên cứu như [[RAG-MCP]] đang tìm cách giải quyết Prompt Bloat bằng cách:
*   **Truy xuất công cụ**: Chỉ đưa các mô tả công cụ có liên quan nhất vào prompt thông qua cơ chế truy xuất.
*   **Nén ngữ cảnh**: Sử dụng các kỹ thuật như [[Chunk Compression (RAG)]] hoặc [[LLMLingua]] để nén thông tin trong prompt.
*   **Phân cấp thông tin**: Tổ chức thông tin hoặc công cụ theo cấu trúc phân cấp, chỉ hiển thị những gì cần thiết ở mỗi bước.

Giải quyết Prompt Bloat là rất quan trọng để xây dựng các hệ thống [[Large Language Model]] và [[Retrieval Augmented Generation]] có khả năng mở rộng và hiệu quả trong các ứng dụng thực tế.

## Liên quan
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[Long-Context Language Model Inference]]
- [[LangChain]]
- [[Frontier LLMs]]