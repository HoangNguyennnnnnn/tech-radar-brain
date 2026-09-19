---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật tiền xử lý trong Advanced RAG nhằm mở rộng truy vấn bằng từ đồng nghĩa hoặc khái niệm liên quan để tăng khả năng tìm thấy tài liệu."
aliases: ["Mở rộng truy vấn"]
---

# Query Expansion (RAG)

Query Expansion (RAG) là một kỹ thuật tiền xử lý (pre-retrieval) trong [[Advanced RAG]] nhằm mở rộng truy vấn ban đầu của người dùng để tăng khả năng tìm thấy các tài liệu liên quan.

**Mục đích:**
*   Khắc phục vấn đề từ vựng không khớp (vocabulary mismatch) giữa truy vấn và tài liệu.
*   Bao quát nhiều khía cạnh hoặc từ đồng nghĩa của một chủ đề.
*   Cải thiện khả năng truy xuất cho các truy vấn ngắn hoặc mơ hồ.

**Cách thức hoạt động:**
Truy vấn ban đầu được mở rộng bằng cách thêm vào các từ khóa, cụm từ đồng nghĩa, các khái niệm liên quan, hoặc thậm chí là các truy vấn con. Việc mở rộng này có thể được thực hiện bằng nhiều cách:
*   **Sử dụng từ điển đồng nghĩa/từ vựng**: Thêm các từ đồng nghĩa hoặc các thuật ngữ liên quan đã biết.
*   **Dựa trên mô hình ngôn ngữ**: Sử dụng một [[Large Language Model]] (LLM) để tạo ra các biến thể của truy vấn hoặc các truy vấn con. Kỹ thuật này có liên quan chặt chẽ với [[Query Decomposition (RAG)]], nơi một truy vấn phức tạp được chia thành nhiều truy vấn đơn giản hơn.
*   **Phân tích ngữ cảnh**: Dựa trên ngữ cảnh của cuộc trò chuyện hoặc các truy vấn trước đó để thêm thông tin liên quan.

**Ví dụ:**
Nếu truy vấn là "tác động của biến đổi khí hậu", Query Expansion (RAG) có thể mở rộng thành "tác động của biến đổi khí hậu", "hậu quả của nóng lên toàn cầu", "ảnh hưởng của thay đổi khí hậu đến môi trường".

Bằng cách mở rộng truy vấn, hệ thống [[Retrieval Augmented Generation]] có cơ hội cao hơn để khớp với các tài liệu có liên quan trong [[Knowledge base|cơ sở tri thức]], ngay cả khi chúng không sử dụng chính xác các từ ngữ trong truy vấn gốc.

## Liên quan
- [[Retrieval Augmented Generation]]
- [[Knowledge Graph]]
- [[Self-RAG]]
- [[RAG-MCP]]
- [[Modular RAG]]
- [[GraphRAG]]
- [[Corrective RAG]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Re-ranking (RAG)]]