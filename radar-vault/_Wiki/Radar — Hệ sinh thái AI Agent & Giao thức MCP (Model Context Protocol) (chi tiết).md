---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-03'
---

# Hệ sinh thái AI Agent & Giao thức MCP (Model Context Protocol) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Giao thức MCP (Model Context Protocol)]] · 9 nguồn · 🗓 2026-08-29

## Tổng hợp đầy đủ

- **[[Radar — Hệ sinh thái AI Agent & Nền tảng cộng tác lập trình|Agenta]]**: Cho phép tự lưu trữ (self-host) để chạy agent cục bộ bằng tài khoản Claude hoặc ChatGPT hiện có mà không cần qua API tính phí theo lượt. Hỗ trợ các tiêu chuẩn agent mở như AGENTS.md, MCP server.
- **Agentgateway**: Proxy mã nguồn mở cung cấp bảo mật, giám sát và quản trị cho giao tiếp agent-to-LLM, agent-to-tool và agent-to-agent. Hỗ trợ định tuyến suy luận thông minh dựa trên hiệu suất GPU và KV cache.
- **[[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|LiveKit Agents]]**: Hỗ trợ tích hợp STT, LLM, [[Radar — Công nghệ Âm thanh & Video AI|TTS]], WebRTC và phát hiện lượt nói bằng mô hình transformer để giảm thiểu gián đoạn khi giao tiếp bằng giọng nói.
- **HVE Core (Microsoft)**: Khung phát triển SDLC dựa trên agent, cung cấp các khối xây dựng có cấu trúc bao gồm agent chuyên biệt, prompt lặp lại, hướng dẫn viết code và kỹ năng được xác thực cho GitHub Copilot.
- **OpenWorker & aisuite**: Thư viện aisuite của Andrew Ng cung cấp giao diện API Chat Completions thống nhất giữa nhiều nhà cung cấp LLM (OpenAI, Anthropic, Google, Ollama). OpenWorker là ứng dụng máy tính xây dựng trên [[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)|aisuite]] để thực hiện các tác vụ như đọc file, kết nối Slack/email, tạo PDF.
- **Deep Agents (LangChain)**: Khung quản lý agent tích hợp sẵn (batteries-included) chạy trên LangGraph, hỗ trợ sub-agent, quản lý ngữ cảnh, bộ nhớ dài hạn và phê duyệt từ con người (human-in-the-loop).
- **Chrome DevTools MCP**: Cho phép các agent lập trình (Claude, Cursor, Copilot) điều khiển và kiểm tra trình duyệt Chrome trực tiếp thông qua giao thức MCP và Puppeteer.
- **Directus**: Nền tảng backend cộng tác tích hợp sẵn MCP server gốc, cho phép các AI agent tương tác trực tiếp với cơ sở dữ liệu SQL thông qua quyền hạn chi tiết.

## Nguồn (9)
- [[2026-08-29_radar_Agenta-AIagenta|Agenta-AI/agenta]] · [link](https://github.com/Agenta-AI/agenta)
- [[2026-08-29_radar_microsofthve-core|microsoft/hve-core]] · [link](https://github.com/microsoft/hve-core)
- [[2026-08-29_radar_livekitagents|livekit/agents]] · [link](https://github.com/livekit/agents)
- [[2026-08-29_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [[2026-08-28_radar_agentgatewayagentgateway|agentgateway/agentgateway]] · [link](https://github.com/agentgateway/agentgateway)
- [[2026-08-28_radar_andrewyngaisuite|andrewyng/aisuite]] · [link](https://github.com/andrewyng/aisuite)
- [[2026-08-28_radar_open-webuiopen-webui|open-webui/open-webui]] · [link](https://github.com/open-webui/open-webui)
- [[2026-08-28_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-28_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)

## Liên quan
- [[Radar — Hệ sinh thái AI Agent, giao thức MCP và công cụ hỗ trợ lập trình]]
- [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Khung phát triển AI Agent]]