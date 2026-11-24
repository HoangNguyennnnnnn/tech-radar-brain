---
source_count: 30
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-24
---

# Hệ sinh thái AI Agent & Công cụ điều phối — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Công cụ điều phối]] · 30 nguồn · 🗓 2026-11-24

## Tổng hợp đầy đủ

Dưới đây là bản ghi chú đã được tích hợp đầy đủ thông tin cũ và bổ sung thông tin mới:

* **Định hình lại cách tương tác với AI:** Các công cụ mới đang định nghĩa lại cách con người tương tác với AI, chuyển dịch từ một cửa sổ chat hay công cụ trả lời câu hỏi thông thường thành một "đồng nghiệp" thực thụ có khả năng thực thi.
* **Môi trường làm việc cho Agent (**OpenBot**, **Ghostex**, **Codync**, **Orkas**, **AgentScope 2.0**, **Kiro Crew**):**
    * Cung cấp một "không gian làm việc" (workspace) hoặc môi trường desktop để quản lý các Agent.
    * Cho phép mỗi Agent có quyền truy cập vào tệp tin, điều khiển trình duyệt và sử dụng các công cụ riêng.
    * Các nền tảng này cho phép phân chia nhiệm vụ và duy trì ngữ cảnh dự án dài hạn cho các nhóm agent chuyên biệt.
* **Điều phối luồng công việc (**CrewAI**):** Nổi bật với khả năng điều phối các nhóm Agent thực hiện các tác vụ phức tạp thông qua các luồng công việc (flows) được lập trình sẵn.
* **Hạ tầng kết nối Agent:** Các công cụ như **CLI Agent Orchestrator (CAO)** và **HarnessRouter** đóng vai trò là lớp hạ tầng trung gian, giúp kết nối nhiều loại CLI agent khác nhau (Claude Code, Codex, Kimi, v.v.) vào một quy trình thống nhất.
* **Khả năng tự vận hành và tính "persistent" (bền bỉ):**
    * Các dự án giúp AI có khả năng tự quản lý tác vụ, ghi nhớ ngữ cảnh và phối hợp với nhau mà không cần sự can thiệp liên tục của con người.
    * Nhấn mạnh vào tính "persistent" (bền bỉ) — các Agent không chỉ hoạt động giới hạn trong một phiên chat ngắn hạn mà sở hữu bộ nhớ, lưu trữ lịch sử công việc và có khả năng tự cải thiện qua thời gian.
* **Mở rộng khả năng qua "Skill bundle":** Sự xuất hiện của các gói kỹ năng như **Expo Skills**, **Higgsfield AI**, **Scenario Skills** cho phép người dùng mở rộng khả năng của agent bằng cách cài đặt các gói kỹ năng chuyên biệt thay vì phải cấu hình thủ công.
* **Tối ưu hóa hiệu suất và giải quyết vấn đề:** Các dự án như **mini-swe-agent** và **Claude-BugHunter** nhấn mạnh vào việc tối ưu hóa hiệu suất và khả năng giải quyết vấn đề thực tế (như [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]]) với cấu trúc mã nguồn tối giản.

## Nguồn (30)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-10-27_radar_MoonshotAIkimi-code|MoonshotAI/kimi-code]] · [link](https://github.com/MoonshotAI/kimi-code)
- [[2026-10-27_radar_JetBrainsthinkrail|JetBrains/thinkrail]] · [link](https://github.com/JetBrains/thinkrail)
- [[2026-10-26_radar_crewAIInccrewAI|crewAIInc/crewAI]] · [link](https://github.com/crewAIInc/crewAI)
- [[2026-10-26_radar_herdrdevherdr|herdrdev/herdr]] · [link](https://github.com/herdrdev/herdr)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)
- [[2026-10-24_radar_CopilotKitOpenBot|CopilotKit/OpenBot]] · [link](https://github.com/CopilotKit/OpenBot)
- [[2026-10-21_radar_leepokaiCodync|leepokai/Codync]] · [link](https://github.com/leepokai/Codync)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-19_radar_maddadaGhostex|maddada/Ghostex]] · [link](https://github.com/maddada/Ghostex)
- [[2026-10-19_radar_OpenBMBPilotDeck|OpenBMB/PilotDeck]] · [link](https://github.com/OpenBMB/PilotDeck)
- [[2026-10-19_radar_elie222rakazo|elie222/rakazo]] · [link](https://github.com/elie222/rakazo)