---
created: 2026-05-22
tags: [type/concept, domain/ai-retrieval]
status: evergreen
confidence: high
related: ["[[Vector_Embedding]]", "[[GraphRAG]]"]
last_reviewed: 2026-05-27
---
# RAG (Retrieval-Augmented Generation)

## Định nghĩa
Truy hồi đoạn văn liên quan từ kho tri thức (thường bằng vector search) rồi đưa vào prompt để LLM trả lời có căn cứ, giảm bịa.

## Vì sao quan trọng
Cho phép LLM trả lời trên dữ liệu riêng/cập nhật mà không cần fine-tune. Nền tảng của hầu hết ứng dụng hỏi-đáp tài liệu.

## Liên kết
- Cơ chế truy hồi dựa trên [[Vector_Embedding]]
- Hạn chế cross-source được khắc phục bởi [[GraphRAG]]
