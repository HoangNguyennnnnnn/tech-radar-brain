---
aliases:
- Semantic Search
- Tìm kiếm ngữ nghĩa
source_count: 6
sources:
- '[[Semantic_search|Wikipedia: Semantic search]]'
- '[[Information_retrieval|Wikipedia: IR]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[Vector_database|Vector database]]'
- 00_Inbox\Semantic_search.md
- '[[Semantic_search|Semantic search]]'
status: review
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp tìm kiếm dựa trên ý định và ngữ cảnh thay vì từ khóa, sử dụng Vector Database và EmbeddingGemma để cải thiện độ chính xác."
---

# Semantic Search

Khái niệm tìm kiếm ngữ nghĩa, cách thức hoạt động vượt qua tìm kiếm từ khóa truyền thống thông qua việc hiểu ý định và bối cảnh sử dụng [[Vector Database]] cùng [[Thuật toán — Embeddings (EmbeddingGemma)]].

## Bản chất và Cơ chế hoạt động

Semantic search (Tìm kiếm ngữ nghĩa) biểu thị phương pháp tìm kiếm mang tính ý nghĩa, được phân biệt rõ ràng với [[Thuật toán — BM25]] hay tìm kiếm từ vựng (lexical search) truyền thống — nơi công cụ tìm kiếm chỉ dò tìm các khớp chữ nghĩa đen (literal matches) của các từ khóa truy vấn. 

Hệ thống này đại diện cho một cách tiếp cận tiên tiến trong [[Information retrieval]], nhằm mục đích nâng cao độ chính xác khi tìm kiếm bằng cách thấu hiểu sâu sắc ý định của người tìm kiếm (searcher's intent) cũng như ý nghĩa ngữ cảnh (contextual meaning) đằng sau mỗi đoạn truy vấn.

## Ứng dụng Vector Embeddings trong Hệ thống Hiện đại

Các hệ thống tìm kiếm ngữ nghĩa hiện đại (modern semantic search systems) tận dụng tối đa [[Vector Database]] và [[Thuật toán — Embeddings (EmbeddingGemma)]], thực hiện việc chuyển đổi các từ, cụm từ hoặc toàn bộ tài liệu thành các vectơ số học (numerical vectors). Quá trình này tạo tiền đề cho việc thực hiện [[Approximate Nearest Neighbor]] và đo lường khoảng cách như [[Cosine similarity]], giúp hệ thống truy xuất tri thức dựa trên sự tương đồng về mặt khái niệm thay vì chỉ dựa vào khớp ký tự đơn thuần.

## Liên quan
- [[LLM Agent and Tool Integration in LCLM]]
- [[LLM Wiki Graph & Search Signals]]
- [[qmd]]