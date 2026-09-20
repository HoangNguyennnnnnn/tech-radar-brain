---
source_count: 4
sources: ["2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud", "2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T", "2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub", "2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Wiki Compiler là mô hình coi LLM như trình biên dịch để chuyển đổi Raw sources thành các trang Wiki có cấu trúc, thay thế cho hệ thống RAG truyền thống."
aliases: ["Trình biên dịch Wiki"]
---

# Wiki Compiler

**Wiki Compiler** (Trình biên dịch Wiki) là một cách gọi khác, mang tính kỹ thuật và thực thi hơn của mô hình [[LLM Wiki Pattern by Andrej Karpathy]]. 

Thay vì sử dụng các hệ thống [[Retrieval Augmented Generation|RAG]] truyền thống (vốn lấy dữ liệu thô và tái tạo lại câu trả lời mỗi lần truy vấn), phương pháp "Wiki Compiler" coi [[Large Language Model|LLM]] như một **trình biên dịch (compiler)** tương tự như trong lập trình phần mềm.

## Cơ chế hoạt động (Compilation Workflow)
1. **[[Raw sources]] (Mã nguồn thô):** Bạn đổ các [[Raw sources|tài liệu thô]] (PDF, Markdown, Source code, Web clips) vào một thư mục `raw/` hoặc `sources/`.
2. **The Compilation (Biên dịch):** LLM chạy một tác vụ biên dịch hàng loạt. Nó đọc các file này, trích xuất thực thể, giải quyết mâu thuẫn, và "biên dịch" chúng thành các trang Wiki gọn gàng, được liên kết chéo với nhau.
3. **The Wiki (Kết quả biên dịch):** Đầu ra là một thư mục `wiki/` chứa các file Markdown có cấu trúc. Đây là sản phẩm cuối cùng mà bạn (hoặc AI) có thể đọc nhanh hơn rất nhiều so với mã nguồn thô.

## Các Triển khai Nổi bật (Implementations)
Cộng đồng đã phát triển nhiều công cụ Compiler chuyên biệt:
- **[[Wiki Compiler App (ussumant)]]**: Một plugin dành riêng cho [[Claude Code]], hỗ trợ biên dịch cả kho mã nguồn (codebase) thành Wiki. Tiết kiệm đến 90% token ngữ cảnh.
- **[[Wiki Compiler App (atomicstrata)]]**: Tập trung vào tính minh bạch và độ tin cậy với **Trích dẫn cấp độ đoạn văn (Paragraph-level citations)** và định dạng [[Open Knowledge Format (OKF)]].
- **[[Wiki Compiler App (zhangpelf)]]**: Phiên bản "thuần học thuật" với chuẩn thiết kế VK Spec 1.0 và cơ chế [[Nightly Dreaming (LLM Wiki)|Nightly Dreaming]] tự động sinh ra tri thức mới.

## Ưu điểm so với RAG
Giống như mã nguồn đã được biên dịch thành file thực thi chạy rất nhanh, kiến thức đã được LLM "biên dịch" thành Wiki sẽ giúp việc tìm kiếm bằng [[Semantic Search]] hoặc trích xuất biểu đồ [[Knowledge Graph]] trở nên chính xác, ít tốn kém token và cung cấp bức tranh toàn cảnh (bird's-eye view) rõ ràng hơn hẳn.

## Liên quan
- [[llmwiki (Compiler và Hệ sinh thái)]]
- [[Ingestion Process (LLM Wiki)]]
- [[Log vận hành (wiki-log.md)]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Wiki Compiler]]
- [[Ba thao tác cốt lõi trong LLM Wiki]]
- [[Wiki Index]]
- [[atomicstrata-llm-wiki-compiler]]
- [[LLM Agents & Frameworks]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki App (lucasastorian)]]
- [[LLM Wiki App (nashsu)]]
- [[GraphRAG]]
- [[LLM-as-Judge Evaluation]]
- [[Online WiCER]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[Structured Knowledge Compilation]]
- [[Information Loss (Compilation)]]
- [[Full-context KV cache inference]]
- [[Compilation Gap]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]

## Cập nhật [2026-07-24]

Wiki Compiler chỉ nhóm các công cụ và tác nhân LLM chịu trách nhiệm tự động hóa việc tổ chức, biên dịch và cấu trúc hóa các mảnh dữ liệu Markdown thô thành một hệ thống wiki mạch lạc, có liên kết chéo (`Tên trang`).

Trong hệ sinh thái [[LLM Wiki Pattern by Andrej Karpathy]], các giải pháp tiêu biểu bao gồm:
- **`wiki-compiler`**: Trình biên dịch hướng dẫn bằng LLM chuyên tổ chức các mảnh dữ liệu thành wiki có cấu trúc.
- **Fabric**: Framework AI tăng cường năng lực con người, tích hợp sẵn các pattern chuyên biệt để trích xuất và tổ chức tri thức.
- **Khoj / Quivr**: Trợ lý cá nhân hỗ trợ lập chỉ mục tài liệu và xây dựng [[Knowledge base|cơ sở tri thức]] có thể tương tác bằng ngôn ngữ tự nhiên.
- **[[Mem0]]**: Lớp bộ nhớ (memory layer) cho các ứng dụng AI, giúp duy trì và tổ chức tri thức xuyên suốt các tương tác.

Quá trình biên dịch giúp chuyển đổi các tài liệu rời rạc thành một [[Knowledge base]] thống nhất, hỗ trợ đắc lực cho các tác vụ [[Retrieval Augmented Generation]] và [[Personal Knowledge Management]].