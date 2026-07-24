---
aliases:
- LLM Wiki
- LLM-Wiki
- Karpathy LLM Wiki
source_count: 7
sources:
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- 00_Inbox\2026-06-20_gist_LLM_Wiki.md
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_gist_LLM_Wiki|2026-06-20 gist LLM Wiki]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# LLM Wiki Pattern by Andrej Karpathy

Type: Khái niệm / Kiến trúc hệ thống
Summary: Mô hình xây dựng hệ thống tri thức cá nhân dựa trên [[Large Language Model]] và cấu trúc thư mục markdown liên kết chặt chẽ.
Aliases: LLM Wiki, Karpathy LLM-Wiki, [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]]

LLM Wiki là một pattern tiên tiến dùng để xây dựng các [[Knowledge base|cơ sở tri thức]] cá nhân ([[Personal Knowledge Management]]) thông qua sự hỗ trợ đắc lực của các mô hình ngôn ngữ lớn ([[Large Language Model]]). Mô hình này được quy hoạch chặt chẽ nhằm tối ưu hóa khả năng truy xuất, tổng hợp và lưu trữ thông tin dài hạn mà không phụ thuộc hoàn toàn vào các hệ thống [[Vector Database]] phức tạp ở quy mô vừa phải.

## Kiến trúc Ba Lớp (Three-Layer Architecture)

Mô hình LLM Wiki được chia thành ba lớp cốt lõi, giúp phân tách rõ ràng giữa dữ liệu thô, cấu trúc tri thức đã qua xử lý và các quy tắc vận hành:

1. **[[Raw sources]] (Lớp nguồn thô):** Là một tập hợp các tài liệu nguồn bất biến (immutable collection), bao gồm các bài báo, tài liệu nghiên cứu, hình ảnh và tệp dữ liệu ([[Raw sources]]).
2. **[[Wiki layer (LLM Wiki)]] (Lớp wiki):** Thư mục chứa các tệp markdown do LLM tự động sinh ra và duy trì, bao gồm các tóm tắt, trang thực thể, trang khái niệm, bảng so sánh, tài liệu tổng quan và các bài tổng hợp (The wiki layer).
3. **[[Schema (LLM Wiki)]] (Lớp cấu hình):** Là một tài liệu cấu hình như `CLAUDE.md` hoặc `AGENTS.md` có nhiệm vụ định nghĩa cấu trúc, các quy ước và quy trình làm việc cho LLM khi tương tác với hệ thống ([[Schema configuration]]).

## Quy trình Nạp liệu và Vận hành (Ingestion & Maintenance)

Trong quá trình nạp liệu ([[Ingestion Process (LLM Wiki)]]), khi một nguồn tài liệu mới duy nhất được xử lý bởi LLM, nó có thể tác động và cập nhật khoảng 10 đến 15 trang wiki trong một lần chạy duy nhất (Ingestion process, [[LLM]]). 

Hệ thống quản lý thông qua hai tệp đặc biệt đóng vai trò điều phối trung tâm:
- **[[Wiki Index]] (`index.md`):** Hoạt động cực kỳ hiệu quả ở quy mô vừa phải — khoảng 100 nguồn tài liệu và hàng trăm trang wiki — mà không cần đến cơ sở hạ tầng RAG dựa trên embedding phức tạp (index.md file).
- **[[Wiki Log]] (`log.md`):** Đóng vai trò là bản ghi chép theo thứ tự thời gian (append-only chronological record) ghi lại mọi hoạt động nạp liệu, truy vấn và các đợt kiểm tra vệ sinh hệ thống (log.md file).

Để hỗ trợ thu thập và tìm kiếm dữ liệu, hệ thống tích hợp các công cụ mạnh mẽ như [[Obsidian Web Clipper]] — tiện ích mở rộng trình duyệt chuyên dùng để chuyển đổi các bài báo web sang định dạng markdown ([[Obsidian Web Clipper]]) — kết hợp cùng [[qmd]], một công cụ tìm kiếm cục bộ dành cho các tệp markdown hỗ trợ tìm kiếm kết hợp hybrid [[Thuật toán — BM25|BM25]]/vector cùng khả năng tái xếp hạng bằng LLM ([[qmd]]).

## Liên quan
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[LLM Wiki API & Local Server]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[ussumantllm-wiki-compiler-github-repository]]