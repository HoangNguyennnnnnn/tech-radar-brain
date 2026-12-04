---
source_count: 24
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Công cụ hỗ trợ AI Coding & Agent Skills — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ hỗ trợ AI Coding & Agent Skills]] · 24 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Đây là nhóm các công cụ bổ trợ giúp AI coding trở nên thông minh và tiết kiệm hơn. **[[Radar — Công cụ hỗ trợ AI Coding & Agent Skills|Headroom]]** giúp nén dữ liệu đầu vào để giảm chi phí token. **XERJ** và **[[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|Obsidian Mind]]** giải quyết bài toán "[[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]]" của AI bằng cách cung cấp bộ nhớ ngữ cảnh và khả năng tìm kiếm code thông minh. Các dự án như **[[Radar — Công cụ hỗ trợ AI Coding & Agent Skills|pstack]]** hay **[[Radar — Mở rộng Hệ sinh thái & Skill cho Agent Lập trình|oh-my-claudecode]]** cung cấp các quy trình làm việc (workflow) chuẩn hóa, giúp AI thực hiện các tác vụ phức tạp với độ chính xác cao hơn thông qua các "skill" chuyên biệt.
- **Giao diện và Quản lý Agent**: `ccgui` (tin 1) là ứng dụng desktop nguồn mở (Tauri 2 + Rust) tích hợp nhiều CLI lập trình AI (Claude Code, Codex, Grok, DeepSeek Harness) vào một giao diện đồ họa trực quan. `Zeron` (tin 21) cung cấp một control plane cục bộ cho phép đồng bộ hóa phiên làm việc của các agent trên nhiều thiết bị. `OpenRig` (tin 3) cho phép điều phối đồng thời Claude Code và Codex dưới dạng một nhóm agent thông qua cấu hình YAML.
- **Giám sát và Bộ nhớ**: `Claude Code Usage Monitor` (tin 5) là widget trên taskbar Windows giúp theo dõi giới hạn sử dụng và thời gian reset của các tài khoản AI. `Claude-Mem` (tin 30) giải quyết vấn đề mất ngữ cảnh bằng cách tự động nén và truyền tải thông tin quan trọng giữa các phiên làm việc của agent.
- **Kỹ năng và Plugin**: Dự án `claude-skills` (tin 26) cung cấp hơn 380 kỹ năng sản xuất cho 13 [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|công cụ lập trình AI]], bao gồm cả tối ưu hóa LLM (AEO) và các vai trò C-level. `Humanizer-zh` (tin 17) là một skill tiếng Trung giúp tinh chỉnh văn bản, loại bỏ các dấu vết do AI tạo ra mà vẫn giữ nguyên sự thật. Spotify phát hành `portal-ai-plugins` (tin 29) giúp tích hợp Portal CLI vào môi trường của agent để chẩn đoán và truy vấn danh mục phần mềm.
- **Trợ lý lập trình chuyên biệt**: `Step Code` (tin 18) từ Stepfun tập trung vào hiệu suất token, phân tách tác vụ dài hạn và tích hợp xuất bản trang web tĩnh. `MiMo-Code` (tin 31) của Xiaomi là trợ lý lập trình native trên terminal, hỗ trợ bộ nhớ dài hạn và phối hợp đa agent. `codebase-memory-mcp` (tin 36) là máy chủ MCP hiệu suất cao giúp lập chỉ mục toàn bộ kho mã nguồn thành đồ thị tri thức trong vài mili giây, giảm 99% lượng token tiêu thụ.

## Nguồn (24)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-12_radar_Yeachan-Heooh-my-claudecode|Yeachan-Heo/oh-my-claudecode]] · [link](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [[2026-10-11_radar_twostrawsSwiftUI-Agent-Skill|twostraws/SwiftUI-Agent-Skill]] · [link](https://github.com/twostraws/SwiftUI-Agent-Skill)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-10_radar_Vincentwei1021video-shotcraft|Vincentwei1021/video-shotcraft]] · [link](https://github.com/Vincentwei1021/video-shotcraft)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-09_radar_manaflow-aicmux|manaflow-ai/cmux]] · [link](https://github.com/manaflow-ai/cmux)
- [[2026-10-09_radar_MDX-Tomgpt-instruct|MDX-Tom/gpt-instruct]] · [link](https://github.com/MDX-Tom/gpt-instruct)
- [[2026-10-08_radar_msitarzewskiagency-agents-app|msitarzewski/agency-agents-app]] · [link](https://github.com/msitarzewski/agency-agents-app)
- [[2026-10-07_radar_VictorTaelinOptMem|VictorTaelin/OptMem]] · [link](https://github.com/VictorTaelin/OptMem)
- [[2026-10-06_radar_michael-denyerpstack-claude|michael-denyer/pstack-claude]] · [link](https://github.com/michael-denyer/pstack-claude)
- [[2026-10-05_radar_breferrariobsidian-mind|breferrari/obsidian-mind]] · [link](https://github.com/breferrari/obsidian-mind)
- [[2026-10-05_radar_getsentrytoolkit|getsentry/toolkit]] · [link](https://github.com/getsentry/toolkit)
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