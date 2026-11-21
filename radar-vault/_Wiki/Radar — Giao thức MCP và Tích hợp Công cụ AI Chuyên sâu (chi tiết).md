---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-13'
---

# Giao thức MCP và Tích hợp Công cụ AI Chuyên sâu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP và Tích hợp Công cụ AI Chuyên sâu]] · 4 nguồn · 🗓 2026-09-09

## Tổng hợp đầy đủ

- **Thiết kế kỹ thuật và 3D**: `Konnect` là một plugin gốc cho KiCAD 10 viết bằng Rust, cung cấp 221 công cụ (sơ đồ mạch, bố cục PCB, định tuyến, ERC/DRC) cho Claude hoặc các LLM khác thông qua giao thức MCP. Dự án còn tích hợp `Nimrod` để nghiên cứu linh kiện thời gian thực. `Blender-MCP` cho phép kết nối Blender với bất kỳ LLM nào để dựng hình và thao tác 3D bằng câu lệnh thông qua công cụ `uvx`. `Pascal Editor` là trình biên tập kiến trúc 3D xây dựng bằng React Three Fiber và WebGPU, hỗ trợ dịch vụ MCP được xác thực để kết nối với các AI Agent.
- **An ninh mạng**: `CVE MCP Server` là một máy chủ MCP cấp sản xuất (production-grade) cung cấp cho Claude 28 công cụ bảo mật trên 24 nguồn dữ liệu (NVD, EPSS, CISA KEV, Shodan, VirusTotal, v.v.). Công cụ này sử dụng bộ điều phối `triage_cve` để phân tích và đưa ra khuyến nghị vá lỗi bảo mật tự động chỉ với một câu hỏi.

## Nguồn (4)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)
- [[2026-09-09_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-09-08_radar_mixelpixxKonnect|mixelpixx/Konnect]] · [link](https://github.com/mixelpixx/Konnect)
- [[2026-09-08_radar_ahujasidblender-mcp|ahujasid/blender-mcp]] · [link](https://github.com/ahujasid/blender-mcp)

## Liên quan
- [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống]]