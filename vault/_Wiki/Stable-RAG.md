---
source_count: 5
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview]]'
- '[[2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud]]'
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T]]'
status: draft
summary: Hướng nghiên cứu RAG nhằm giảm Hallucination và giải quyết vấn đề Lost in
  the Middle bằng cách ổn định thứ tự tài liệu trong ngữ cảnh.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: []
---

# Stable-RAG

**Stable-RAG** là một hướng nghiên cứu trong [[Retrieval Augmented Generation]] (RAG) tập trung vào việc giải quyết vấn đề [[Hallucination (LLM)]] (ảo giác) phát sinh từ thứ tự sắp xếp của các tài liệu được truy xuất trong ngữ cảnh.

## Mục tiêu
*   **Giảm Hallucination**: Đảm bảo [[Large Language Model|LLM]] tạo ra câu trả lời dựa trên thông tin thực tế từ các tài liệu được cung cấp, thay vì tự "bịa đặt" thông tin khi bối cảnh bị xáo trộn.
*   **Tính ổn định của ngữ cảnh**: Giúp chất lượng câu trả lời ít bị ảnh hưởng bởi thứ tự sắp xếp của các đoạn văn (chunks) trong cửa sổ ngữ cảnh của LLM.
*   **Độ tin cậy cao hơn**: Tăng cường tính nhất quán và chính xác của thông tin được tạo ra trong các ứng dụng thực tế.

## Vấn đề giải quyết: "[[Lost in the Middle Problem]]"
Các nghiên cứu chỉ ra rằng LLM thường có xu hướng chú ý nhiều hơn đến thông tin ở đầu và cuối của cửa sổ ngữ cảnh, đồng thời dễ bỏ qua thông tin quan trọng nằm ở giữa. Điều này dẫn đến việc:
- Gây ra [[Hallucination (LLM)]] nếu thông tin cốt lõi bị "lạc" ở giữa và không được xử lý đúng cách.
- Thay đổi trọng số chú ý (attention weights) của mô hình chỉ vì thay đổi thứ tự tài liệu đầu vào.

## Cách thức hoạt động
Stable-RAG phát triển các kỹ thuật nhằm:
*   **Điều chỉnh cơ chế chú ý (Attention Mechanism)**: Thay đổi cách LLM xử lý thông tin trong cửa sổ ngữ cảnh để giảm thiểu sự nhạy cảm đối với thứ tự tài liệu.
*   **Tối ưu hóa sắp xếp tài liệu**: Áp dụng các chiến lược [[Re-ranking (RAG)]] tiên tiến để đảm bảo các thông tin quan trọng luôn được đặt ở vị trí tối ưu nhất trong ngữ cảnh.
*   **Tăng cường tính nhất quán**: Huấn luyện LLM để nhận diện và ưu tiên các thông tin đồng nhất giữa các tài liệu, giảm thiểu tác động của các thông tin mâu thuẫn hoặc nhiễu.

## Liên quan
- [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]]
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[Retrieval Augmented Generation]]
- [[Large Language Model]]
- [[Hallucination (LLM)]]
- [[Lost in the Middle Problem]]
- [[Re-ranking (RAG)]]
- [[Self-RAG]]

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: RAGと[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]の違いは何ですか？

**Fact đã pin:**
- **Khác biệt về bản chất:** RAG là kỹ thuật truy xuất và tái tạo câu trả lời tại thời điểm truy vấn (query-time), trong khi LLM-Wiki là kỹ thuật biên dịch tri thức thành các trang Markdown bền vững tại thời điểm biên dịch (compile-time).
- **Khác biệt về quy trình:** RAG hoạt động theo luồng tuyến tính (Index → Retrieve → Generate), còn LLM-Wiki hoạt động theo chu trình (Ingest → Compile → Lint → View → Query → Enhance).
- **Khác biệt về hiệu quả ngữ cảnh:** LLM-Wiki giúp giảm chi phí token ngữ cảnh (khoảng 84-90%) bằng cách đọc các bài viết đã tổng hợp thay vì hàng trăm tệp thô như [[RAG truyền thống]].

## Links
- https://alphaxiv.org/abs/2407.21059 ([[Modular RAG]])
- https://alphaxiv.org/abs/2501.09136 ([[Agentic RAG]])
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 (Stable-RAG)
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])