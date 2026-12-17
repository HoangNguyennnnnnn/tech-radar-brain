---
source_count: 13
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-19
---

# Giao thức MCP & Bảo mật cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP & Bảo mật cho AI Agent]] · 13 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **[[Radar — Giao thức MCP & Bảo mật cho AI Agent|OpenShell]] (42)**: Dự án của [[NVIDIA]] cung cấp runtime an toàn, [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] cho [[AI Agent]] tự trị. Sử dụng môi trường [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|sandbox]] ([[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]], Podman, [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)|MicroVM]]) và chính sách YAML để ngăn chặn rò rỉ dữ liệu, truy cập file trái phép hoặc hoạt động mạng không kiểm soát.
- **Corsair (30)**: Lớp tích hợp hợp nhất cho phép Agent kết nối an toàn với các ứng dụng (như Google Drive, Gmail) mà không cần thấy thông tin đăng nhập. Corsair sẽ chặn các hành động nhạy cảm (như gửi email) và gửi yêu cầu phê duyệt đến người dùng trước khi thực thi.
- **DBX (9)**: Trình quản lý cơ sở dữ liệu siêu nhẹ (20 MB, không cần Java/Python/Chromium) hỗ trợ hơn 70 loại [[Radar — Nền tảng & Công cụ quản trị doanh nghiệp|database]], tích hợp sẵn AI trợ lý và [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]] Server để các [[AI Agent]] (Claude Code, Cursor, Windsurf) có thể truy vấn trực tiếp.
- **wigolo (44)**: Công cụ tìm kiếm, cào và nghiên cứu web cục bộ qua MCP cho [[AI Agent]], hoạt động không cần API key hay điện toán đám mây, lưu trữ hoàn toàn tại thư mục cục bộ `~/.wigolo/`.
- **Crawl4AI (1)**: Công cụ cào và trích xuất dữ liệu web mã nguồn mở, tối ưu cho LLM (chuyển đổi web thành Markdown sạch cho RAG và agent). Phiên bản v0.9.2 sửa lỗi rò rỉ bộ nhớ, v0.9.0 bảo mật máy chủ Docker API theo mặc định, và v0.8.7 vá các [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] nghiêm trọng (RCE, SSRF, bypass xác thực).
- **open-seo (26)**: Giải pháp thay thế mã nguồn mở cho Semrush/[[Radar — Chiến Lược Tối Ưu Hóa Hiển Thị Brand và SEO Trong Kỷ Nguyên Tìm Kiếm AI|Ahrefs]], hỗ trợ [[Radar — Giao thức MCP & Bảo mật cho AI Agent|MCP]] server và [[Radar — Tối ưu hóa và Công cụ bổ trợ cho AI Coding Agent|Agent Skills]] để các [[AI Agent]] như [[Radar — Hệ sinh thái AI Agent & Khung điều phối cho Lập trình|Claude Code]] tự động thực hiện các tác vụ [[Radar — Cập nhật Thuật toán Tìm kiếm Google và Tỉ lệ Nhấp chuột của AI Overview|SEO]] (nghiên cứu từ khóa, theo dõi thứ hạng, kiểm tra trang web).
- **[[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|AstrBot]] (49)**: Khung phát triển chatbot AI tích hợp nhiều nền tảng nhắn tin (WeChat, Telegram, Slack), hỗ trợ MCP, sandbox an toàn cho việc thực thi code/shell và [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|nén ngữ cảnh]] tự động.
---
- **[[Radar — Giao thức MCP & Bảo mật cho AI Agent|FreeCAD MCP]]**: Một máy chủ MCP cho phép kết nối [[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]] với phần mềm [[Radar — Công cụ Phát triển & Nền tảng Hệ thống|CAD]] mã nguồn mở FreeCAD. Người dùng có thể yêu cầu AI thiết kế các bộ phận cơ khí phức tạp (như mặt bích, xe đồ chơi) trực tiếp bằng ngôn ngữ tự nhiên hoặc bằng cách tải lên bản vẽ 2D làm đầu vào.
- **HexStrike AI MCP Agents (v6.0)**: Nền tảng tự động hóa an ninh mạng do OTT Cybersecurity phát triển. Hệ thống sở hữu kiến trúc đa tác nhân (12+ tác nhân chuyên biệt như BugBounty Agent, CTF Solver Agent) có khả năng tự động vận hành hơn 150 công cụ bảo mật thực tế để dò quét lỗ hổng và thực hiện pentest tự động.
- **CVE MCP Server**: Cung cấp cho Claude 28 công cụ bảo mật kết nối tới 24 API nguồn dữ liệu tình báo (như NVD, EPSS, CISA KEV, Shodan, VirusTotal). Thay vì phải tra cứu thủ công trên hàng chục tab trình duyệt, AI có thể tự động truy vấn song song, tính toán điểm [[Radar — Quản trị và an toàn AI|rủi ro]] tổng hợp và đưa ra khuyến nghị vá lỗi kèm bằng chứng xác thực chỉ qua một câu hỏi.
- **[[Radar — Giao thức MCP & Bảo mật cho AI Agent|METATRON]]**: Trợ lý [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]] CLI chạy offline 100% trên hệ điều hành Parrot OS. Công cụ tự động chạy các lệnh trinh sát (nmap, whois, curl, dig, nikto), lưu kết quả vào cơ sở dữ liệu MariaDB, và sử dụng mô hình ngôn ngữ lớn cục bộ (metatron-qwen qua Ollama) để phân tích, đề xuất khai thác lỗ hổng và xuất báo cáo định dạng PDF/HTML.
- **Pascal Editor**: Trình thiết kế kiến trúc 3D xây dựng trên React Three Fiber và WebGPU. Khi khởi chạy cục bộ qua CLI, hệ thống sẽ tự động kích hoạt một dịch vụ MCP chạy ngầm, cho phép các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] kết nối và trực tiếp can thiệp vào việc dựng hình, sắp xếp không gian 3D.
- **[[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Escrcpy]]**: Công cụ hiển thị và điều khiển thiết bị Android bằng giao diện đồ họa (dựa trên scrcpy). Phiên bản mới tích hợp tính năng Copilot chạy trên giao thức MCP, hỗ trợ trò chuyện đa mô hình để điều khiển thiết bị thông minh, đi kèm khả năng tự động hóa quy trình bằng nhận diện hình ảnh trên màn hình.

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