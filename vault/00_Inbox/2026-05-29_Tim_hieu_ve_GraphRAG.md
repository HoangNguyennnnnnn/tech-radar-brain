---
confidence: medium
created: 2026-05-29
ingested_at: '2026-07-24'
ingested_hash: 8e2b638c2bca1c117d3c39b08f0f5c9b34e94c6d
status: draft
tags:
- type/learning
- domain/ai
- tech/graphrag
- rag
type: learning
wiki_status: ingested
---

# Tim hieu ve GraphRAG

## Câu hỏi

toi muon hoc ve GraphRAG

## Kiến thức

# GraphRAG (Graphs + Retrieval-Augmented Generation)

GraphRAG la su ket hop giua Do thi tri thuc (Knowledge Graphs) va RAG truyen thong (Retrieval-Augmented Generation) de nang cao kha nang truy xuat du lieu phuc tap va tong hop thong tin o muc do vi mo.

## 1. So sanh: RAG truyen thong vs GraphRAG
* RAG truyen thong: Chia nho van ban phang, luu vector va so khop do tuong dong. Gap kho khan lon doi voi cac cau hoi mang tinh tong quat hoac cau hoi can lien ket nhieu thuc the cach xa nhau (Multi-hop).
* GraphRAG: LLM quet du lieu tho de trich xuat cac thuc the (Entities) va moi quan he (Relationships) de tao thanh do thi tri thuc, sau do phan nhom cum thuc the (Communities) bang thuat toan Leiden va tom tat phan cap.

## 2. Cac pha chinh trong GraphRAG (Microsoft)
1. Indexing (Lap chi muc):
   - Chia nho van ban (Text Chunking).
   - Dung LLM trich xuat Thuc the & Quan he.
   - Chay thuat toan phat hien cong dong (Leiden algorithm) de phan cum do thi.
   - Dung LLM tom tat tung cum cong dong (Community Summarization).
2. Querying (Truy van):
   - Local Search: Tap trung vao thuc the va cac moi quan he lan can truc tiep (Thich hop cho cau hoi chi tiet ve mot thuc the).
   - Global Search: Dua tren cac ban tom tat cong dong de tong hop cau tra loi cho cac truy van tong quat toan he thong.

## 3. Cac thu vien thuc te
* Microsoft GraphRAG (chinh thuc, Python).
* LlamaIndex PropertyGraphIndex.
* Neo4j ket hop cung LangChain/LlamaIndex.