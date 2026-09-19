---
source_count: 2
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
status: draft
summary: File danh mục trung tâm trong thư mục wiki giúp LLM định vị và điều hướng
  kho tri thức nhanh chóng.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Index File"]
---

# Index (wiki-index.md)

File danh mục trung tâm trong thư mục wiki giúp LLM định vị và điều hướng kho tri thức nhanh chóng.

`wiki/index.md` là file **Index** đóng vai trò là thư mục tổng hợp nội dung của toàn bộ [[LLM Wiki Pattern by Andrej Karpathy]]. Mỗi khi một thao tác [[Ba thao tác cốt lõi trong LLM Wiki|Ingest]] diễn ra, LLM sẽ tự động cập nhật danh mục này. 

Khi thực hiện truy vấn ([[Ba thao tác cốt lõi trong LLM Wiki|Query]]), LLM đọc file này trước tiên để xác định chính xác các trang Khái niệm (Concept Pages) hoặc Thực thể (Entity Pages) cần nạp vào ngữ cảnh, giúp tối ưu hóa token và tránh tình trạng tràn bộ nhớ ngữ cảnh.

## Liên quan
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Wiki Log]]
- [[Wiki layer (LLM Wiki)]]
- [[Ingestion Process (LLM Wiki)]]
- [[Global wiki]]
- [[Purpose.md — Linh hồn của Wiki]]
- [[LlamaIndex]]
- [[CLAUDE.md (tệp quy tắc agent)|CLAUDE.md]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[Log vận hành (wiki-log.md)]]
- [[Wiki Index]]

Tệp tin `index.md` trong LLM Wiki, hoạt động hiệu quả ở quy mô vừa phải mà không cần hạ tầng RAG dựa trên embedding.