---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-11
---

# Giao thức MCP & Công cụ bảo mật/chuyên dụng cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP & Công cụ bảo mật-chuyên dụng cho AI Agent]] · 6 nguồn · 🗓 2026-09-11

## Tổng hợp đầy đủ

- **[[Radar — Giao thức MCP & Công cụ bảo mật-chuyên dụng cho AI Agent|FreeCAD MCP]]**: Một máy chủ MCP cho phép kết nối [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]] với phần mềm CAD mã nguồn mở FreeCAD. Người dùng có thể yêu cầu AI thiết kế các bộ phận cơ khí phức tạp (như mặt bích, xe đồ chơi) trực tiếp bằng ngôn ngữ tự nhiên hoặc bằng cách tải lên bản vẽ 2D làm đầu vào.
- **HexStrike AI MCP Agents (v6.0)**: Nền tảng tự động hóa an ninh mạng do OTT Cybersecurity phát triển. Hệ thống sở hữu kiến trúc đa tác nhân (12+ tác nhân chuyên biệt như BugBounty Agent, CTF Solver Agent) có khả năng tự động vận hành hơn 150 công cụ bảo mật thực tế để dò quét lỗ hổng và thực hiện pentest tự động.
- **CVE MCP Server**: Cung cấp cho Claude 28 công cụ bảo mật kết nối tới 24 API nguồn dữ liệu tình báo (như NVD, EPSS, CISA KEV, Shodan, VirusTotal). Thay vì phải tra cứu thủ công trên hàng chục tab trình duyệt, AI có thể tự động truy vấn song song, tính toán điểm rủi ro tổng hợp và đưa ra khuyến nghị vá lỗi kèm bằng chứng xác thực chỉ qua một câu hỏi.
- **[[Radar — Giao thức MCP & Công cụ bảo mật-chuyên dụng cho AI Agent|METATRON]]**: Trợ lý [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]] CLI chạy offline 100% trên hệ điều hành Parrot OS. Công cụ tự động chạy các lệnh trinh sát (nmap, whois, curl, dig, nikto), lưu kết quả vào cơ sở dữ liệu MariaDB, và sử dụng mô hình ngôn ngữ lớn cục bộ (metatron-qwen qua Ollama) để phân tích, đề xuất khai thác lỗ hổng và xuất báo cáo định dạng PDF/HTML.
- **Pascal Editor**: Trình thiết kế kiến trúc 3D xây dựng trên React Three Fiber và WebGPU. Khi khởi chạy cục bộ qua CLI, hệ thống sẽ tự động kích hoạt một dịch vụ MCP chạy ngầm, cho phép các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] kết nối và trực tiếp can thiệp vào việc dựng hình, sắp xếp không gian 3D.
- **[[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Escrcpy]]**: Công cụ hiển thị và điều khiển thiết bị Android bằng giao diện đồ họa (dựa trên scrcpy). Phiên bản mới tích hợp tính năng Copilot chạy trên giao thức MCP, hỗ trợ trò chuyện đa mô hình để điều khiển thiết bị thông minh, đi kèm khả năng tự động hóa quy trình bằng nhận diện hình ảnh trên màn hình.

---

## Nguồn (6)
- [[2026-09-10_radar_viarotel-orgescrcpy|viarotel-org/escrcpy]] · [link](https://github.com/viarotel-org/escrcpy)
- [[2026-09-10_radar_neka-natfreecad-mcp|neka-nat/freecad-mcp]] · [link](https://github.com/neka-nat/freecad-mcp)
- [[2026-09-10_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-09-09_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)
- [[2026-09-08_radar_sooryathejasMETATRON|sooryathejas/METATRON]] · [link](https://github.com/sooryathejas/METATRON)