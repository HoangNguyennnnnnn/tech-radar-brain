---
type: concept
tags: [type/concept, domain/knowledge]
aliases: [Ontology, Bản thể luận]
sources: ["[[Ontology_information_science|Wikipedia: Ontology (information science)]]"]
updated: 2026-06-22
status: review
source_count: 1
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
