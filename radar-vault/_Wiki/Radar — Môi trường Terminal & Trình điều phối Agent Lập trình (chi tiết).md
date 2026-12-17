---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-10-17
---

# Môi trường Terminal & Trình điều phối Agent Lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường Terminal & Trình điều phối Agent Lập trình]] · 3 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

- **OpenClaude (Bài 15):** Công cụ CLI mã nguồn mở tương thích với Node.js (>=22.0.0), đóng vai trò giao diện trung tâm cho mọi nhà cung cấp mô hình (OpenAI API, Gemini, GitHub Models, Ollama,...). Hỗ trợ workflow lập trình toàn diện (bash, file tools, grep, MCP, slash commands) và đi kèm extension cho [[Radar — Công cụ phân tích và Thuật ngữ AI Coding|VS Code]].
- **Cindy (Bài 31):** Trợ lý AI chạy local, cho phép liên kết trực tiếp với tệp tin và ứng dụng trên máy. Hệ thống linh hoạt chuyển đổi giữa các harness (Claude Code, Codex) và model trong cùng một nhiệm vụ, chia nhỏ quy trình lập kế hoạch, thực thi song song và kiểm duyệt.
- **cmux (Bài 48):** Trình duyệt dòng lệnh macOS xây dựng trên nền Ghostty. cmux giải quyết bài toán đa tác vụ của lập trình viên AI bằng hệ thống viền thông báo xanh (notification rings) quanh các panel/tab khi agent cần người dùng can thiệp, tích hợp sẵn trình duyệt web nội bộ và lệnh chạy đồng thời Claude Code Teams (`cmux claude-teams`).

---

## Nguồn (3)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)
- [[2026-10-09_radar_manaflow-aicmux|manaflow-ai/cmux]] · [link](https://github.com/manaflow-ai/cmux)