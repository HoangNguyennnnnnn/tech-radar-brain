---
aliases:
- Ontology
- Bản thể luận
source_count: 1
sources:
- '[[Ontology_information_science|Wikipedia: Ontology (information science)]]'
status: review
summary: Biểu diễn hình thức các lớp, thuộc tính, quan hệ giữa khái niệm trong một
  miền — bộ từ vựng + quan hệ.
tags:
- type/concept
- domain/knowledge
type: concept
updated: 2026-06-22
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
- [[Ontology_information_science|Wikipedia: Ontology (information science)]]
