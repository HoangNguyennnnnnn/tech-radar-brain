---
source_count: 10
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Retrieval-Augmented Generation

**Retrieval-Augmented Generation (RAG)** là một kỹ thuật cho phép các mô hình ngôn ngữ lớn (LLMs) truy xuất và tích hợp thông tin mới từ các nguồn dữ liệu bên ngoài vào quá trình tạo văn bản. 

## Cơ chế hoạt động
Với RAG, trước tiên LLM sẽ tham chiếu đến một tập hợp tài liệu được chỉ định, sau đó mới phản hồi các truy vấn của người dùng. Những tài liệu này bổ sung thông tin cho dữ liệu huấn luyện sẵn có của LLM. 

Điều này cho phép LLM:
- Sử dụng thông tin đặc thù của miền (domain-specific).
- Cập nhật các thông tin mới nhất không có sẵn trong dữ liệu huấn luyện gốc (ví dụ: cho phép các chatbot truy cập dữ liệu nội bộ của công ty hoặc tạo phản hồi dựa trên các nguồn có thẩm quyền).

## Lịch sử phát triển
Kỹ thuật này được đề xuất lần đầu tiên vào năm 2020 và kể từ đó đã trở thành một phương pháp được áp dụng rộng rãi trong các hệ thống AI hiện đại.

## Các thế hệ phát triển
Sự phát triển của RAG được chia thành ba thế hệ chính:
1. **Naive RAG**: Quy trình tuyến tính đơn giản (Index → Retrieve → Generate).
2. [[Advanced RAG]]: Bổ sung tiền xử lý và hậu xử lý (query rewriting, re-ranking, chunk compression).
3. **Modular RAG**: Kiến trúc dạng LEGO linh hoạt, có thể tái cấu hình với các module, sub-module và operator, hỗ trợ các flow pattern như Linear, Conditional, Branching, Looping, và Tuning. Từ đây phân nhánh ra [[Agentic RAG]], [[GraphRAG]], và Multimodal RAG.