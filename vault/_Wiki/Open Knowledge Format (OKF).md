---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Tiêu chuẩn chia sẻ tri thức biên dịch dưới dạng tệp Markdown di động kèm metadata, được hỗ trợ bởi llm-wiki-compiler."
aliases: ["OKF"]
---

# Open Knowledge Format (OKF)

Open Knowledge Format (OKF) là một tiêu chuẩn khởi xướng bởi Google Cloud nhằm chia sẻ tri thức đã biên dịch dưới dạng các tệp markdown di động kèm metadata frontmatter có cấu trúc. 

[[atomicstrata/llm-wiki-compiler]] đóng vai trò là một nhà sản xuất và tiêu thụ OKF (OKF producer and consumer). 
- **Xuất dữ liệu**: Cho phép xuất các wiki đã biên dịch thành gói OKF bằng lệnh `llmwiki export --target okf`.
- **Nhập dữ liệu**: Cho phép nhập các gói tri thức ngoại vi thông qua lệnh `llmwiki import --okf`. Theo cơ chế mặc định, các gói nhập vào sẽ được đưa qua hàng đợi xét duyệt (review queue) để kiểm duyệt trước khi trở thành tri thức chính thức của [[AI Agent]], nhằm đảm bảo an toàn và tính chính xác. Bộ nhập giữ gìn metadata nước ngoài của OKF, lưu trữ nguồn gốc (provenance) của [[atomicstrata/llm-wiki-compiler]] dưới trường `x-llmwiki`, và tái xuất các trang đã nhập sau khi chỉnh sửa cục bộ.

Tiêu chuẩn này hỗ trợ việc trao đổi tri thức di động chuẩn markdown, liên kết chặt chẽ với [[LLM Wiki Pattern by Andrej Karpathy]] và các công cụ như [[LLM Wiki App (lucasastorian)]].

## Liên quan
- [[Awesome LLM Knowledge Bases]]
- [[Compilation Gap]]
- [[Wiki Compiler Implementations (Insight)]]