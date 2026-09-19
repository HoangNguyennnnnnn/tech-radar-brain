---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["MCP", "Claude Code", "AI Agent", "PostHog", "HexStrike", "Konnect", "Agentgateway", "OpenWorker", "Deep Agents", "LiveKit"]
updated: 2026-09-19
status: draft
source_count: 35
---

# Hệ sinh thái AI Agent & MCP (Model Context Protocol)

> 📄 Thông tin · 35 nguồn · 🗓 🔄 Cập nhật 2026-09-19

## Điểm chính

- Sự bùng nổ của các "harness" (khung điều phối) giúp AI Agent kết nối với môi trường thực tế thông qua giao thức MCP.
- Các công cụ chuyên biệt hóa cho Agent: từ bảo mật (HexStrike), marketing (NotFair, MarketingSkills), đến kỹ thuật phần cứng (Konnect cho [[Radar — Giao thức MCP và Tích hợp Công cụ AI Chuyên sâu|KiCAD]], [[Radar — Giao thức MCP & Công cụ bảo mật-chuyên dụng cho AI Agent|FreeCAD MCP]]).
- Xu hướng "Stateful API" (vLLM [[Radar — Khung phát triển & Môi trường thực thi AI Agent|Agentic API]]) và quản lý bộ nhớ dài hạn cho Agent ([[Radar — Hạ tầng và Công cụ tối ưu hóa cho AI Agent|Funes]], CocoIndex) để tăng tính nhất quán.
- Chuyển dịch từ các prompt đơn lẻ sang các bộ kỹ năng (Skills) có thể tái sử dụng và chia sẻ trong cộng đồng.
- Agenta cung cấp không gian làm việc mã nguồn mở để xây dựng, chạy và tự động hóa các agent bằng cách trò chuyện và kết nối ứng dụng.
- Agentgateway đóng vai trò là [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|proxy]] kết nối thế hệ mới cho AI Agent, hỗ trợ các giao thức MCP và A2A (Agent-to-Agent).
- [[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|LiveKit Agents]] là framework xây dựng các agent giọng nói đa phương thức thời gian thực, hỗ trợ WebRTC và tích hợp sẵn MCP.
- Microsoft giới thiệu HVE Core, một thư viện prompt và quy trình AI được chuẩn hóa cho GitHub Copilot.
- OpenWorker (phát triển từ [[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)|aisuite]] của Andrew Ng) và Deep Agents Code cung cấp các trợ lý AI chạy trực tiếp trên máy tính để thực hiện tác vụ văn phòng và lập trình.
- Giao thức Model Context Protocol (MCP) bùng nổ với kho lưu trữ `awesome-mcp-servers` tổng hợp hàng loạt máy chủ kết nối LLM với tài nguyên cục bộ.
- Khung đại lý [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Khung phát triển AI Agent|Agent Zero]] cung cấp cho AI một máy tính Linux ảo (Dockerized) đầy đủ tính năng để thực thi tác vụ phức tạp thay vì chỉ trò chuyện.
- [[Radar — Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI|Open Interpreter]] tái triển khai bộ khung Kimi Code bằng Rust để tối ưu hóa hiệu suất của mô hình 3T-class Kimi K3 trên giao diện dòng lệnh.
- Xuất hiện các kỹ năng (skills) chuyên biệt cho Claude Code và các agent: biên tập video tự động (video-use), hỗ trợ nghiên cứu học thuật (academic-research-skills) và viết tiểu thuyết dài tập (webnovel-writer).
- Các công cụ quản lý như CC Switch, Workmux và DevSpace giúp lập trình viên điều phối, chạy song song nhiều agent và kết nối an toàn LLM với máy cục bộ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol) (chi tiết)|Hệ sinh thái AI Agent & MCP (Model Context Protocol) — chi tiết]]

## Nguồn (35)
- [[2026-09-10_radar_advaitpaliwalfeynman|advaitpaliwal/feynman]] · [link](https://github.com/advaitpaliwal/feynman)
- [[2026-09-10_radar_Tencentteamai-cli|Tencent/teamai-cli]] · [link](https://github.com/Tencent/teamai-cli)
- [[2026-09-10_radar_nowork-studionotfair-plugin|nowork-studio/notfair-plugin]] · [link](https://github.com/nowork-studio/notfair-plugin)
- [[2026-09-10_radar_shareAI-lablearn-claude-code|shareAI-lab/learn-claude-code]] · [link](https://github.com/shareAI-lab/learn-claude-code)
- [[2026-09-10_radar_neka-natfreecad-mcp|neka-nat/freecad-mcp]] · [link](https://github.com/neka-nat/freecad-mcp)
- [[2026-09-10_radar_PostHogposthog|PostHog/posthog]] · [link](https://github.com/PostHog/posthog)
- [[2026-09-10_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-09-10_radar_openaiplugins|openai/plugins]] · [link](https://github.com/openai/plugins)
- [[2026-09-09_radar_vllm-projectagentic-api|vllm-project/agentic-api]] · [link](https://github.com/vllm-project/agentic-api)
- [[2026-09-09_radar_mukul975cve-mcp-server|mukul975/cve-mcp-server]] · [link](https://github.com/mukul975/cve-mcp-server)
- [[2026-09-09_radar_huggingfacefunes|huggingface/funes]] · [link](https://github.com/huggingface/funes)
- [[2026-09-09_radar_bytedancedeer-flow|bytedance/deer-flow]] · [link](https://github.com/bytedance/deer-flow)
- [[2026-09-09_radar_jo-inccamofox-browser|jo-inc/camofox-browser]] · [link](https://github.com/jo-inc/camofox-browser)
- [[2026-09-08_radar_openaiskills|openai/skills]] · [link](https://github.com/openai/skills)
- [[2026-09-08_radar_mixelpixxKonnect|mixelpixx/Konnect]] · [link](https://github.com/mixelpixx/Konnect)
- [[2026-08-29_radar_Agenta-AIagenta|Agenta-AI/agenta]] · [link](https://github.com/Agenta-AI/agenta)
- [[2026-08-29_radar_microsofthve-core|microsoft/hve-core]] · [link](https://github.com/microsoft/hve-core)
- [[2026-08-29_radar_livekitagents|livekit/agents]] · [link](https://github.com/livekit/agents)
- [[2026-08-29_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [[2026-08-28_radar_agentgatewayagentgateway|agentgateway/agentgateway]] · [link](https://github.com/agentgateway/agentgateway)
- [[2026-08-28_radar_andrewyngaisuite|andrewyng/aisuite]] · [link](https://github.com/andrewyng/aisuite)
- [[2026-08-28_radar_open-webuiopen-webui|open-webui/open-webui]] · [link](https://github.com/open-webui/open-webui)
- [[2026-08-28_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-28_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)
- [[2026-09-03_radar_YishenTuclaudian|YishenTu/claudian]] · [link](https://github.com/YishenTu/claudian)
- [[2026-09-03_radar_farion1231cc-switch|farion1231/cc-switch]] · [link](https://github.com/farion1231/cc-switch)
- [[2026-09-03_radar_raineworkmux|raine/workmux]] · [link](https://github.com/raine/workmux)
- [[2026-09-03_radar_browser-usevideo-use|browser-use/video-use]] · [link](https://github.com/browser-use/video-use)
- [[2026-09-03_radar_Imbad0202academic-research-ski|Imbad0202/academic-research-skills]] · [link](https://github.com/Imbad0202/academic-research-skills)
- [[2026-09-01_radar_openinterpreteropeninterpreter|openinterpreter/openinterpreter]] · [link](https://github.com/openinterpreter/openinterpreter)
- [[2026-09-01_radar_punkpeyeawesome-mcp-servers|punkpeye/awesome-mcp-servers]] · [link](https://github.com/punkpeye/awesome-mcp-servers)
- [[2026-09-01_radar_mobile-nextmobile-mcp|mobile-next/mobile-mcp]] · [link](https://github.com/mobile-next/mobile-mcp)
- [[2026-09-01_radar_agent0aiagent-zero|agent0ai/agent-zero]] · [link](https://github.com/agent0ai/agent-zero)
- [[2026-09-01_radar_Waishnavdevspace|Waishnav/devspace]] · [link](https://github.com/Waishnav/devspace)
- [[2026-08-31_radar_lingfengQAQwebnovel-writer|lingfengQAQ/webnovel-writer]] · [link](https://github.com/lingfengQAQ/webnovel-writer)

## Liên quan
- [[Radar — Giao thức MCP & Công cụ bảo mật-chuyên dụng cho AI Agent]]
- [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Khung phát triển AI Agent]]
- [[Radar — Hệ sinh thái AI Agent & Model Context Protocol (MCP)]]
- [[Radar — Giao thức MCP & Tích hợp Kỹ năng mở rộng cho AI Agent]]
- [[Radar — Hệ sinh thái AI Agent & Model Context Protocol (MCP) (chi tiết)]]
- [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Khung phát triển AI Agent (chi tiết)]]
