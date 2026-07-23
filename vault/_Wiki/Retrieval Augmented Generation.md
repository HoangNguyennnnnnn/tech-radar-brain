---
aliases:
- RAG
- Retrieval Augmented Generation
- Sinh tăng cường truy hồi
source_count: 1
sources:
- '[[Retrieval_augmented_generation|Wikipedia: RAG]]'
status: review
summary: Cho LLM truy xuất + chèn thông tin từ nguồn ngoài trước khi trả lời, thay
  vì chỉ dựa tri thức đã huấn luyện.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-23'
---

# Retrieval Augmented Generation

**RAG** cho phép một [[Large_language_model|Large Language Model]] truy xuất và chèn thông tin mới từ nguồn ngoài
trước khi trả lời, thay vì chỉ dựa vào tri thức đã huấn luyện. [[Large Language Model|LLM]] tham chiếu một tập tài liệu
được chỉ định → trả lời theo đó, nên dùng được dữ liệu **cập nhật** hoặc **riêng tư** (dữ liệu
nội bộ công ty) mà model chưa từng thấy. Đề xuất 2020, nay là cách tiếp cận phổ biến.

Khâu "retrieval" thường dựa trên [[Vector Database]] + [[Semantic Search]] (tìm theo nghĩa,
không phải khớp từ khoá). Khi câu hỏi cần nối nhiều tài liệu (multi-hop), RAG vector thuần
yếu — đó là lý do [[GraphRAG]] thêm tầng [[Knowledge Graph]] để đi theo quan hệ thực thể.

> Đối lập với pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** (dự án này dùng): RAG tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên
> dịch kiến thức MỘT LẦN vào wiki rồi giữ cập nhật.

## Nguồn
- [[Retrieval_augmented_generation|Wikipedia: Retrieval-augmented generation]]

## Liên quan
- [[Neocortex (HippoRAG)]]
- [[Retrieval Encoders]]
- [[Generation-time correction (LLM)]]
- [[Adaptive Retrieval (MRL)]]
- [[LLM-as-Judge Evaluation]]
- [[RepLiQA]]
- [[FLARE]]