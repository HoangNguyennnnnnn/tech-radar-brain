---
aliases:
- NER
- Nhận dạng thực thể
source_count: 1
sources:
- '[[Named_entity_recognition|Wikipedia: Named-entity recognition]]'
status: review
summary: 'Subtask của information extraction: định vị + phân loại thực thể (người/tổ
  chức/địa điểm...) trong văn bản.'
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# Named entity recognition

**Named entity recognition (NER)** — còn gọi entity extraction — là subtask của information
extraction: **định vị + phân loại thực thể** trong văn bản thô vào các lớp định sẵn (người PER, tổ
chức ORG, địa điểm LOC, thời gian, số lượng, giá trị tiền tệ…).

## Vai trò trong dự án
Là **bước trích xuất node** khi dựng [[Knowledge Graph]] / [[GraphRAG]]: [[Large Language Model|LLM]]
đọc tài liệu → NER ra thực thể → nối thành cạnh (relation). Là cầu nối từ **văn bản phẳng → đồ thị**.
Thực thể thường được gắn vào khung [[Ontology (information science)|ontology]] để nhất quán.

## Nguồn
- [[Named_entity_recognition|Wikipedia: Named-entity recognition]]

## Liên quan
- [[Retrieval Augmented Generation]]
- [[Entity-Relation Extraction]]
- [[Open Information Extraction (OpenIE)]]