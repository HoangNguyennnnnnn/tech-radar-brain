---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Modular RAG

**Modular RAG** (arXiv 2407.21059, Yunfan Gao et al.) là thế hệ thứ ba của [[Retrieval Augmented Generation]], đại diện cho một kiến trúc linh hoạt, có thể tái cấu hình giống như các khối LEGO. Nó phá vỡ pipeline tuyến tính cứng nhắc của RAG truyền thống bằng cách phân rã hệ thống thành các module độc lập có thể sắp xếp lại một cách linh hoạt để phù hợp với các tác vụ và yêu cầu cụ thể.

## Kiến trúc 3 tầng
| Tầng | Tên | Mô tả | Ví dụ |
|---|---|---|---|
| L1 | **Module** (M) | Các khối chức năng lớn, các giai đoạn cốt lõi trong hệ thống. | Indexing, Pre-retrieval, Retrieval, Post-retrieval, Generation, Orchestration, Đánh giá |
| L2 | **Sub-module** | Các chức năng con chuyên biệt trong mỗi module. | [[Query Rewriting (RAG)]], [[HyDE (RAG)]], [[Re-ranking (RAG)]], [[Query Expansion (RAG)]], [[Chunk Compression (RAG)]], [[Query Decomposition (RAG)]] |
| L3 | **Operator** | Các hàm thực thi, thuật toán hoặc thao tác cơ bản cụ thể. | [[Cosine similarity]] cho truy xuất, [[LLMLingua]] cho nén chunk, HyDE, [[Thuật toán — Reranker (Cross-Encoder)|reranker]], compressor... |

## 6 Flow Patterns
Để quản lý sự tương tác giữa các module, các mẫu luồng (**[[Modular RAG Flow Patterns]]**) được định nghĩa bao gồm:
- **Linear**: Tuần tự, đơn giản nhất. Phù hợp QA cơ bản.
- **Conditional**: Routing module quyết định pipeline nào dựa trên loại query (metadata routing / semantic routing).
- **Branching**: Nhiều nhánh retrieval/generation chạy song song, kết quả tổng hợp (fusion retrieval).
- **Looping**: Retrieval lặp nhiều vòng — nền tảng của [[FLARE]] và [[Self-RAG]].
- **Tuning**: Fine-tune retriever, generator, hoặc cả hai (dual fine-tuning như RA-DIT).
- **Hierarchical**: Cấu trúc phân cấp để quản lý các luồng phức tạp.

## Ưu điểm & Khả năng mở rộng
- **Linh hoạt & Tái sử dụng**: Dễ dàng tùy chỉnh, thích nghi và tái sử dụng các module trong nhiều cấu hình khác nhau.
- **Khả năng mở rộng**: Dễ dàng thêm các module mới hoặc cải tiến các module hiện có.
- **Giải quyết vấn đề chuyên biệt**: Cho phép xây dựng các giải pháp RAG tiên tiến như [[Self-RAG]], [[FLARE]], [[Corrective RAG]], [[GraphRAG]], [[Agentic RAG]], [[Multimodal RAG]], [[MASS-RAG]] và [[HM-RAG]].

## Vị trí trong hệ sinh thái RAG
Modular RAG là bước trung gian quan trọng giữa Advanced RAG (chỉ thêm pre/post processing) và [[Agentic RAG]] (nhúng autonomous agents). Nó mở đường cho kiến trúc linh hoạt, tái cấu hình theo từng use case.

Đối lập với pattern **[[Large Language Model|LLM]]-Wiki** (dự án này dùng): Modular RAG vẫn tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên dịch kiến thức MỘT LẦN.

## Nguồn
- [[Retrieval Augmented Generation]] — nền tảng
- Paper gốc: <https://alphaxiv.org/abs/2407.21059> (arXiv 2407.21059)

## Liên quan
- [[Global Queries]]
- [[Reflection Tokens (Self-RAG)]]
- [[Small-to-Big Retrieval]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[RAG-MCP]]
- [[Microsoft GraphRAG]]
- [[Knowledge Integration (AI)]]
- [[Agentic RAG Taxonomy]]
- [[Multi-hop Question Answering (QA)]]
- [[Knowledge Graph]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Cache-Augmented Generation (CAG)]]
- [[Structured Knowledge Compilation]]
- [[Matryoshka Representations]]