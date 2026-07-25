---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud|2026-06-20 GitHub - ussumantllm-wiki-compiler
  Claud]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# ussumantllm-wiki-compiler-github-repository

- Type: GitHub Repository / Công cụ phần mềm
- Summary: Kho lưu trữ mã nguồn ussumantllm-wiki-compiler triển khai mô hình [[LLM Wiki Compiler]] giúp nén tài liệu mã nguồn và văn bản thành dạng wiki chủ đề theo Andrej Karpathy's LLM [[Knowledge base]] pattern.
- Aliases: ussumant/[[LLM Wiki Pattern by Andrej Karpathy|llm-wiki]]-compiler, [[LLM Wiki Compiler]] GitHub Repo

## Tổng quan và Thống kê Kho lưu trữ
Kho lưu trữ mã nguồn ussumantllm-wiki-compiler-github-repository (tác giả ussumant) đạt được 283 stars, 7 watching và 32 forks, với tổng cộng 30 commits 1, 78, 79, 80. Phân bố ngôn ngữ lập trình trong mã nguồn bao gồm HTML chiếm 58.1%, JavaScript chiếm 26.1% và Shell chiếm 15.8% 81, 82, 83. Toàn bộ dự án được phân phối dưới giấy phép mở MIT License 84.

## Kiến trúc và Phiên bản
[[LLM Wiki Compiler]] hiện thực hóa Andrej Karpathy's LLM [[Knowledge base]] pattern, cho phép các mô hình ngôn ngữ lớn biên soạn dữ liệu thô thành định dạng wiki markdown hỗ trợ thao tác dòng lệnh (CLI) và trình xem [[Obsidian]] 5. Khác với các hệ thống cũ như Google Code Wiki, công cụ này yêu cầu zero cơ sở hạ tầng vì hoạt động hoàn toàn như một plugin của [[Claude Code]] 25.

Các phiên bản cải tiến chính bao gồm:
- **Phiên bản v2.0**: Bổ sung [[Codebase Mode]], tính năng tự động nhận diện thông qua lệnh `/wiki-init`, cùng giao diện canvas tương tác trực quan cho biểu đồ tri thức 4, 12.
- **Phiên bản v2.1**: Giới thiệu metadata plugin tương thích với Codex, quy trình làm việc theo hướng kỹ năng (skill-first Codex workflows), và công cụ hỗ trợ ngữ cảnh phiên làm việc chung (shared session context helper) 3.

Manifest plugin của Codex được đặt tại đường dẫn `plugin/.codex-plugin/plugin.json`, trong khi metadata thị trường cục bộ nằm tại `.agents/plugins/marketplace.json` 8.

## Liên quan
- [[MediaCrawler (NanmiCoder)]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[zhangpelfwiki-compiler (GitHub Repository)]]
- [[LLM Wiki App (lucasastorian)]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[llmwiki (Compiler và Hệ sinh thái)]]