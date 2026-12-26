---
aliases:
- Orca
- GBrain
- Eigent
- Corsair
- Rivet Actors
- InsForge
- Kun
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-09-11'
---

# Khung phát triển, Môi trường chạy và Quản lý AI Agent

> 📄 Thông tin · 11 nguồn · 🗓 🆕 Mới 2026-08-12

## Điểm chính

- `Orca` ra mắt môi trường phát triển tác nhân (ADE) hỗ trợ chạy song song nhiều coding agent (Codex, ClaudeCode, Pi) trên các git worktree độc lập.
- Garry Tan (CEO của [[Radar — Hệ sinh thái Y Combinator và AI-native|Y Combinator]]) giới thiệu `GBrain`, lớp xử lý tri thức và bộ nhớ dài hạn cho các tác nhân tự trị như OpenClaw và Hermes.
- `Eigent` cung cấp ứng dụng desktop mã nguồn mở thay thế cho Claude Cowork, xây dựng trên nền tảng CAMEL-AI và tích hợp giao thức MCP.
- `Corsair` đóng vai trò là lớp tích hợp hợp nhất (Integration Layer), giúp kiểm soát quyền hạn, thông tin đăng nhập và phê duyệt hành động của [[AI Agent]].
- `Rivet Actors` giới thiệu mô hình tiến trình nhẹ, chạy lâu dài (long-running) với bộ nhớ trạng thái tự động lưu trữ dành riêng cho [[AI Agent]].
- `InsForge` cung cấp nền tảng backend "tất cả trong một" (database, auth, storage, compute) được thiết kế riêng cho các tác nhân lập trình qua MCP hoặc CLI.
- `Kun` là không gian làm việc [[AI Agent]] cục bộ (local-first) chia sẻ chung một runtime giữa giao diện [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|đồ họa]] ([[Radar — Công cụ và Framework phát triển AI|GUI]]) và giao diện dòng lệnh (TUI).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung phát triển, Môi trường chạy và Quản lý AI Agent (chi tiết)|Khung phát triển, Môi trường chạy và Quản lý AI Agent — chi tiết]]

## Nguồn (11)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_garrytangbrain|garrytan/gbrain]] · [link](https://github.com/garrytan/gbrain)
- [[2026-08-11_radar_eigent-aieigent|eigent-ai/eigent]] · [link](https://github.com/eigent-ai/eigent)
- [[2026-08-11_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-08-11_radar_code-yeongyuoh-my-openagent|code-yeongyu/oh-my-openagent]] · [link](https://github.com/code-yeongyu/oh-my-openagent)
- [[2026-08-09_radar_vectorize-iohindsight|vectorize-io/hindsight]] · [link](https://github.com/vectorize-io/hindsight)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_msitarzewskiagency-agents|msitarzewski/agency-agents]] · [link](https://github.com/msitarzewski/agency-agents)
- [[2026-08-09_radar_Mininglamp-OSSocto-web|Mininglamp-OSS/octo-web]] · [link](https://github.com/Mininglamp-OSS/octo-web)
- [[2026-08-09_radar_InsForgeInsForge|InsForge/InsForge]] · [link](https://github.com/InsForge/InsForge)
- [[2026-08-09_radar_KunAgentKun|KunAgent/Kun]] · [link](https://github.com/KunAgent/Kun)

## Liên quan
- [[Radar — Khung phát triển & Môi trường thực thi AI Agent]]
- [[Radar — Công cụ và Môi trường làm việc cho Lập trình viên AI]]
- [[Radar — Trợ lý lập trình AI và Môi trường phát triển Agentic]]
- [[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình]]
- [[Radar — Hệ sinh thái AI Agent & Khung điều phối cho Lập trình]]
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]