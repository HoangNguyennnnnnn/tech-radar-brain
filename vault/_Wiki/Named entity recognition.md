---
aliases:
- NER
- Nhận dạng thực thể
source_count: 2
sources:
- '[[Named_entity_recognition|Wikipedia: Named-entity recognition]]'
- 00_Inbox\Named_entity_recognition.md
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
- Wikipedia: Named-entity recognition

## Liên quan
- [[LLMLingua]]
- [[Community Detection (GraphRAG)]]
- [[Knowledge Integration (AI)]]
- [[Retrieval Augmented Generation]]
- [[Entity-Relation Extraction]]
- [[Open Information Extraction (OpenIE)]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Named-entity recognition (NER) là subtask của information extraction, nhận diện và phân loại named entities trong văn bản thành các category: person, organization, location, time, quantity... Phương pháp: rule-based, CRF, BiLSTM-CRF, Transformer-based (BERT NER). Đánh giá: F1-score trên CoNLL-2003.