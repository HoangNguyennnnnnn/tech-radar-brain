---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-20
---

# Môi trường Workspace & CLI Đa tác vụ cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường Workspace & CLI Đa tác vụ cho AI Agent]] · 7 nguồn · 🗓 2026-10-20

## Tổng hợp đầy đủ

Sự phát triển của các công cụ điều phối và môi trường làm việc (workspace) dành cho [[AI Agent]]:
- **LibreChat (v0.8.8)**: Bản nâng cấp ChatGPT clone nguồn mở cập nhật API quản lý Agent qua định danh OIDC, hỗ trợ phân quyền kiểm tra file, chạy lệnh Bash, tùy chỉnh quyền Ask/Allow/Deny đối với thao tác ghi file.
- **Ghostex**: Workspace native chạy trên Rust và GPUI dành cho lập trình viên quản lý nhiều agent cùng lúc (Claude Code, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Grok, Cursor). Hỗ trợ đồng bộ với ứng dụng [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|iOS]]/Android qua Tailscale/Easy Connect, xem sơ đồ Excalidraw, chỉnh sửa [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] và lưu phiên làm việc qua các lần khởi động lại.
- **[[Radar — Môi trường Workspace & CLI Đa tác vụ cho AI Agent|PilotDeck]] 2.0**: Nền tảng năng suất agent nguồn mở dựa trên khái niệm "WorkSpace", hỗ trợ giữ bối cảnh nhiệm vụ chạy thời gian dài (trên 2.000 tương tác), cung cấp sẵn các kỹ năng xử lý văn phòng Word/Excel/PPT chất lượng cao.
- **OpenClaude & oh-my-claudecode**: OpenClaude là CLI hỗ trợ kết nối nhiều nhà cung cấp mô hình (OpenAI API, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Ollama, Codex) giữ nguyên quy trình làm việc CLI. Trong khi đó, oh-my-claudecode đóng vai trò lớp điều phối đa agent cho Claude Code.
- **Cindy & Rakazo**: Cindy cung cấp ứng dụng desktop/mobile nguồn mở cho phép chuyển đổi linh hoạt giữa các harness (Claude Code, Codex) và model trong cùng một tác vụ. Rakazo mang đến giải pháp tự host mã nguồn mở thay thế cho Grok Bot hay Meta Muse trên nền tảng web, Electron và di động.

---

## Nguồn (7)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-19_radar_maddadaGhostex|maddada/Ghostex]] · [link](https://github.com/maddada/Ghostex)
- [[2026-10-19_radar_OpenBMBPilotDeck|OpenBMB/PilotDeck]] · [link](https://github.com/OpenBMB/PilotDeck)
- [[2026-10-19_radar_elie222rakazo|elie222/rakazo]] · [link](https://github.com/elie222/rakazo)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)
- [[2026-10-12_radar_Yeachan-Heooh-my-claudecode|Yeachan-Heo/oh-my-claudecode]] · [link](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)