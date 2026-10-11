---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-10-05
---

# Giao diện & Công cụ hỗ trợ AI Coding (AI Coding Assistants & GUIs) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao diện & Công cụ hỗ trợ AI Coding (AI Coding Assistants & GUIs)]] · 6 nguồn · 🗓 2026-10-05

## Tổng hợp đầy đủ

- **[[Radar — Giao diện & Công cụ hỗ trợ AI Coding (AI Coding Assistants & GUIs)|pi-gui]]**: Ứng dụng desktop Electron dành cho pi coding agent runtime (`@earendil-works/pi-coding-agent`). Cho phép chạy các agent song song trên các luồng riêng biệt (mỗi luồng có thể nằm trên một git worktree riêng), hỗ trợ xem lại thay đổi, chạy test trong terminal thực tế mà không cần rời cửa sổ.
- **[[Radar — Trình duyệt và Giao diện lập trình AI trong Terminal|Obsidian Mind]]**: Một vault [[Radar — Kỹ năng và Công cụ Tích hợp cho AI Agent|Obsidian]] tự tổ chức giúp cung cấp bộ nhớ dài hạn, nhất quán cho các [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] như Claude Code, Codex CLI, và [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI. Giải quyết vấn đề AI quên ngữ cảnh sau mỗi phiên làm việc bằng cách lưu trữ ghi chú, liên kết, chỉ mục và theo dõi hiệu suất.
- **CodeGraph**: Đồ thị tri thức mã nguồn được lập chỉ mục trước, tự động đồng bộ khi mã nguồn thay đổi, hoạt động 100% cục bộ (local). Giúp các [[AI Agent]] (Claude Code, Cursor, Copilot, v.v.) sử dụng ít token hơn và giảm số lượng gọi công cụ (tool calls).
- **Kaku**: Terminal macOS xây dựng trên WezTerm, được cấu hình sẵn font JetBrains Mono, giao diện sáng/tối tự động, phím tắt Mac và tích hợp AI coding.
- **terminal-browser**: Trình duyệt web chạy trực tiếp bên trong terminal, cho phép [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] truy cập và tương tác đầy đủ với web, hoặc mở các bản thiết kế HTML ngay trong một khung chia đôi bên cạnh agent.
- **[[Radar — Giao diện & Công cụ hỗ trợ AI Coding (AI Coding Assistants & GUIs)|desktop-cc-gui]]**: Khách hàng desktop đa công cụ (Tauri 2 + React + Rust) đưa các AI coding CLI (Claude Code, Codex, Kimi, Grok, Pi, [[Radar — Hệ sinh thái AI Agent và Công cụ hỗ trợ lập trình|DeepSeek Harness]], v.v.) vào một giao diện đồ họa duy nhất, hiển thị trực quan luồng suy nghĩ (thinking traces) và lượng token tiêu thụ.

## Nguồn (6)
- [[2026-10-05_radar_minghinmatthewlampi-gui|minghinmatthewlam/pi-gui]] · [link](https://github.com/minghinmatthewlam/pi-gui)
- [[2026-10-05_radar_breferrariobsidian-mind|breferrari/obsidian-mind]] · [link](https://github.com/breferrari/obsidian-mind)
- [[2026-10-02_radar_colbymchenrycodegraph|colbymchenry/codegraph]] · [link](https://github.com/colbymchenry/codegraph)
- [[2026-10-01_radar_tw93Kaku|tw93/Kaku]] · [link](https://github.com/tw93/Kaku)
- [[2026-09-28_radar_zenbu-labsterminal-browser|zenbu-labs/terminal-browser]] · [link](https://github.com/zenbu-labs/terminal-browser)
- [[2026-09-27_radar_zhukunpenglinyutongdesktop-cc-|zhukunpenglinyutong/desktop-cc-gui]] · [link](https://github.com/zhukunpenglinyutong/desktop-cc-gui)