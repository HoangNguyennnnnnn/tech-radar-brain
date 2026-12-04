---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-19'
---

# Plugin và Kỹ năng (Skills) tối ưu hóa cho Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Plugin và Kỹ năng (Skills) tối ưu hóa cho Coding Agent]] · 8 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

Làn sóng các công cụ hỗ trợ lập trình bằng AI ([[Radar — Kinh tế học và Kỹ thuật Sinh Mã nguồn với AI Agent|Coding Agents]]) như Claude Code, Cursor, hay Copilot đang thúc đẩy việc hình thành một hệ sinh thái plugin và kỹ năng (skills) chuẩn hóa:
- **Thư mục Plugin chính thức từ Anthropic**: Anthropic quản lý danh mục plugin chất lượng cao cho Claude Code tại `/plugins` (nội bộ) và `/external_plugins` (bên thứ ba), cấu hình qua file `plugin.json` và máy chủ MCP. Ngoài ra, Anthropic cũng mở nguồn 11 plugin dành cho người làm việc tri thức (Claude Cowork) hỗ trợ các mảng như năng suất, bán hàng, hỗ trợ khách hàng kết nối với Slack, Notion, Jira, HubSpot.
- **Chợ ứng dụng và Đăng ký Kỹ năng**: Dự án `wshobson/agents` cung cấp một marketplace gồm 94 plugin, 202 agent và 183 kỹ năng dùng chung cho nhiều nền tảng (Claude Code, Cursor, Copilot, v.v.). Dự án `agent-skills` của Tech Leads Club tập trung vào việc cung cấp một kho kỹ năng được kiểm định bảo mật nghiêm ngặt (tránh tỷ lệ 13% plugin chứa lỗ hổng trên các chợ mở). Dự án `claude-skills` của Jeffallan cung cấp 67 kỹ năng chuyên biệt cho lập trình viên Full-Stack, tự động kích hoạt theo ngữ cảnh.
- **Quản lý phiên bản và Vận hành Agent**: `Atlas` là hệ thống kiểm soát nguồn (source control) dành riêng cho agent, liên kết mỗi commit với prompt, lượt gọi công cụ và lập luận của agent đó. `oh-my-hermes` đóng vai trò là lớp vận hành phía trên Hermes Agent, giúp phân tích vấn đề, chọn quy trình và thiết lập ranh giới bằng chứng rõ ràng cho các tác vụ.
- **Kiểm thử bảo mật tự động**: Cloudflare đóng góp `security-audit-skill`, một kỹ năng biến coding agent thành kiểm toán viên bảo mật qua 6 giai đoạn (từ trinh sát, săn lỗi, xác thực ứng viên đến báo cáo trung lập), vốn là nền tảng cho hệ thống phát hiện lỗ hổng nội bộ của hãng.

---

## Nguồn (8)
- [[2026-09-18_radar_wshobsonagents|wshobson/agents]] · [link](https://github.com/wshobson/agents)
- [[2026-09-18_radar_anthropicsknowledge-work-plugi|anthropics/knowledge-work-plugins]] · [link](https://github.com/anthropics/knowledge-work-plugins)
- [[2026-09-18_radar_cloudflaresecurity-audit-skill|cloudflare/security-audit-skill]] · [link](https://github.com/cloudflare/security-audit-skill)
- [[2026-09-17_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-09-17_radar_anthropicsclaude-plugins-offic|anthropics/claude-plugins-official]] · [link](https://github.com/anthropics/claude-plugins-official)
- [[2026-09-17_radar_Jeffallanclaude-skills|Jeffallan/claude-skills]] · [link](https://github.com/Jeffallan/claude-skills)
- [[2026-09-16_radar_rlaopeoh-my-hermes|rlaope/oh-my-hermes]] · [link](https://github.com/rlaope/oh-my-hermes)
- [[2026-09-15_radar_tech-leads-clubagent-skills|tech-leads-club/agent-skills]] · [link](https://github.com/tech-leads-club/agent-skills)

## Liên quan
- [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin]]