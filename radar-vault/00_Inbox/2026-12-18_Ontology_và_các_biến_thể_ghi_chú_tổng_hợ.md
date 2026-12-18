---
type: text-capture
created: 2026-12-18
tags:
- type/text-capture
status: draft
confidence: low
source: text:31bf4c99b577b9b2
wiki_status: ingested
ingested_at: '2026-12-18'
ingested_hash: e045214217a5ebba445621cbdd08008b8824b950
---

# Ontology và các biến thể — ghi chú tổng hợp nguồn web (2026-12-18)

# Ontology và các biến thể — ghi chú tổng hợp nguồn web (2026-12-18)

Ghi chú diễn đạt lại từ các nguồn dưới đây (không chép nguyên văn), dùng làm nguồn cho trang wiki về ontology.

## Nguồn
- Neo4j — Taxonomy vs. ontology vs. knowledge graph (John Stegeman): https://neo4j.com/blog/knowledge-graph/taxonomy-vs-ontology-vs-knowledge-graph/
- Atlan — Ontology vs Taxonomy: https://atlan.com/know/ai-agent/ontology/ontology-vs-taxonomy-what-is-the-difference/
- Atlan — Ontology vs. Semantic Layer (cập nhật 30/06/2026): https://atlan.com/know/ontology-vs-semantic-layer/
- Atlan — Is an ontology just another word for a semantic model: https://atlan.com/know/ai-agent/ontology/is-an-ontology-just-another-word-for-a-semantic-model.md
- DataHub — Ontology vs. Semantic Layer: https://datahub.com/?p=14113
- The Ontologist (Kurt Cagle & Chloe Shannon) — Structure vs. Concept: https://ontologist.substack.com/p/structure-vs-concept
- OntoURL benchmark, phụ lục B.3: https://arxiv.org/pdf/2505.11031
- Bài LinkedIn về hội tụ ontology / semantic layer / knowledge graph / context layer (Pablo Sáez Núñez)
- Ontology-Constrained Neural Reasoning in Enterprise Agentic Systems, mục 2.6: https://arxiv.org/pdf/2604.00555

## Ý chính (diễn đạt lại)
- Taxonomy: xếp khái niệm thành cây cha–con (quan hệ "is-a"), đủ cho gắn nhãn, phân loại, tìm kiếm; quan hệ duy nhất cần có là cha–con. Ví dụ Apple thuộc Fruit, Fruit thuộc Foodstuffs (Neo4j).
- Ontology: định nghĩa ý nghĩa và các liên kết logic giữa thực thể: loại thực thể, quan hệ có kiểu, thuộc tính, ràng buộc; dùng được cho suy luận máy (Neo4j, Atlan). Theo truyền thống cài đặt bằng RDF (bộ ba chủ ngữ–vị ngữ–tân ngữ).
- Knowledge graph: cấu trúc dữ liệu nút–cạnh chứa dữ liệu thực thể cụ thể (instance); ontology là schema quy định loại nút/cạnh nào được phép (DataHub). Noy & McGuinness: ontology + các instance = knowledge base, gần với knowledge graph ngày nay (Atlan).
- Semantic layer: chuẩn hoá cách TÍNH metric (doanh thu, khách hàng hoạt động...) cho BI; ontology mô tả sự vật LÀ GÌ và liên quan thế nào; hai thứ không thay thế nhau (DataHub, Atlan). Microsoft Fabric IQ có thể sinh ontology từ semantic model của Power BI nên ranh giới bị mờ (Atlan).
- Context layer: tầng chạy lúc runtime để agent/ứng dụng dùng được ý nghĩa nghiệp vụ, có thể gộp ontology, semantic, metadata, lineage (bài LinkedIn).
- Chuẩn W3C: taxonomy thường biểu diễn bằng SKOS; ontology bằng RDFS + OWL (The Ontologist). OWL 2 Web Ontology Language là W3C Recommendation, bản 2 ngày 11/12/2012; SHACL (20/07/2017) dùng để kiểm tra đồ thị RDF theo điều kiện (Atlan).
- The Ontologist: nhãn, nhãn thay thế, ghi chú trong taxonomy SKOS là phần văn bản mà LLM/tầng retrieval dùng tốt; cấu trúc OWL phục vụ suy luận.
- Upper ontology (ontology tầng trên) như BFO, DOLCE cung cấp phạm trù nền; ontology doanh nghiệp có TOVE (1996), FIBO cho tài chính (EDM Council); các ontology doanh nghiệp cũ thiết kế cho tích hợp dữ liệu chứ không để ràng buộc hành vi agent AI (arXiv 2604.00555).
- OntoURL: taxonomy = cây is-a, ít ngữ nghĩa; knowledge graph = nhiều loại thực thể và quan hệ, thường tích hợp khẳng định thực tế từ dữ liệu lớn; ontology biểu đạt mạnh nhất về ngữ nghĩa/logic.