---
source_count: 2
sources:
- 00_Inbox/2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub.md
- '[[2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub|2026-06-20 GitHub - zhangpelfwiki-compiler
  GitHub]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Wiki Compiler App (zhangpelf)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub.md`

**[[Wiki Compiler]] V3** của zhangpelf tự định vị mình là một "Động cơ biên dịch tri thức Agent cấp độ Học thuật" (Academic-grade Agent knowledge orchestration engine). Nó đẩy mô hình [[LLM Wiki Pattern by Andrej Karpathy]] lên một mức độ nghiêm ngặt mới.

## Đặc điểm nhận diện
- **Giao thức VK Spec 1.0:** Dự án định nghĩa hẳn một chuẩn quy tắc (Specification) ép buộc cấu trúc thư mục phải có 3 tầng: `raw/` (dữ liệu thô), `wiki/` (kiến thức đã biên dịch), và `.meta/` (siêu dữ liệu). Định nghĩa rõ vòng đời của một ghi chú từ lúc mới tạo (stub) đến lúc trưởng thành (authoritative).
- **Cơ chế Weaver (Map-Reduce):** Không biên dịch ngẫu nhiên, hệ thống sử dụng quy trình Map-Reduce để thực hiện các bài đánh giá học thuật chéo giữa các văn bản cụ thể. Mọi câu văn sinh ra đều bị ép buộc phải có trích dẫn cấp độ câu (LSC - sentence-level citation).
- **[[Nightly Dreaming (LLM Wiki)|Nightly Dreaming]]:** Một chức năng vô cùng thú vị mô phỏng giấc ngủ của con người. Vào ban đêm, Agent tự động chạy lệnh `/wiki-dream` để tìm kiếm sự kết nối giữa các mảng kiến thức tưởng chừng không liên quan (weak-tie discovery) và tự động sinh ra các trang "Insight" mới.
- **Idempotent Sync (Biên dịch lũy đẳng):** Hệ thống có bộ đệm băm (Hash engine) để chỉ xử lý các file bị thay đổi, giúp quá trình biên dịch lại không bị nhân đôi dữ liệu.

## Liên quan
- [[zhangpelfwiki-compiler (GitHub Repository)]]
- [[ussumantllm-wiki-compiler-github-repository]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Wiki Compiler]]
- [[atomicstrata-llm-wiki-compiler]]
- [[Awesome LLM Knowledge Bases]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Learning Layers (LLM Wiki)]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Information Loss (Compilation)]]
- [[Compilation Gap]]


Wiki Compiler App (zhangpelf) là một mã nguồn mở/công cụ tri thức học thuật cấp cao (Academic-grade Agentic Knowledge Orchestration Engine) phiên bản V3 do **zhangpelf** phát triển trên GitHub (`zhangpelf/wiki-compiler`), nhằm hiện thực hóa triết lý [[LLM Wiki Pattern by Andrej Karpathy]] để chấm dứt tình trạng "chỉ nhớ không đọc" (digital hoarding).

== Các Đặc Tính Cốt Lõi (V3) ==
- **Weaver 2.1 (Map-Reduce)**: Hỗ trợ cờ `--files` để chỉ định thủ công các tài liệu nguồn cho mục đích cross-examination (đối chiếu chéo) và tổng quan học thuật với cơ chế **Sentence-level Source Citation (LSC)** (mỗi kết luận đều đi kèm 引文 để loại bỏ ảo giác).
- **Nightly Dreaming (`/wiki-dream`)**: Tính năng "làm đêm" chủ động quét dữ liệu thô chưa xử lý và tìm kiếm các mối liên kết yếu giữa các khái niệm khác nhau nhằm kết tinh ra các điểm nhận định ([[Nightly Dreaming (LLM Wiki)]] / Insight.md).
- **VK Spec 1.0 Protocol**: Thiết lập chuẩn công nghiệp tự động hóa cho kho tri thức cá nhân dựa trên cấu trúc 3 tầng (`raw/`, `wiki/`, `.meta/`) kèm theo mô hình trưởng thành (maturity model) từ `stub` đến `authoritative`.
- **Idempotent Sync (编译幂等)**: Động cơ chống trùng lặp bằng hàm băm (hash-based duplicate prevention), đảm bảo chỉ xử lý các tệp mới hoặc đã chỉnh sửa trong mỗi lần chạy lệnh `/wiki-compiler`.

== Luồng Công Việc (VK Workflow) ==
1. **Raw Ingestion (`raw/`)**: Đưa tài liệu thô vào hệ thống.
2. **Incremental Compilation**: Chạy `/wiki-compiler` để tự động kiểm tra theo VK Spec, trích xuất thực thể và lưu vào cấu trúc thư mục [[Obsidian (software)]] `wiki/`.
3. **Deep Synthesis (`/wiki-weaver`)**: Gom nhóm các mảnh tri thức thông qua Map-Reduce để phân tích đồng thuận, chia rẽ học thuật và tạo tài liệu nguồn gốc khắt khe.

Xem thêm các công cụ tương tự tại [[Wiki Compiler Implementations (Insight)]], [[Wiki Compiler App (atomicstrata)]], [[Wiki Compiler App (ussumant)]], [[LLM Wiki App (lucasastorian)]], và [[LLM Wiki App (nashsu)]].


Type: Repository / Tool
Summary: Tổng quan về kho lưu trữ mã nguồn zhangpelf/wiki-compiler thuộc hệ sinh thái [[Wiki Compiler]].
Aliases: zhangpelf/wiki-compiler, zhangpelf wiki-compiler, zhangpelf-wiki-compiler