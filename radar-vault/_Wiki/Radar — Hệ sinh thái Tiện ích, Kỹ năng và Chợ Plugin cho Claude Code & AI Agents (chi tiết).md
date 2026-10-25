---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-25
---

# Hệ sinh thái Tiện ích, Kỹ năng và Chợ Plugin cho Claude Code & AI Agents — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Tiện ích, Kỹ năng và Chợ Plugin cho Claude Code & AI Agents]] · 7 nguồn · 🗓 2026-08-25

## Tổng hợp đầy đủ

- **Composio**: Cung cấp SDK (hỗ trợ cả TypeScript và Python) và CLI giúp trang bị cho [[AI Agent]] hơn 1000 bộ công cụ được xác thực trước, quản lý phiên làm việc theo từng người dùng, cơ chế kích hoạt (triggers) và môi trường sandbox để chuyển đổi ý định của người dùng thành hành động thực tế trên các ứng dụng.
- **Chợ ứng dụng và Kỹ năng**: 
  - `buildwithclaude` là một trung tâm khám phá tích hợp hơn 20.000 plugin cộng đồng, 4.500 máy chủ MCP và 1.100 chợ plugin khác nhau, phân loại rõ ràng thành Agents, Commands, Hooks và Skills.
  - `awesome-agent-skills` tập hợp hơn 1000 kỹ năng thực tế được chọn lọc từ các đội ngũ kỹ thuật hàng đầu (Anthropic, Google Labs, Vercel, Stripe, Cloudflare...) tương thích với nhiều dòng CLI agent.
  - `claude-plugins-community` là kho lưu trữ chỉ đọc (mirror) chính thức của Anthropic, tự động cập nhật hàng đêm các plugin đã qua kiểm duyệt an ninh tự động từ cổng đăng ký của hãng.
- **Tối ưu hóa hành vi Agent**:
  - `book-to-skill` giải quyết vấn đề lãng phí token bằng cách phân tích các tài liệu kỹ thuật/sách PDF dày thành cấu trúc kỹ năng gọn nhẹ cho Claude Code hoặc Copilot CLI, giúp giảm từ 24x đến 51x lượng token tiêu thụ so với việc nạp cả cuốn sách vào ngữ cảnh.
  - `andrej-karpathy-skills` cung cấp một file `CLAUDE.md` duy nhất dựa trên các quan sát của Andrej Karpathy về lỗi lập trình của LLM (như tự ý đưa ra giả định sai, viết code quá phức tạp, tự ý xóa comment/code không hiểu rõ). File này định hướng agent tuân thủ 4 nguyên tắc: Suy nghĩ trước khi code, Ưu tiên sự đơn giản, Thay đổi mang tính phẫu thuật (chỉ sửa đúng chỗ cần thiết), và Thực thi hướng mục tiêu (viết test trước).

---

## Nguồn (7)
- [[2026-08-25_radar_ComposioHQcomposio|ComposioHQ/composio]] · [link](https://github.com/ComposioHQ/composio)
- [[2026-08-24_radar_virgiliojr94book-to-skill|virgiliojr94/book-to-skill]] · [link](https://github.com/virgiliojr94/book-to-skill)
- [[2026-08-24_radar_davila7claude-code-templates|davila7/claude-code-templates]] · [link](https://github.com/davila7/claude-code-templates)
- [[2026-08-24_radar_davepoonbuildwithclaude|davepoon/buildwithclaude]] · [link](https://github.com/davepoon/buildwithclaude)
- [[2026-08-24_radar_VoltAgentawesome-agent-skills|VoltAgent/awesome-agent-skills]] · [link](https://github.com/VoltAgent/awesome-agent-skills)
- [[2026-08-23_radar_anthropicsclaude-plugins-commu|anthropics/claude-plugins-community]] · [link](https://github.com/anthropics/claude-plugins-community)
- [[2026-08-23_radar_multica-aiandrej-karpathy-skil|multica-ai/andrej-karpathy-skills]] · [link](https://github.com/multica-ai/andrej-karpathy-skills)