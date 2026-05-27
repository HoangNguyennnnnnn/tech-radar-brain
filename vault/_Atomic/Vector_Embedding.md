---
created: 2026-05-22
tags: [type/concept, domain/ai-retrieval]
status: evergreen
confidence: high
related: ["[[RAG]]"]
last_reviewed: 2026-05-26
---
# Vector Embedding

## Định nghĩa
Biểu diễn văn bản thành vector số chiều cao sao cho ngữ nghĩa gần nhau → vector gần nhau (đo bằng cosine similarity).

## Vì sao quan trọng
Là cách máy "đo độ liên quan" giữa các note — nền của auto-link (Smart Connections) và bước truy hồi trong [[RAG]].

## Liên kết
- Bước retrieval của [[RAG]]
- Trong dự án này: auto-link Phase 2 dùng cosine > 0.75
