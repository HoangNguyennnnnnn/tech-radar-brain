---
type: note
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-11-21'
---

# Hạ tầng Runtime, Giao thức và Điều phối Đa Agent (Multi-Agent Systems) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Runtime, Giao thức và Điều phối Đa Agent (Multi-Agent Systems)]] · 13 nguồn · 🗓 2026-11-03

## Tổng hợp đầy đủ

Việc ứng dụng AI đang chuyển dịch mạnh mẽ từ các cửa sổ chat đơn lẻ sang mô hình phối hợp đa agent chuyên môn hóa:

- **Khung điều phối & Giao thức**: `crewAIInc/crewAI` tiếp tục phát triển framework hỗ trợ xây dựng workflow đa agent tự trị (Crews) kết hợp luồng sự kiện (Flows). `HarnessRouter/harnessrouter` giới thiệu chuẩn Unified Harness Protocol (UHP), đóng vai trò lớp hạ tầng chuyển đổi các backend agent (Codex, Claude Code, Pi...) thành các dịch vụ API dễ dàng hoán đổi để tối ưu chi phí và độ trễ.
- **Môi trường làm việc Đa Agent**: `Orkas-AI/Orkas`, `Anil-matcha/open-duet` và `milind-soni/OpenMausBot` cung cấp ứng dụng máy tính hỗ trợ nhóm [[AI Agent]] làm việc cục bộ. Trong đó, một Chỉ huy (Commander) hoặc Lead Agent sẽ nhận mục tiêu, chia nhỏ công việc và giao cho các agent chuyên trách. `Donchitos/Claude-Code-Game-Studios` biến một phiên Claude Code thành studio game với 49 agent và 72 skill theo phân cấp quản lý thực tế.
- **Runtime & Persistence**: `herdrdev/herdr` đóng vai trò runtime chạy ngầm giữ cho terminal của agent hoạt động liên tục ngay cả khi đóng client. `JetBrains/thinkrail` giới thiệu IDE agentic tối ưu quanh agent `pi`, phân tách công việc bằng git-worktrees cách ly. `nightly-labs/openbot` và `kirodotdev/KiroCrew` cung cấp không gian làm việc tự học, tự duy trì công việc giữa các phiên. `liguobao/ds-harness-remote` hỗ trợ truy cập P2P mã hóa đầu cuối vào DeepSeek Harness từ PC, Android và Web.
- **Mở rộng & Lưu trữ trí nhớ**: `nicobailon/pi-subagents` cho phép agent Pi ủy quyền công việc cho các subagent phụ trách code review, scouting. `eugeniughelbur/obsidian-second-brain` bổ sung Crew logbook giúp các agent Claude Code, Codex, Cursor và Grok Bot dùng chung bộ nhớ lưu trữ trong Obsidian Vault.

---

## Nguồn (13)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-10-27_radar_JetBrainsthinkrail|JetBrains/thinkrail]] · [link](https://github.com/JetBrains/thinkrail)
- [[2026-10-26_radar_crewAIInccrewAI|crewAIInc/crewAI]] · [link](https://github.com/crewAIInc/crewAI)
- [[2026-10-26_radar_herdrdevherdr|herdrdev/herdr]] · [link](https://github.com/herdrdev/herdr)
- [[2026-10-25_radar_liguobaods-harness-remote|liguobao/ds-harness-remote]] · [link](https://github.com/liguobao/ds-harness-remote)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)

## Liên quan
- [[Radar — Khung đa agent và hệ thống điều phối AI tự động]]