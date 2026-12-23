---
aliases:
- OpenShell
- Corsair
- wigolo
- Crawl4AI
- Model Context Protocol
- HexStrike AI
- CVE MCP Server
- FreeCAD MCP
- Pascal Editor
- METATRON
source_count: 13
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-09-19
---

# Giao thức MCP & Bảo mật cho AI Agent

> 📄 Thông tin · 13 nguồn · 🗓 🔄 Cập nhật 2026-09-19

## Điểm chính

- Giao thức [[Radar — Các tiến bộ công nghệ, ứng dụng AI mới và hoạt động gọi vốn|Model Context Protocol]] ([[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]) trở thành tiêu chuẩn kết nối dữ liệu giữa [[AI Agent]] và các công cụ bên ngoài.
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|OpenShell]] ([[NVIDIA]]) cung cấp môi trường thực thi [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|sandbox]] an toàn cho [[AI Agent]] tự trị bằng chính sách YAML.
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|Corsair]] đóng vai trò là lớp tích hợp hợp nhất, kiểm soát quyền truy cập và yêu cầu phê duyệt từ người dùng trước khi Agent thực hiện hành động nhạy cảm.
- Các công cụ như DBX (quản lý [[Radar — Nền tảng & Công cụ quản trị doanh nghiệp|database]]) và [[Radar — Khai thác dữ liệu Web, Tìm kiếm & RAG thế hệ mới|wigolo]] (tìm kiếm/cào web cục bộ) tích hợp sẵn [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]] để Agent dễ dàng truy vấn dữ liệu trực tiếp.
- Giao thức MCP (Model Context Protocol) ngày càng phổ biến, cho phép [[AI Agent]] tương tác trực tiếp với các phần mềm chuyên dụng.
- [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|FreeCAD MCP]] cho phép [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]] điều khiển trực tiếp phần mềm thiết kế CAD 3D FreeCAD để vẽ các chi tiết kỹ thuật từ bản vẽ 2D hoặc mô tả.
- HexStrike AI và [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|CVE MCP Server]] tích hợp hàng trăm công cụ bảo mật (NVD, [[Radar — Bảo mật thông tin, Kiểm thử xâm nhập & An toàn dữ liệu|Shodan]], VirusTotal) giúp [[AI Agent]] tự động hóa việc kiểm thử xâm nhập và phân tích [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|lỗ hổng bảo mật]].
- METATRON là trợ lý kiểm thử xâm nhập chạy hoàn toàn cục bộ trên Linux (Parrot OS) kết hợp mô hình AI metatron-qwen qua Ollama.
- Trình chỉnh sửa kiến trúc 3D Pascal Editor tích hợp dịch vụ MCP chạy ngầm để [[AI Agent]] có thể tương tác và dựng hình.
- Trình điều khiển Android [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Escrcpy]] tích hợp tính năng Copilot dựa trên giao thức MCP để điều khiển thiết bị di động bằng AI.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giao thức MCP & Bảo mật cho AI Agent (chi tiết)|Giao thức MCP & Bảo mật cho AI Agent — chi tiết]]

## Nguồn (13)
- [[2026-07-23_radar_unclecodecrawl4ai|unclecode/crawl4ai]] · [link](https://github.com/unclecode/crawl4ai)
- [[2026-07-23_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-23_radar_every-appopen-seo|every-app/open-seo]] · [link](https://github.com/every-app/open-seo)
- [[2026-07-23_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-07-23_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-07-23_radar_KnockOutEZwigolo|KnockOutEZ/wigolo]] · [link](https://github.com/KnockOutEZ/wigolo)
- [[2026-07-23_radar_AstrBotDevsAstrBot|AstrBotDevs/AstrBot]] · [link](https://github.com/AstrBotDevs/AstrBot)
- [[2026-09-10_radar_viarotel-orgescrcpy|viarotel-org/escrcpy]] · [link](https://github.com/viarotel-org/escrcpy)
- [[2026-09-10_radar_neka-natfreecad-mcp|neka-nat/freecad-mcp]] · [link](https://github.com/neka-nat/freecad-mcp)
- [[2026-09-10_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-09-09_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)
- [[2026-09-08_radar_sooryathejasMETATRON|sooryathejas/METATRON]] · [link](https://github.com/sooryathejas/METATRON)

## Liên quan
- [[Radar — Khung phát triển và Giao thức kết nối AI Agent]]
- [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent]]
- [[Radar — Kỹ năng Agent, Giao thức MCP và Tích hợp công cụ]]
- [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)]]
- [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)]]
- [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn]]
- [[Radar — Nghiên cứu & Khung phát triển AI Agent]]
- [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents) (chi tiết)]]
- [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)]]
- [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)]]
- [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent]]