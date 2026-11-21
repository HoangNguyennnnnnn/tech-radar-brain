---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-18'
---

# Hệ sinh thái AI Agent & Công cụ tối ưu hóa Claude Code / Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Công cụ tối ưu hóa Claude Code - Coding Agent]] · 15 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Sự phát triển của Claude Code và hệ sinh thái bổ trợ**: Anthropic thúc đẩy mạnh mẽ hệ sinh thái xung quanh Claude Code và Claude Cowork. Dự án `claude-plugins-community` (17) đóng vai trò là chợ ứng dụng plugin được đồng bộ hàng đêm từ quy trình kiểm duyệt của Anthropic. Bên cạnh đó, `awesome-claude-skills` (16) tổng hợp hơn 1000 kỹ năng thực tế cho Claude, tích hợp qua Composio MCP Gateway để kết nối với hơn 1000 ứng dụng doanh nghiệp (Slack, Gmail, Jira).
- **Model Context Protocol (MCP)**: Kho lưu trữ `modelcontextprotocol/servers` (3) cung cấp các triển khai tham chiếu cho MCP bằng nhiều ngôn ngữ (Python, Go, Java, Rust, TypeScript, v.v.), giúp LLM truy cập an toàn vào công cụ và dữ liệu.
- **Tối ưu hóa dung lượng ngữ cảnh và chi phí**:
  - `Context Mode` (28) giải quyết vấn đề tràn cửa sổ ngữ cảnh bằng cách sandbox đầu ra của công cụ (giảm 98% dung lượng từ 315 KB xuống 5.4 KB) và lưu trữ lịch sử phiên làm việc trong SQLite.
  - `RTK` (47) là một proxy CLI viết bằng Rust giúp lọc và nén đầu ra của các lệnh terminal phổ biến (ls, cat, git, cargo test) trước khi gửi tới LLM, cắt giảm 60-90% lượng token tiêu thụ.
  - `ECC` (53) tối ưu hóa hiệu năng harness cho Claude Code, Codex, Opencode thông qua quản lý kỹ năng, bản năng và bộ nhớ.
- **Tự động hóa trình duyệt và tương tác web**:
  - `Browser Harness` (11) kết nối LLM trực tiếp với trình duyệt thật qua websocket CDP, cho phép agent tự viết helper để hoàn thành tác vụ.
  - `Agent Reach` (12) cung cấp CLI giúp [[AI Agent]] đọc và tìm kiếm trên Twitter, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu mà không tốn phí API.
- **Các công cụ và khung phát triển khác**:
  - `NocoBase` (2) kết hợp AI và nền tảng no-code để xây dựng hệ thống doanh nghiệp nhanh chóng.
  - `Google ADK Samples` (29) cung cấp các công thức mẫu xây dựng agent bằng Agent Development Kit.
  - `Claude Quickstarts` (33) hướng dẫn xây dựng ứng dụng hỗ trợ khách hàng, phân tích tài chính và điều khiển máy tính (Computer Use).
  - `Salesforce Skills Library` (41) cung cấp bộ kỹ năng tối ưu cho Agentforce Vibes.
  - `AI Job Search` (46) là khung ứng dụng tìm việc tự động chạy trên Claude Code để đánh giá tin tuyển dụng, viết CV và thư xin việc.
  - `Magnitude` (59) là agent mã nguồn mở chạy hoàn toàn ngoại tuyến (offline) và riêng tư trên phần cứng cục bộ, tự động đề xuất mô hình phù hợp với cấu hình máy.

## Nguồn (15)
- [[2026-08-23_radar_nocobasenocobase|nocobase/nocobase]] · [link](https://github.com/nocobase/nocobase)
- [[2026-08-23_radar_modelcontextprotocolservers|modelcontextprotocol/servers]] · [link](https://github.com/modelcontextprotocol/servers)
- [[2026-08-23_radar_browser-usebrowser-harness|browser-use/browser-harness]] · [link](https://github.com/browser-use/browser-harness)
- [[2026-08-23_radar_PanniantongAgent-Reach|Panniantong/Agent-Reach]] · [link](https://github.com/Panniantong/Agent-Reach)
- [[2026-08-23_radar_ComposioHQawesome-claude-skill|ComposioHQ/awesome-claude-skills]] · [link](https://github.com/ComposioHQ/awesome-claude-skills)
- [[2026-08-23_radar_anthropicsclaude-plugins-commu|anthropics/claude-plugins-community]] · [link](https://github.com/anthropics/claude-plugins-community)
- [[2026-08-23_radar_multica-aiandrej-karpathy-skil|multica-ai/andrej-karpathy-skills]] · [link](https://github.com/multica-ai/andrej-karpathy-skills)
- [[2026-08-22_radar_ruvnetruflo|ruvnet/ruflo]] · [link](https://github.com/ruvnet/ruflo)
- [[2026-08-22_radar_mksglucontext-mode|mksglu/context-mode]] · [link](https://github.com/mksglu/context-mode)
- [[2026-08-22_radar_googleadk-samples|google/adk-samples]] · [link](https://github.com/google/adk-samples)
- [[2026-08-22_radar_anthropicsclaude-quickstarts|anthropics/claude-quickstarts]] · [link](https://github.com/anthropics/claude-quickstarts)
- [[2026-08-22_radar_forcedotcomsf-skills|forcedotcom/sf-skills]] · [link](https://github.com/forcedotcom/sf-skills)
- [[2026-08-22_radar_Alishahryar1free-claude-code|Alishahryar1/free-claude-code]] · [link](https://github.com/Alishahryar1/free-claude-code)
- [[2026-08-22_radar_MadsLorentzenai-job-search|MadsLorentzen/ai-job-search]] · [link](https://github.com/MadsLorentzen/ai-job-search)
- [[2026-08-21_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)

## Liên quan
- [[Radar — Plugin và Kỹ năng (Skills) tối ưu hóa cho Coding Agent]]
- [[Radar — Hệ sinh thái Tiện ích, Kỹ năng và Chợ Plugin cho Claude Code & AI Agents]]