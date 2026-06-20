---
type: moc
tags: [domain/ai, type/moc]
updated: 2026-06-20
status: evergreen
---
# Bản đồ — RAG và Truy hồi

> **MOC (Map of Content)**: trang điều hướng gom mọi trang về *truy hồi tăng cường sinh* và
> các kỹ thuật nền. Đây là "folder mềm" — một trang có thể nằm trong **nhiều** bản đồ cùng lúc,
> điều mà folder cứng không làm được.

## Cốt lõi
- [[Retrieval Augmented Generation]] — LLM truy xuất nguồn ngoài trước khi trả lời; nền của cả cụm.
- [[GraphRAG]] — thêm tầng [[Knowledge Graph]] để trả lời câu hỏi multi-hop mà RAG vector thuần còn yếu.

## Khâu "retrieval" dựa trên
- [[Vector Database]] — lưu & tìm vector embedding theo độ gần.
- [[Semantic Search]] — tìm theo *nghĩa*, không khớp từ khoá.
- [[Knowledge Graph]] — biểu diễn quan hệ thực thể, cho phép đi theo cạnh (traversal).

## Đối lập trong dự án này
> RAG tra-cứu-lại **mỗi query**; pattern **LLM-Wiki** (dự án dùng) biên dịch kiến thức **một lần**
> vào wiki rồi giữ cập nhật. Xem [[Bản đồ — Quản lý tri thức]].
