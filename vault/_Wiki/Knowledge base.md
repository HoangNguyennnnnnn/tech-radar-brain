---
aliases:
- KB
- Cơ sở tri thức
source_count: 2
sources:
- '[[Knowledge_base|Wikipedia: Knowledge base]]'
- 00_Inbox\Knowledge_base.md
status: review
summary: Tập câu viết bằng ngôn ngữ biểu diễn tri thức với giao diện tell/ask + suy
  luận — khác CSDL thường.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# Knowledge base

Trong khoa học máy tính, **knowledge base (KB)** = tập các "câu" viết bằng **ngôn ngữ biểu diễn tri
thức**, kèm giao diện **tell** (nạp câu mới) và **ask** (hỏi điều đã biết), có thể dùng suy luận
(inference). Khác CSDL thường: KB lưu **tri thức có cấu trúc + quan hệ**, không chỉ bản ghi.

## Vai trò trong dự án
KB là tổ tiên của [[Knowledge Graph]] và [[GraphRAG]]: thuật ngữ ra đời cùng [[Expert Systems]] — hệ
"knowledge-based" đầu tiên. Cấu trúc KB thường mô tả bằng [[Ontology (information science)|ontology]].
Bản thân Second Brain là một dạng KB markdown nhẹ (xem [[Personal Knowledge Management]]).

## Nguồn
- Wikipedia: Knowledge base

## Liên quan
- [[Microsoft GraphRAG]]
- [[Community Detection (GraphRAG)]]
- [[Knowledge Integration (AI)]]
- [[Traditional Database]]
- [[Vector Database]]
- [[Neo4j]]
- [[NetworkX]]
- [[FalkorDB]]
- [[Structured Knowledge Compilation]]
- [[Hippocampus (HippoRAG)]]
- [[KV Cache]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Knowledge base là kho lưu trữ thông tin có cấu trúc dùng cho hệ thống AI hoặc con người tra cứu. Phân loại: machine-readable KB (Cyc, Freebase) vs human-readable KB (FAQ, documentation). Liên quan chặt với [[Expert Systems]] và knowledge engineering. Trong AI hiện đại, KB được dùng làm nguồn cho RAG.