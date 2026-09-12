---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-09-12
status: draft
source_count: 6
---

# Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống]] · 6 nguồn · 🗓 2026-09-12

## Tổng hợp đầy đủ

- **Tích hợp CAD & Thiết kế 3D**:
  - `freecad-mcp` cho phép điều khiển phần mềm FreeCAD trực tiếp từ Claude Desktop để thiết kế các bộ phận cơ khí (như mặt bích, xe đồ chơi) từ bản vẽ 2D hoặc mô tả.
  - `pascalorg/editor` là trình chỉnh sửa kiến trúc 3D (React Three Fiber + WebGPU) tích hợp dịch vụ MCP chạy ngầm để kết nối với agent.
- **An ninh mạng & Tình báo lỗ hổng**:
  - `cve-mcp-server` cung cấp cho Claude 27 công cụ tình báo bảo mật trên 21 API (NVD, EPSS, CISA KEV, Shodan, VirusTotal), giúp tự động hóa việc đánh giá và tính điểm rủi ro của CVE.
  - `hexstrike-ai` là nền tảng tự động hóa pentest dựa trên MCP, cho phép AI agent chạy hơn 150 công cụ bảo mật để phát hiện lỗ hổng và săn lỗi nhận thưởng (bug bounty).
  - `spiderfoot` tự động hóa OSINT cho tình báo mối đe dọa và lập bản đồ bề mặt tấn công với hơn 200 mô-đun, tích hợp SQLite và giao diện web/CLI.
- **Điều khiển thiết bị**: `escrcpy` hỗ trợ hiển thị và điều khiển thiết bị Android trên máy tính, tích hợp tính năng "Copilot" (trợ lý AI dựa trên giao thức MCP) để điều khiển thiết bị thông minh bằng nhiều mô hình ngôn ngữ.

## Nguồn (6)
- [[2026-09-11_radar_smicallefspiderfoot|smicallef/spiderfoot]] · [link](https://github.com/smicallef/spiderfoot)
- [[2026-09-10_radar_viarotel-orgescrcpy|viarotel-org/escrcpy]] · [link](https://github.com/viarotel-org/escrcpy)
- [[2026-09-10_radar_neka-natfreecad-mcp|neka-nat/freecad-mcp]] · [link](https://github.com/neka-nat/freecad-mcp)
- [[2026-09-10_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-09-09_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)
