---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-12
---

# Hệ sinh thái AI Agent, Harness & Quản lý Kỹ năng (Skills) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent, Harness & Quản lý Kỹ năng (Skills)]] · 12 nguồn · 🗓 2026-09-12

## Tổng hợp đầy đủ

- **Khái niệm [[Radar — Hệ sinh thái AI Agent, Harness & Quản lý Kỹ năng (Skills)|Agent Harness]]**: Dự án `learn-claude-code` nhấn mạnh rằng năng lực tự chủ (agency) đến từ việc huấn luyện mô hình, nhưng một sản phẩm agent hoạt động cần cả mô hình (người lái) và harness (phương tiện). Harness cung cấp hạ tầng để mô hình vận hành trong môi trường cụ thể.
- **Quản lý kỹ năng (Skills)**:
  - `skills` CLI của Vercel (`npx skills`) hỗ trợ cài đặt và sử dụng kỹ năng cho các agent như Claude Code, Codex, Cursor.
  - Dự án `skill` (Skill Store) tự động thu thập hơn 245 kỹ năng từ GitHub (bao gồm Anthropic, Vercel, Cloudflare, Google Labs) mỗi 24 giờ, phân loại theo chức năng và độ phổ biến.
  - `teamai-cli` của Tencent giúp các đội ngũ quản lý kỹ năng, quy tắc, MCP và kiến thức dùng chung trên các agent như Claude Code, Cursor, CodeBuddy.
- **Bộ nhớ dài hạn**: `funes` của [[Hugging Face]] cung cấp bộ nhớ bền vững, có thể tìm kiếm cho các phiên làm việc của agent (Claude Code, Codex, pi, Hermes), cho phép xuất bản bộ nhớ dưới dạng dataset lên Hugging Face Hub để chia sẻ.
- **Môi trường Desktop & Công cụ chuyên biệt**:
  - `PI-Desktop` là không gian làm việc desktop local-first (Electron + Rust) cho các coding agent, hỗ trợ kiểm soát quyền hạn và xem trước thay đổi.
  - `llm-for-zotero` đưa LLM vào trình đọc Zotero để tóm tắt, đặt câu hỏi và so sánh tài liệu nghiên cứu trực tiếp.
  - `notfair-plugin` cung cấp các kỹ năng tiếp thị, SEO, GEO thực tế cho Claude Code và Codex.
  - `openai/plugins` cung cấp bộ sưu tập ví dụ plugin cho Codex (Figma, Notion, iOS/macOS/web apps).
  - `feynman` là một agent nghiên cứu AI mã nguồn mở cài đặt qua một dòng lệnh.
  - Ứng dụng ChatGPT Desktop (`lencx/ChatGPT`) đang tìm kiếm tính năng khác biệt cho phiên bản 2.0, hướng tới dự án kế nhiệm là Noi.

## Nguồn (12)
- [[2026-09-12_radar_yilewangllm-for-zotero|yilewang/llm-for-zotero]] · [link](https://github.com/yilewang/llm-for-zotero)
- [[2026-09-11_radar_vastsaPI-Desktop|vastsa/PI-Desktop]] · [link](https://github.com/vastsa/PI-Desktop)
- [[2026-09-11_radar_vercel-labsskills|vercel-labs/skills]] · [link](https://github.com/vercel-labs/skills)
- [[2026-09-11_radar_anbeimeskill|anbeime/skill]] · [link](https://github.com/anbeime/skill)
- [[2026-09-11_radar_PrimeIntellect-aiprime-agent|PrimeIntellect-ai/prime-agent]] · [link](https://github.com/PrimeIntellect-ai/prime-agent)
- [[2026-09-10_radar_shareAI-lablearn-claude-code|shareAI-lab/learn-claude-code]] · [link](https://github.com/shareAI-lab/learn-claude-code)
- [[2026-09-10_radar_lencxChatGPT|lencx/ChatGPT]] · [link](https://github.com/lencx/ChatGPT)
- [[2026-09-10_radar_nowork-studionotfair-plugin|nowork-studio/notfair-plugin]] · [link](https://github.com/nowork-studio/notfair-plugin)
- [[2026-09-10_radar_openaiplugins|openai/plugins]] · [link](https://github.com/openai/plugins)
- [[2026-09-10_radar_advaitpaliwalfeynman|advaitpaliwal/feynman]] · [link](https://github.com/advaitpaliwal/feynman)
- [[2026-09-10_radar_Tencentteamai-cli|Tencent/teamai-cli]] · [link](https://github.com/Tencent/teamai-cli)
- [[2026-09-09_radar_huggingfacefunes|huggingface/funes]] · [link](https://github.com/huggingface/funes)