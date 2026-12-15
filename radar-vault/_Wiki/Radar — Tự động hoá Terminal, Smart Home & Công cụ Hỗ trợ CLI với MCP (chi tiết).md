---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-30
---

# Tự động hoá Terminal, Smart Home & Công cụ Hỗ trợ CLI với MCP — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hoá Terminal, Smart Home & Công cụ Hỗ trợ CLI với MCP]] · 4 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Mở rộng giao thức Model Context Protocol (MCP) và tự động hóa tác vụ:
- **davinci-resolve-mcp**: MCP server cho phép AI điều phối quy trình dựng phim, quản lý Media Pool, đặt review marker, chỉnh màu (grading), xử lý âm thanh Fairlight và Fusion trong DaVinci Resolve Studio.
- **[[Radar — Trợ lý AI desktop cục bộ, ứng dụng bàn làm việc và tự động hóa tác vụ|ha-mcp]]**: Component tích hợp vào Home Assistant thông qua HACS, chạy server MCP trực tiếp in-process cho phép LLM điều khiển các công tắc, đèn, kịch bản tự động hóa trong gia đình.
- **NyaTerm**: Remote terminal workspace viết bằng GPUI hỗ trợ SSH, Telnet, Serial, RDP, VNC. Tích hợp AI Assistant với 2 chế độ: Ask (giải thích output, lỗi) và Agent (vòng lặp observe-decide-run để tự chạy lệnh terminal có phân cấp độ [[Radar — Quản trị và an toàn AI|rủi ro]]).
- **[[Radar — Tự động hoá Terminal, Smart Home & Công cụ Hỗ trợ CLI với MCP|Microsoft Rewards Script]]**: Mã nguồn TypeScript/Playwright tự động chạy nhiệm vụ điểm thưởng hàng ngày, tìm kiếm di động/máy tính, điểm danh và gửi thông báo qua Discord/Telegram.

---

## Nguồn (4)
- [[2026-11-27_radar_samuelgurskydavinci-resolve-mc|samuelgursky/davinci-resolve-mcp]] · [link](https://github.com/samuelgursky/davinci-resolve-mcp)
- [[2026-11-03_radar_TheNetskyMicrosoft-Rewards-Scr|TheNetsky/Microsoft-Rewards-Script]] · [link](https://github.com/TheNetsky/Microsoft-Rewards-Script)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)