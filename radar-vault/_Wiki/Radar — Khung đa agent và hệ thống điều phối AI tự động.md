---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-summary]
aliases: ["PaperOrchestra", "AgentScope", "CAO", "HarnessRouter", "OpenBot", "Orkas", "mini-swe-agent", "PR-Agent", "Harvey AI"]
updated: 2026-12-03
status: draft
source_count: 12
---

# Khung đa agent và hệ thống điều phối AI tự động

> 📈 Xu hướng · 12 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- Các framework điều phối đa agent phát triển mạnh nhằm xử lý luồng công việc phức tạp theo dạng nhóm phân cấp hoặc nối tiếp.
- PaperOrchestra do Google Cloud AI Research phát triển giúp tự động viết bài báo khoa học AI hoàn chỉnh từ tài liệu thô thành bản LaTeX.
- CLI Agent Orchestrator (AWS Labs) và HarnessRouter cung cấp hạ tầng giao diện thống nhất kết nối hàng chục [[Radar — Phát triển Mô hình AI nguồn mở & Công cụ Agent|công cụ agent]] CLI như Claude Code, Codex, Hermes.
- Giải pháp desktop như [[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop|Orkas]], OpenBot và [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống|Kiro Crew]] hỗ trợ duy trì môi trường làm việc dai dẳng (persistent workspace), tự phân công nhiệm vụ và tương tác đa agent.
- Các tiện ích mở rộng như [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|pi-subagents]] cho phép agent chính phân chia nhiệm vụ cho các agent con thực hiện [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng|bất đồng bộ]].
- Framework tự động viết bài báo khoa học AI hoàn chỉnh từ tài liệu thô (PaperOrchestra từ [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học|Google Cloud AI Research]]).
- Agent đơn giản hóa cực hạn (100 dòng mã Python) nhưng đạt hiệu suất >74% trên SWE-bench Verified (mini-swe-agent).
- Tự động hóa quy trình đánh giá mã nguồn (PR-Agent) và bán hàng/tìm kiếm khách hàng tự động (Harvey AI).
- [[Radar — Khung điều phối & Môi trường làm việc đa Agent (Multi-Agent Systems &|AgentScope 2.0]] mở rộng hỗ trợ đàm thoại thoại Realtime WebRTC và tích hợp quy trình SOP.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung đa agent và hệ thống điều phối AI tự động (chi tiết)|Khung đa agent và hệ thống điều phối AI tự động — chi tiết]]

## Nguồn (12)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)

## Liên quan
- [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống]]
- [[Radar — Công Cụ Lập Trình, Tự Động Hóa Vận Hành & Trình Duyệt Desktop]]
- [[Radar — AI Agent Chuyên biệt cho Thiết kế, Game, Bán hàng & Tự động hóa Dịch vụ]]
- [[Radar — Nền tảng tự động hóa quy trình và điều phối công việc]]
- [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent]]
- [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống (chi tiết)]]
- [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học]]
- [[Radar — Nghiên cứu & Khung phát triển AI Agent]]
