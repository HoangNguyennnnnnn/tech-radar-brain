---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-25'
---

# Hệ sinh thái Kỹ năng và Công cụ bổ trợ cho Claude Code — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Kỹ năng và Công cụ bổ trợ cho Claude Code]] · 7 nguồn · 🗓 2026-08-12

## Tổng hợp đầy đủ

- **Khái niệm Agent Skills**: Anthropic định nghĩa "Skills" là các thư mục chứa hướng dẫn, kịch bản (scripts) và tài nguyên được Claude tải động để thực hiện các tác vụ chuyên biệt một cách nhất quán (như tạo tài liệu theo chuẩn thương hiệu, phân tích dữ liệu, tự động hóa tác vụ cá nhân).
- **Các công cụ thiết kế và sao chép**:
  - `diagram-design` (v2.0) hỗ trợ Claude Code, Codex và Pi đọc website của người dùng để tự động ánh xạ màu sắc, phông chữ và xuất ra 27 loại sơ đồ định dạng HTML/SVG tự chứa (self-contained), không dùng JS hay hình ảnh ngoài.
  - `ai-website-cloner-template` sử dụng Claude Code (khuyên dùng với Opus 5) để phân tích thiết kế, trích xuất tài nguyên và phân phối các builder song song nhằm dựng lại website thành Next.js thông qua lệnh `/clone-website`.
- **Quản lý tri thức cá nhân**: `claude-obsidian` áp dụng mô hình LLM Wiki của Andrej Karpathy để biến các tài liệu thô thành các trang Obsidian có liên kết và trích dẫn nguồn đầy đủ, lưu trữ hoàn toàn cục bộ dưới dạng Markdown/JSON mà không tải lên đám mây.
- **Hội thảo thực hành**: Anthropic tổ chức chuỗi workshop "Code with Claude" (`cwc-workshops`) hướng dẫn các kỹ thuật nâng cao như: kiểm định LLM eval suite, phân rã hệ thống đa tác nhân ([[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|multi-agent]] decomposition), xây dựng ứng dụng [[Radar — Hệ sinh thái công cụ hiệu năng cao bằng ngôn ngữ Rust|Vite]] + [[Radar — Framework & Công cụ phát triển phần mềm|React]] có DOM contract để agent kiểm thử tự động, và thiết lập SRE Agent phân tích log 70k dòng.
- **Chợ plugin đa nền tảng**: Dự án `wshobson/agents` đóng vai trò là một marketplace hợp nhất, cho phép viết một nguồn Markdown duy nhất nhưng xuất ra các artifact tương thích tự nhiên với Claude Code, Codex CLI, Cursor, OpenCode, Gemini CLI và GitHub Copilot.

## Nguồn (7)
- [[2026-08-12_radar_cathrynlaverydiagram-design|cathrynlavery/diagram-design]] · [link](https://github.com/cathrynlavery/diagram-design)
- [[2026-08-11_radar_anthropicsskills|anthropics/skills]] · [link](https://github.com/anthropics/skills)
- [[2026-08-11_radar_anthropicscwc-workshops|anthropics/cwc-workshops]] · [link](https://github.com/anthropics/cwc-workshops)
- [[2026-08-11_radar_JimLiubaoyu-skills|JimLiu/baoyu-skills]] · [link](https://github.com/JimLiu/baoyu-skills)
- [[2026-08-11_radar_AgriciDanielclaude-obsidian|AgriciDaniel/claude-obsidian]] · [link](https://github.com/AgriciDaniel/claude-obsidian)
- [[2026-08-09_radar_JCodesMoreai-website-cloner-te|JCodesMore/ai-website-cloner-template]] · [link](https://github.com/JCodesMore/ai-website-cloner-template)
- [[2026-08-08_radar_wshobsonagents|wshobson/agents]] · [link](https://github.com/wshobson/agents)

## Liên quan
- [[Radar — Hệ sinh thái Tiện ích, Kỹ năng và Chợ Plugin cho Claude Code & AI Agents]]
- [[Radar — Thư viện Kỹ năng & Tài liệu Đào tạo AI Agent]]