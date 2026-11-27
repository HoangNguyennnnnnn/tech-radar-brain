---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-27
---

# Khung Làm Việc & Hệ Sinh Thái Điều Phối Đa AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung Làm Việc & Hệ Sinh Thái Điều Phối Đa AI Agent]] · 10 nguồn · 🗓 2026-11-27

## Tổng hợp đầy đủ

- **Chuẩn hóa hạ tầng Agent:** HarnessRouter (Bài 58) giới thiệu chuẩn Unified Harness Protocol (UHP) và API tương thích OpenAI Responses, cho phép đóng gói các công cụ CLI agent thành hạ tầng backend có thể hoán đổi, quản lý phiên làm việc, luồng dữ liệu và xử lý lỗi đồng nhất.
- **Môi trường làm việc đa Agent trên Desktop:** Các ứng dụng mã nguồn mở làm việc cục bộ như OpenBot (Bài 59), Orkas (Bài 40), OpenMausBot (Bài 44), KiroCrew (Bài 45) tập trung vào giao diện desktop, cho phép người dùng giao mục tiêu cho một agent chỉ huy (Commander) để phân rã công việc và điều phối các agent chuyên trách (Codex, Claude, Grok, Hermes, OpenCode) chạy song song hoặc nối tiếp.
- **Phân công và Điều phối nâng cao:** 
  - AWS CAO (Bài 10) sử dụng phiên làm việc tmux cô lập để điều phối nhiều CLI agent lập trình.
  - Claude Code Game Studios (Bài 39) chia 49 agent chuyên biệt và 74 kỹ năng thành hệ thống phân cấp studio game thực tế (Director, Department Lead, Specialist).
  - `pi-subagents` (Bài 51) mở rộng công cụ Pi với khả năng ủy quyền công việc cho các agent con (subagent) thực hiện review mã, kiểm thử hoặc đào sâu mã nguồn bất đồng bộ.
- **Khung làm việc Agent tối giản & Hiện đại:** 
  - AgentScope 2.0 (Bài 11) ra mắt kiến trúc tập trung vào khả năng suy luận tự do của LLM, hỗ trợ nhân bản giọng nói, hội thoại WebRTC thời gian thực và quy trình vận hành chuẩn SOP.
  - `mini-swe-agent` (Bài 17) đạt kết quả >74% trên chuẩn đánh giá [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]] Verified chỉ với khoảng 100 dòng mã Python cốt lõi cho lớp agent.

---

## Nguồn (10)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)