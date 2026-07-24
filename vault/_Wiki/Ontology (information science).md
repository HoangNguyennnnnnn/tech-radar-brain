---
aliases:
- Ontology
- Bản thể luận
source_count: 2
sources:
- '[[Ontology_information_science|Wikipedia: Ontology (information science)]]'
- 00_Inbox\Ontology_information_science.md
status: review
summary: Biểu diễn hình thức các lớp, thuộc tính, quan hệ giữa khái niệm trong một
  miền — bộ từ vựng + quan hệ.
tags:
- type/concept
- domain/knowledge
type: concept
updated: '2026-07-24'
---

# Ontology (information science)

Trong khoa học thông tin, **ontology** = biểu diễn + đặt tên hình thức + định nghĩa các **lớp, thuộc
tính, quan hệ** giữa khái niệm/thực thể trong một miền. Nói gọn: bộ **từ vựng + quan hệ** mô tả một
lĩnh vực và cách chúng liên kết.

## Vai trò trong dự án
Là **"schema" cho [[Knowledge Graph]]**: ontology định nghĩa loại node/edge nào hợp lệ. [[GraphRAG]]
trích thực thể bằng [[Named entity recognition|NER]] rồi gắn vào khung ontology để quan hệ nhất quán.
Trong vault, `_meta/_SCHEMA.md` đóng vai trò một ontology nhẹ (type trang, quan hệ wikilink).

## Nguồn
- Wikipedia: Ontology (information science)

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Ontology trong information science là biểu diễn hình thức (formal representation) các khái niệm, thuộc tính, quan hệ trong một domain. Phân loại: upper/foundational ontology, domain ontology, application ontology. Ngôn ngữ: OWL (Web Ontology Language), RDF. Ứng dụng: Semantic Web, knowledge graphs, AI reasoning.

## Liên quan
- [[Community Detection (GraphRAG)]]
- [[Knowledge Integration (AI)]]
- [[Entity-Relation Extraction]]