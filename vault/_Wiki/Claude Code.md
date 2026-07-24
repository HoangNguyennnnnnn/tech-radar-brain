---
source_count: 1
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Claude Code

Type: entity
Aliases: [Anthropic Claude Code, Claude CLI Agent]
Summary: Công cụ dòng lệnh (CLI agent) của Anthropic được Andrej Karpathy sử dụng làm nền tảng thực thi agent để tự động hóa LLM Wiki.

**Claude Code** là môi trường lập trình và tác vụ dạng agent được tích hợp khả năng thao tác trực tiếp với hệ thống tệp cục bộ. Trong [[LLM Wiki Pattern by Andrej Karpathy]], Claude Code đóng vai trò là "trình biên dịch" đọc tài liệu trong `raw/`, tự động sinh hoặc cập nhật các trang trong [[Kiến trúc ba lớp LLM Wiki|tầng wiki]], cũng như quản lý Schema CLAUDE.md hiệu quả.

## Liên quan
- [[atomicstrata-llm-wiki-compiler]]
- [[Wiki Compiler App (ussumant)]]
- [[LLM Agents & Frameworks]]