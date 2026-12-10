---
aliases:
- Claude Code
- Codex
- CLI Agent Orchestrator
- AgentScope
- HarnessRouter
- mini-swe-agent
- Multi-Agent
- Herdr
- CrewAI
- ThinkRail
source_count: 21
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: 2026-12-03
---

# Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống

> 📈 Xu hướng · 21 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- Các bộ công cụ điều phối ([[Radar — Hệ sinh thái Agent & Công cụ hỗ trợ (Frameworks & Orchestration)|orchestration]]) cho phép gom nhiều AI CLI (Claude Code, Codex, Kiro, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Grok) vào làm việc song song hoặc theo chuỗi.
- Trình agent tương tác trực tiếp với thiết bị thực qua giao diện màn hình ([[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|agent-desktop]]) và điều khiển điện thoại ([[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|phone-harness]]) không cần jailbreak.
- Xu hướng tối giản hóa agent lập trình như mini-swe-agent (chỉ ~100 dòng Python) nhưng đạt hiệu suất >74% trên SWE-bench verified.
- Tự động hóa quy trình làm việc bằng cách ghi lại thao tác màn hình của con người và chuyển đổi thành Skill/Automation cho AI (Skill Recorder).
- Khung chuẩn hóa HarnessRouter đề xuất chuẩn giao thức Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP) để chuyển đổi linh hoạt giữa 30 nền tảng agent.
- Giao thức Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP) và công cụ HarnessRouter giúp hợp nhất các agent backend như Codex, Claude Code, Hermes qua một API duy nhất.
- Sự bùng nổ của các môi trường làm việc đa agent (Multi-agent [[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp|workspace]]) cho phép phân công công việc giữa Chỉ huy (Commander) và các Agent chuyên trách.
- Runtime chuyên biệt như [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|Herdr]] giúp duy trì phiên làm việc của agent dưới dạng server chạy ngầm, không bị gián đoạn khi ngắt kết nối SSH hay đóng ứng dụng.
- Trí nhớ dùng chung giữa các agent được giải quyết thông qua sổ nhật ký chung (logbook) lưu dưới dạng file [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] ([[Radar — AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent|Obsidian Second Brain]] Crew).
- Ra mắt chuẩn giao thức kết nối mở UHP (Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol) và hạ tầng HarnessRouter giúp hợp nhất các CLI agent như Claude Code, Codex, Hermes.
- Xu hướng phát triển ứng dụng desktop cục bộ quản lý đa agent như OpenBot, Orkas, OpenMausBot, KiroCrew.
- Các mô hình phân công agent chuyên biệt bùng nổ: cấu trúc 49 agent theo phân cấp studio game, cơ chế ủy quyền subagent trong Pi, điều phối tmux song song qua CAO.
- Tối ưu hóa hiệu năng khung làm việc agent nhẹ: mini-swe-agent chỉ với 100 dòng Python đạt điểm số trên 74% trên [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]] Verified.
- Các bộ khung điều phối đa Agent (Multi-Agent) đồng loạt phát triển để kết nối các công cụ AI CLI như Claude Code, Codex, Kiro, OpenCode.
- HarnessRouter ra mắt hạ tầng chuẩn hoá Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP) giúp chuyển đổi linh hoạt giữa 30 loại [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] agent khác nhau qua một API duy nhất.
- mini-swe-agent rút gọn mã nguồn agent lập trình xuống chỉ khoảng 100 dòng Python nhưng vẫn đạt hiệu suất vượt 74% trên chuẩn SWE-bench verified.
- Các giải pháp như Orkas, Kiro Crew và Claude Code Game Studios hiện thực hóa mô hình làm việc theo nhóm AI chuyên biệt (phân vai chỉ huy, lập trình viên, thiết kế, kiểm thử).
- [[Radar — Mô hình AI tạo sinh & Công nghệ đa phương tiện|Google Research]] ra mắt PaperOrchestra – hệ thống đa agent tự động hóa quá trình tổng hợp tài liệu, vẽ biểu đồ và soạn thảo bài báo khoa học chuẩn LaTeX.
- Sự bùng nổ của các môi trường cho phép nhiều [[AI Agent]] (Claude Code, Codex, Grok, OpenCode...) hợp tác và chia sẻ ngữ cảnh.
- Giao thức chuẩn hóa HarnessRouter (UHP) hỗ trợ điều phối hơn 30 loại [[Radar — Harness và công cụ quanh coding agent (Show HN, Hugging Face)|agent harness]] khác nhau qua một API duy nhất.
- Khả năng lưu trữ bộ nhớ dài hạn liên agent thông qua hệ thống tệp tin Markdown local (Obsidian Vault).
- Công cụ điều phối hàng đợi tác vụ, môi trường ảo và phiên làm việc song song trên máy tính cá nhân.
- Các giải pháp hạ tầng và desktop workspace mở rộng khả năng điều phối nhiều [[AI Agent]] cùng lúc.
- HarnessRouter ra mắt chuẩn giao tiếp UHP kết nối hơn 30 môi trường [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] agent khác nhau qua một API thống nhất.
- CAO (AWS Labs) quản lý đa agent lập trình trong các phiên làm việc tmux độc lập.
- AgentScope 2.0 cập nhật khả năng nhân bản giọng nói, đàm thoại WebRTC và quy trình thao tác chuẩn SOP.
- Các ứng dụng desktop như Orkas, OpenBot và OpenMausBot mang đến giao diện làm việc nhóm agent cục bộ (local-first).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống (chi tiết)|Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống — chi tiết]]

## Nguồn (21)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-27_radar_JetBrainsthinkrail|JetBrains/thinkrail]] · [link](https://github.com/JetBrains/thinkrail)
- [[2026-10-26_radar_crewAIInccrewAI|crewAIInc/crewAI]] · [link](https://github.com/crewAIInc/crewAI)
- [[2026-10-26_radar_herdrdevherdr|herdrdev/herdr]] · [link](https://github.com/herdrdev/herdr)
- [[2026-10-25_radar_liguobaods-harness-remote|liguobao/ds-harness-remote]] · [link](https://github.com/liguobao/ds-harness-remote)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)

## Liên quan
- [[Radar — Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent]]
- [[Radar — Hệ sinh thái AI Coding Agent và Khung điều phối (Orchestration & Harnesses)]]
- [[Radar — Hệ sinh thái AI Agent & Công cụ điều phối]]
- [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent]]
- [[Radar — Khung đa agent và hệ thống điều phối AI tự động]]
- [[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop]]
- [[Radar — Khung đa agent và hệ thống điều phối AI tự động]]