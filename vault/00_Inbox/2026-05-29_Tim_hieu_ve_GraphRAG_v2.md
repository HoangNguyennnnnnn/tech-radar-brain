---
confidence: low
created: 2026-05-29
ingested_at: '2026-07-24'
ingested_hash: 5f340d8291eaffec6c2b1a9913194075a15ab916
status: draft
tags:
- type/learning
- domain/ai
- tech/graphrag
- rag
type: learning
wiki_status: ingested
---

# Tìm hiểu về GraphRAG (Graphs + Retrieval-Augmented Generation)

GraphRAG là sự kết hợp giữa **Đồ thị tri thức (Knowledge Graphs)** và **RAG truyền thống (Retrieval-Augmented Generation)** để nâng cao khả năng truy xuất dữ liệu phức tạp và tổng hợp thông tin ở mức độ vĩ mô.

## 1. So sánh: RAG truyền thống vs GraphRAG
* **RAG truyền thống:** Chia nhỏ văn bản phẳng, lưu vector và so khớp độ tương đồng. Gặp khó khăn lớn đối với các câu hỏi mang tính tổng quát hoặc câu hỏi cần liên kết nhiều thực thể cách xa nhau (Multi-hop).
* **GraphRAG:** Sử dụng LLM để đọc qua tài liệu, trích xuất cấu trúc thông tin dưới dạng các **Thực thể (Nodes)** và **Mối quan hệ (Edges)**, kết nối chúng lại thành một đồ thị mạng lưới tri thức.

## 2. Kiến trúc hoạt động của GraphRAG
1. **Trích xuất Thực thể & Quan hệ (Entity-Relation Extraction):** LLM trích xuất các Node và Edge từ tài liệu.
2. **Xây dựng Đồ thị tri thức:** Lưu trữ cấu trúc đồ thị (dùng NetworkX hoặc cơ sở dữ liệu như Neo4j).
3. **Phân cụm và Tóm tắt (Community Detection):** Gom cụm các thực thể liên quan và viết báo cáo tóm tắt giúp trả lời câu hỏi vĩ mô (Global Queries).
4. **Truy vấn Kết hợp (Hybrid Retrieval):** Kết hợp tìm kiếm vector ngữ nghĩa và duyệt đồ thị.

## 3. Các công nghệ & thư viện khuyên dùng
* **Framework:** Microsoft GraphRAG, LlamaIndex, LangChain.
* **Cơ sở dữ liệu Đồ thị:** Neo4j, FalkorDB.