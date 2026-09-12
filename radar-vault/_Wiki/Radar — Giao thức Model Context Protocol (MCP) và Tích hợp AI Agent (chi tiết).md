---
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-12'
---

# Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent]] · 13 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ đã được tích hợp đầy đủ thông tin mới theo đúng các nguyên tắc yêu cầu:

- **Sự phát triển của giao thức MCP**: Model Context Protocol (MCP) đang nhanh chóng trở thành tiêu chuẩn kết nối ngữ cảnh giữa LLM và các công cụ bên ngoài. Phiên bản TypeScript SDK v2 (bài 36) đã chính thức được phát hành để hỗ trợ đặc tả MCP mới nhất (2026-07-28), tối ưu hóa thư viện cho cả máy chủ (server) và máy khách (client). Phiên bản đặc tả mới này đi kèm các gói `@modelcontextprotocol/server` và `@modelcontextprotocol/client`, hỗ trợ đa dạng môi trường chạy bao gồm Node.js, [[Radar — Công cụ phát triển & Quản lý môi trường lập trình|Bun]] và [[Radar — Thư viện lập trình & Framework cốt lõi|Deno]].
- **Tích hợp từ các nền tảng lớn**: 
  - **Figma** (bài 28): Cung cấp [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent|Figma MCP]] server cho phép AI agent truy cập thông tin thiết kế trực tiếp để chuyển đổi file thiết kế Figma thành mã nguồn, thậm chí vẽ và chỉnh sửa trực tiếp trên canvas. Tính năng ghi canvas (write to canvas) hiện đang thử nghiệm miễn phí trong giai đoạn Beta (có giới hạn cuộc gọi theo gói tài khoản).
  - **Directus** (bài 49): Tích hợp MCP server gốc, giúp các AI agent tương tác trực tiếp với dữ liệu SQL thông qua phân quyền chi tiết.
  - **Google Stitch** (bài 55): Ra mắt thư viện Stitch Design Skills tuân thủ tiêu chuẩn mở Agent Skills, tương thích với Claude Code, Cursor và Gemini CLI.
  - **Google Workspace CLI (`gws`)**: Hỗ trợ hơn 40 kỹ năng AI Agent, tự động xây dựng giao diện dòng lệnh động từ Google Discovery Service để tương tác với các dịch vụ như Drive, Gmail, Calendar, v.v.
- **Quản lý bộ nhớ và kỹ năng chuyên biệt**:
  - **TencentDB Agent Memory** (bài 9): Giải quyết bài toán mất ngữ cảnh bằng cách chuyển đổi hội thoại, tài liệu và mã nguồn thành 4 loại tài sản bộ nhớ dùng chung cho các agent.
  - **[[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent|ext-apps]]** (bài 8) & **[[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent|MCP Apps]]**: Cung cấp đặc tả và SDK để xây dựng giao diện tương tác (biểu đồ, biểu mẫu, bảng điều khiển) hiển thị trực tiếp (inline) trong các trình chat AI như Claude hoặc ChatGPT. Dự án [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp AI Agent|MCP Apps]] đi kèm 4 kỹ năng tự động hóa để tạo, di chuyển hoặc tích hợp UI vào máy chủ MCP hiện có.
  - **Bộ kỹ năng nội địa k-skill**: Bộ kỹ năng tối ưu cho người dùng Hàn Quốc, cho phép AI Agent thực hiện các tác vụ nội địa như đặt vé tàu SRT/KTX, tra cứu kết quả xổ số, tìm kiếm lưu trữ KakaoTalk trên macOS, kiểm tra tình trạng tắc nghẽn tại Seoul mà không cần thêm lớp API trung gian.
  - **Ứng dụng bảo mật**: 
    - **Trail of Bits** (bài 30): Phát hành các kỹ năng kiểm thử hợp đồng thông minh và kiểm tra an toàn GitHub Actions. Đây đồng thời là chợ ứng dụng kỹ năng dành cho Claude Code tập trung vào nghiên cứu bảo mật, phát hiện lỗ hổng và kiểm toán mã nguồn (đặc biệt là bảo mật hợp đồng thông minh trên 6 blockchain khác nhau).
    - **`reverse-skill`** (bài 35): Cung cấp bộ công cụ tự động hóa pentest và dịch ngược mã nguồn dành riêng cho AI Agent.
    - **`HexStrike AI`** (bài 25): Cung cấp máy chủ MCP bảo mật nâng cao (HexStrike AI MCP Agents) tích hợp hơn 150 công cụ an ninh mạng và 12 agent tự trị phục vụ pentest, săn lỗi nhận thưởng (bug bounty) và giải CTF.

## Nguồn (13)
- [[2026-08-03_radar_rohitg00agentmemory|rohitg00/agentmemory]] · [link](https://github.com/rohitg00/agentmemory)
- [[2026-08-03_radar_Zipstackunstract|Zipstack/unstract]] · [link](https://github.com/Zipstack/unstract)
- [[2026-08-03_radar_NomaDamask-skill|NomaDamas/k-skill]] · [link](https://github.com/NomaDamas/k-skill)
- [[2026-08-02_radar_trailofbitsskills|trailofbits/skills]] · [link](https://github.com/trailofbits/skills)
- [[2026-08-02_radar_zhaoxuya520reverse-skill|zhaoxuya520/reverse-skill]] · [link](https://github.com/zhaoxuya520/reverse-skill)
- [[2026-08-02_radar_modelcontextprotocolext-apps|modelcontextprotocol/ext-apps]] · [link](https://github.com/modelcontextprotocol/ext-apps)
- [[2026-08-02_radar_googleworkspacecli|googleworkspace/cli]] · [link](https://github.com/googleworkspace/cli)
- [[2026-08-02_radar_figmamcp-server-guide|figma/mcp-server-guide]] · [link](https://github.com/figma/mcp-server-guide)
- [[2026-08-02_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-08-01_radar_modelcontextprotocoltypescript|modelcontextprotocol/typescript-sdk]] · [link](https://github.com/modelcontextprotocol/typescript-sdk)
- [[2026-08-02_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)
- [[2026-08-01_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-01_radar_google-labs-codestitch-skills|google-labs-code/stitch-skills]] · [link](https://github.com/google-labs-code/stitch-skills)

## Liên quan
- [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống]]
- [[Radar — Giao thức MCP và Tích hợp Công cụ AI Chuyên sâu]]