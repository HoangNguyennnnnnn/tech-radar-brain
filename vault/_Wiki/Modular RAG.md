---
source_count: 1
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
status: review
tags:
- type/note
type: note
updated: '2026-07-21'
---

# Modular RAG

**Modular RAG** (arXiv 2407.21059, Yunfan Gao et al.) phá vỡ pipeline tuyến tính cứng nhắc của RAG truyền thống bằng cách phân rã hệ thống thành các module độc lập có thể tái cấu hình như LEGO.

## Kiến trúc 3 tầng
| Tầng | Tên | Mô tả |
|---|---|---|
| L1 | **Module** | Các giai đoạn cốt lõi: Indexing, Pre-retrieval, Retrieval, Post-retrieval, Generation, Orchestration |
| L2 | **Sub-module** | Các chức năng con trong mỗi module |
| L3 | **Operator** | Các hàm thực thi cụ thể (HyDE, reranker, compressor...) |

## 6 Flow Patterns
- **Linear**: Tuần tự, đơn giản nhất. Phù hợp QA cơ bản.
- **Conditional**: Routing module quyết định pipeline nào dựa trên loại query (metadata routing / semantic routing).
- **Branching**: Nhiều nhánh retrieval/generation chạy song song, kết quả tổng hợp (fusion retrieval).
- **Looping**: Retrieval lặp nhiều vòng — nền tảng của [[FLARE]] và [[Self-RAG]].
- **Tuning**: Fine-tune retriever, generator, hoặc cả hai (dual fine-tuning như RA-DIT).

## Vị trí trong hệ sinh thái RAG
Modular RAG là bước trung gian quan trọng giữa Advanced RAG (chỉ thêm pre/post processing) và [[Agentic RAG]] (nhúng autonomous agents). Nó mở đường cho kiến trúc linh hoạt, tái cấu hình theo từng use case.

Đối lập với pattern **[[Large Language Model|LLM]]-Wiki** (dự án này dùng): Modular RAG vẫn tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên dịch kiến thức MỘT LẦN.

## Nguồn
- [[Retrieval Augmented Generation]] — nền tảng
- arXiv 2407.21059

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>