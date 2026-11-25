---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-11-25
status: draft
source_count: 9
---

# Nền tảng Điều phối, Router & Môi trường làm việc đa Agent (Multi-Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng Điều phối, Router & Môi trường làm việc đa Agent (Multi-Agent]] · 9 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Nhằm giải quyết giới hạn của một phiên trò chuyện đơn lẻ, các giải pháp điều phối đa agent tập trung vào tính tương tác và quản lý ngữ cảnh chung:
- **Chuẩn hóa API & Routing**: `HarnessRouter` triển khai Giao thức Harness Hợp nhất (UHP), chuyển đổi các công cụ harness như Codex, Claude Code, Hermes thành hạ tầng backend có thể cắm-rút, tối ưu chi phí và độ trễ. `cc-switch-cli` hỗ trợ chuyển đổi nhanh giữa các giao diện CLI agent khác nhau qua TUI.
- **Điều phối tác vụ cục bộ**: AWS phát triển `CLI Agent Orchestrator` (CAO) để giám sát và chạy song song các agent CLI trong các phiên `tmux` độc lập. `pi-subagents` cho phép agent chính ủy quyền bài toán cho các agent con làm việc bất đồng bộ.
- **Môi trường làm việc Desktop**: `Orkas`, `OpenBot` và `OpenMausBot` cung cấp ứng dụng máy tính lưu trữ trạng thái làm việc, tích hợp trình duyệt nhúng, hàng đợi công việc và khả năng trao đổi trực tiếp giữa các agent. `KiroCrew` xây dựng không gian phát triển bền vững, tự cải thiện qua thời gian.
- **Bộ nhớ chung liên Agent**: `obsidian-second-brain` (với tính năng Crew) tạo ra nhật ký chung trên tập tin Markdown local (Obsidian Vault), cho phép các agent như Claude Code, Codex, Cursor và Grok Bot truy cập cùng một ngân hàng tri thức và chia sẻ bài học rút ra sau từng tác vụ.

---

## Nguồn (9)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
