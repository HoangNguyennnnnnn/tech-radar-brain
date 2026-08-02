---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-02
---

# Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent]] · 9 nguồn · 🗓 2026-08-02

## Tổng hợp đầy đủ

- **Sự phát triển của giao thức MCP**: Model Context Protocol (MCP) đang nhanh chóng trở thành tiêu chuẩn kết nối ngữ cảnh giữa LLM và các công cụ bên ngoài. Phiên bản TypeScript SDK v2 (bài 36) đã chính thức được phát hành để hỗ trợ đặc tả MCP mới nhất (2026-07-28), tối ưu hóa thư viện cho cả máy chủ (server) và máy khách (client).
- **Tích hợp từ các nền tảng lớn**: 
  - **Figma** (bài 28) cung cấp [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent|Figma MCP]] server cho phép AI agent truy cập thông tin thiết kế, thậm chí vẽ và chỉnh sửa trực tiếp trên canvas (tính năng ghi canvas hiện miễn phí trong giai đoạn Beta).
  - **Directus** (bài 49) tích hợp MCP server gốc, giúp các AI agent tương tác trực tiếp với dữ liệu SQL thông qua phân quyền chi tiết.
  - **Google Stitch** (bài 55) ra mắt thư viện Stitch Design Skills tuân thủ tiêu chuẩn mở Agent Skills, tương thích với Claude Code, Cursor và Gemini CLI.
- **Quản lý bộ nhớ và kỹ năng chuyên biệt**:
  - **TencentDB Agent Memory** (bài 9) giải quyết bài toán mất ngữ cảnh bằng cách chuyển đổi hội thoại, tài liệu và mã nguồn thành 4 loại tài sản bộ nhớ dùng chung cho các agent.
  - **ext-apps** (bài 8) cung cấp đặc tả và SDK để xây dựng giao diện tương tác (biểu đồ, biểu mẫu) hiển thị trực tiếp trong Claude hoặc ChatGPT.
  - **Ứng dụng bảo mật**: Trail of Bits (bài 30) phát hành các kỹ năng kiểm thử hợp đồng thông minh và kiểm tra an toàn GitHub Actions. Dự án `reverse-skill` (bài 35) và `HexStrike AI` (bài 25) cung cấp các bộ công cụ tự động hóa pentest và dịch ngược mã nguồn dành riêng cho AI Agent.

---

## Nguồn (9)
- [[2026-08-02_radar_modelcontextprotocolext-apps|modelcontextprotocol/ext-apps]] · [link](https://github.com/modelcontextprotocol/ext-apps)
- [[2026-08-02_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)
- [[2026-08-02_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-08-02_radar_figmamcp-server-guide|figma/mcp-server-guide]] · [link](https://github.com/figma/mcp-server-guide)
- [[2026-08-02_radar_trailofbitsskills|trailofbits/skills]] · [link](https://github.com/trailofbits/skills)
- [[2026-08-02_radar_zhaoxuya520reverse-skill|zhaoxuya520/reverse-skill]] · [link](https://github.com/zhaoxuya520/reverse-skill)
- [[2026-08-01_radar_modelcontextprotocoltypescript|modelcontextprotocol/typescript-sdk]] · [link](https://github.com/modelcontextprotocol/typescript-sdk)
- [[2026-08-01_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-01_radar_google-labs-codestitch-skills|google-labs-code/stitch-skills]] · [link](https://github.com/google-labs-code/stitch-skills)