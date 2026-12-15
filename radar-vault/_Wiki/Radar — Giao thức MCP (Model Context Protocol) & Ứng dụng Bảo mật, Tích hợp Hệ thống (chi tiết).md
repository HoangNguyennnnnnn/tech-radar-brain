---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-13
---

# Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống]] · 9 nguồn · 🗓 2026-09-13

## Tổng hợp đầy đủ

# BẢN ĐÃ TÍCH HỢP

- **Tích hợp CAD & Thiết kế 3D**:
  - `freecad-mcp` cung cấp một máy chủ MCP cho phép điều khiển phần mềm FreeCAD trực tiếp từ Claude Desktop bằng ngôn ngữ tự nhiên để thiết kế các bộ phận cơ khí 3D (như mặt bích, xe đồ chơi) từ bản vẽ 2D hoặc mô tả.
  - `pascalorg/editor` là trình chỉnh sửa kiến trúc 3D (React Three Fiber + WebGPU) tích hợp dịch vụ MCP chạy ngầm để kết nối với agent.
- **An ninh mạng & Tình báo lỗ hổng**:
  - `cve-mcp-server` cung cấp cho Claude 27 công cụ tình báo bảo mật trên 21 API (NVD, EPSS, [[Radar — Tấn công Mạng AI và Giải pháp Phòng thủ Mạng tại Mỹ|CISA]] KEV, Shodan, VirusTotal), giúp tự động hóa việc đánh giá và tính điểm [[Radar — Quản trị và an toàn AI|rủi ro]] của [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|CVE]].
  - `hexstrike-ai` là nền tảng tự động hóa [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]] dựa trên MCP, cho phép [[AI Agent]] chạy hơn 150 công cụ bảo mật để phát hiện lỗ hổng và săn lỗi nhận thưởng (bug bounty).
  - `spiderfoot` tự động hóa OSINT cho tình báo mối đe dọa và lập bản đồ bề mặt tấn công với hơn 200 mô-đun, tích hợp SQLite và giao diện web/CLI.
- **Điều khiển thiết bị**: 
  - `escrcpy` hỗ trợ hiển thị và điều khiển thiết bị Android trên máy tính, tích hợp tính năng "Copilot" (trợ lý AI dựa trên giao thức MCP) hỗ trợ trò chuyện đa mô hình, thực hiện các lệnh điều khiển thiết bị thông minh bằng nhiều mô hình ngôn ngữ, kết hợp với tính năng kịch bản tự động hóa nhận diện hình ảnh trên màn hình.
- **Phân tích dữ liệu & Quản lý sản phẩm**:
  - `DataHub` giới thiệu tác nhân phân tích mã nguồn mở mới cho phép đặt câu hỏi bằng tiếng Anh để nhận về mã SQL và biểu đồ, đồng thời hỗ trợ kết nối trực tiếp Cursor, [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]] hoặc Cline qua giao thức MCP (`@acryldata/mcp-server-datahub`).
  - `PostHog` tích hợp MCP để cung cấp toàn bộ ngữ cảnh sản phẩm (lỗi, hành vi người dùng, log) cho các tác nhân AI tự chẩn đoán và sửa lỗi.
- **Quản lý quan hệ khách hàng (CRM)**:
  - `DeskcommCRM` là giải pháp CRM tự lưu trữ (self-hosted) thay thế cho Kommo hay Intercom. Hệ thống tích hợp sẵn các tác nhân AI tự động chăm sóc, phân loại và bán hàng qua WhatsApp (thông qua WAHA), hỗ trợ đa khách thuê (multi-tenant) và sẵn sàng kết nối MCP.

## Nguồn (9)
- [[2026-09-13_radar_datahub-projectdatahub|datahub-project/datahub]] · [link](https://github.com/datahub-project/datahub)
- [[2026-09-13_radar_melgarafaelDeskcommCRM|melgarafael/DeskcommCRM]] · [link](https://github.com/melgarafael/DeskcommCRM)
- [[2026-09-10_radar_viarotel-orgescrcpy|viarotel-org/escrcpy]] · [link](https://github.com/viarotel-org/escrcpy)
- [[2026-09-10_radar_neka-natfreecad-mcp|neka-nat/freecad-mcp]] · [link](https://github.com/neka-nat/freecad-mcp)
- [[2026-09-10_radar_PostHogposthog|PostHog/posthog]] · [link](https://github.com/PostHog/posthog)
- [[2026-09-11_radar_smicallefspiderfoot|smicallef/spiderfoot]] · [link](https://github.com/smicallef/spiderfoot)
- [[2026-09-10_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-09-09_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)