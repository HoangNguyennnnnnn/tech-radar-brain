---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-10-01'
---

# Hệ sinh thái và Công cụ Mở rộng cho AI Coding Agents — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái và Công cụ Mở rộng cho AI Coding Agents]] · 11 nguồn · 🗓 2026-09-27

## Tổng hợp đầy đủ

- **Giao diện và Quản lý Agent**: `ccgui` (tin 1) là ứng dụng desktop nguồn mở (Tauri 2 + Rust) tích hợp nhiều CLI lập trình AI (Claude Code, Codex, Grok, DeepSeek Harness) vào một giao diện đồ họa trực quan. `Zeron` (tin 21) cung cấp một control plane cục bộ cho phép đồng bộ hóa phiên làm việc của các agent trên nhiều thiết bị. `OpenRig` (tin 3) cho phép điều phối đồng thời Claude Code và Codex dưới dạng một nhóm agent thông qua cấu hình YAML.
- **Giám sát và Bộ nhớ**: `Claude Code Usage Monitor` (tin 5) là widget trên taskbar Windows giúp theo dõi giới hạn sử dụng và thời gian reset của các tài khoản AI. `Claude-Mem` (tin 30) giải quyết vấn đề mất ngữ cảnh bằng cách tự động nén và truyền tải thông tin quan trọng giữa các phiên làm việc của agent.
- **Kỹ năng và Plugin**: Dự án `claude-skills` (tin 26) cung cấp hơn 380 kỹ năng sản xuất cho 13 [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|công cụ lập trình AI]], bao gồm cả tối ưu hóa LLM (AEO) và các vai trò C-level. `Humanizer-zh` (tin 17) là một skill tiếng Trung giúp tinh chỉnh văn bản, loại bỏ các dấu vết do AI tạo ra mà vẫn giữ nguyên sự thật. Spotify phát hành `portal-ai-plugins` (tin 29) giúp tích hợp Portal CLI vào môi trường của agent để chẩn đoán và truy vấn danh mục phần mềm.
- **Trợ lý lập trình chuyên biệt**: `Step Code` (tin 18) từ Stepfun tập trung vào hiệu suất token, phân tách tác vụ dài hạn và tích hợp xuất bản trang web tĩnh. `MiMo-Code` (tin 31) của Xiaomi là trợ lý lập trình native trên terminal, hỗ trợ bộ nhớ dài hạn và phối hợp đa agent. `codebase-memory-mcp` (tin 36) là máy chủ MCP hiệu suất cao giúp lập chỉ mục toàn bộ kho mã nguồn thành đồ thị tri thức trong vài mili giây, giảm 99% lượng token tiêu thụ.

## Nguồn (11)
- [[2026-09-27_radar_zhukunpenglinyutongdesktop-cc-|zhukunpenglinyutong/desktop-cc-gui]] · [link](https://github.com/zhukunpenglinyutong/desktop-cc-gui)
- [[2026-09-27_radar_mvschwarzopenrig|mvschwarz/openrig]] · [link](https://github.com/mvschwarz/openrig)
- [[2026-09-27_radar_CodeZenoClaude-Code-Usage-Moni|CodeZeno/Claude-Code-Usage-Monitor]] · [link](https://github.com/CodeZeno/Claude-Code-Usage-Monitor)
- [[2026-09-26_radar_op7418Humanizer-zh|op7418/Humanizer-zh]] · [link](https://github.com/op7418/Humanizer-zh)
- [[2026-09-26_radar_stepfun-aiStep-Code|stepfun-ai/Step-Code]] · [link](https://github.com/stepfun-ai/Step-Code)
- [[2026-09-26_radar_zeronshzeron|zeronsh/zeron]] · [link](https://github.com/zeronsh/zeron)
- [[2026-09-26_radar_alirezarezvaniclaude-skills|alirezarezvani/claude-skills]] · [link](https://github.com/alirezarezvani/claude-skills)
- [[2026-09-25_radar_spotifyportal-ai-plugins|spotify/portal-ai-plugins]] · [link](https://github.com/spotify/portal-ai-plugins)
- [[2026-09-25_radar_thedotmackclaude-mem|thedotmack/claude-mem]] · [link](https://github.com/thedotmack/claude-mem)
- [[2026-09-25_radar_XiaomiMiMoMiMo-Code|XiaomiMiMo/MiMo-Code]] · [link](https://github.com/XiaomiMiMo/MiMo-Code)
- [[2026-09-25_radar_DeusDatacodebase-memory-mcp|DeusData/codebase-memory-mcp]] · [link](https://github.com/DeusData/codebase-memory-mcp)

## Liên quan
- [[Radar — Hệ sinh thái AI Agent & Công cụ lập trình]]
- [[Radar — Hệ sinh thái và công cụ hỗ trợ AI Coding Agent]]