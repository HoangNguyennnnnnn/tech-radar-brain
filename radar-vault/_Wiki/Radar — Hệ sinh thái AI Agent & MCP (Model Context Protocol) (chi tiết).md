---
source_count: 58
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-19
---

# Hệ sinh thái AI Agent & MCP (Model Context Protocol) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)]] · 58 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

Hệ sinh thái AI đang chuyển dịch mạnh mẽ từ các mô hình ngôn ngữ thuần túy sang các hệ thống "Agentic" có khả năng thực thi tác vụ. Các dự án như `teamai-cli` hay `learn-claude-code` cung cấp hạ tầng để các nhóm phát triển có thể đồng bộ hóa quy tắc và kỹ năng cho Agent. Các công cụ như `HexStrike` (bảo mật) và `Konnect` (PCB design) minh chứng cho việc Agent không chỉ viết code mà còn có thể điều khiển các phần mềm chuyên dụng thông qua MCP. Ngoài ra, vấn đề "bộ nhớ" của Agent được giải quyết bằng các giải pháp như `funes` (lưu trữ phiên làm việc) và `CocoIndex` (đồng bộ dữ liệu ngữ cảnh), giúp Agent hoạt động hiệu quả hơn trong các tác vụ dài hạn.
- **[[Radar — Hệ sinh thái AI Agent & Nền tảng cộng tác lập trình|Agenta]]**: Cho phép tự lưu trữ (self-host) để chạy agent cục bộ bằng tài khoản Claude hoặc ChatGPT hiện có mà không cần qua API tính phí theo lượt. Hỗ trợ các tiêu chuẩn agent mở như AGENTS.md, MCP server.
- **Agentgateway**: Proxy mã nguồn mở cung cấp bảo mật, giám sát và quản trị cho giao tiếp agent-to-LLM, agent-to-tool và agent-to-agent. Hỗ trợ định tuyến suy luận thông minh dựa trên hiệu suất GPU và [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM|KV cache]].
- **[[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|LiveKit Agents]]**: Hỗ trợ tích hợp STT, LLM, [[Radar — Công nghệ Âm thanh & Video AI|TTS]], WebRTC và phát hiện lượt nói bằng mô hình transformer để giảm thiểu gián đoạn khi giao tiếp bằng giọng nói.
- **HVE Core (Microsoft)**: Khung phát triển SDLC dựa trên agent, cung cấp các khối xây dựng có cấu trúc bao gồm agent chuyên biệt, prompt lặp lại, hướng dẫn viết code và kỹ năng được xác thực cho GitHub Copilot.
- **OpenWorker & aisuite**: Thư viện aisuite của Andrew Ng cung cấp giao diện API Chat Completions thống nhất giữa nhiều nhà cung cấp LLM (OpenAI, Anthropic, Google, Ollama). OpenWorker là ứng dụng máy tính xây dựng trên [[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)|aisuite]] để thực hiện các tác vụ như đọc file, kết nối Slack/email, tạo [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]].
- **Deep Agents (LangChain)**: Khung quản lý agent tích hợp sẵn (batteries-included) chạy trên LangGraph, hỗ trợ sub-agent, quản lý ngữ cảnh, bộ nhớ dài hạn và phê duyệt từ con người (human-in-the-loop).
- **Chrome DevTools MCP**: Cho phép các agent lập trình (Claude, Cursor, Copilot) điều khiển và kiểm tra trình duyệt Chrome trực tiếp thông qua giao thức MCP và Puppeteer.
- **Directus**: Nền tảng backend cộng tác tích hợp sẵn MCP server gốc, cho phép các [[AI Agent]] tương tác trực tiếp với cơ sở dữ liệu SQL thông qua quyền hạn chi tiết.
- **Sự trỗi dậy của MCP và kết nối cục bộ**: Giao thức Model Context Protocol (MCP) đang trở thành tiêu chuẩn để kết nối các mô hình trí tuệ nhân tạo với môi trường máy tính của người dùng. Dự án `awesome-mcp-servers` (34) đóng vai trò là danh mục tổng hợp các máy chủ MCP do cộng đồng phát triển. `DevSpace` (53) là một máy chủ MCP tự lưu trữ (self-hosted) cho phép ChatGPT hoặc các agent khác truy cập, đọc, sửa và chạy mã trực tiếp trong các dự án cục bộ thông qua một đường hầm bảo mật (tunnel) do người dùng kiểm soát. `mobile-mcp` (36) mở rộng khả năng này sang mảng di động, cho phép các AI agent tự động hóa thao tác và cào dữ liệu trên thiết bị iOS, Android thật hoặc giả lập mà không cần kiến thức chuyên sâu về hệ điều hành.
- **Môi trường thực thi toàn diện cho Agent**: `Agent Zero` (50) cung cấp một hệ điều hành Linux ảo chạy trong Docker, tích hợp trình duyệt có chú thích DOM, khả năng cộng tác tài liệu trực tiếp và cơ chế điều phối đa đại lý (multi-agent). `Open Interpreter` (33) tập trung tối ưu hóa cho các mô hình chi phí thấp, đặc biệt là việc tích hợp mô hình Kimi K3 (2,8 nghìn tỷ tham số, cửa sổ ngữ cảnh 1 triệu token từ Moonshot AI) thông qua việc viết lại bộ khung Kimi Code bằng Rust.
- **Quản lý và lập trình song song**: `Workmux` (11) kết hợp git worktrees và tmux để tạo ra các môi trường phát triển cô lập, cho phép chạy nhiều AI agent song song trên các nhánh tính năng khác nhau mà không lo xung đột mã nguồn. `CC Switch` (8) hoạt động như một trình quản lý All-in-One trên desktop giúp người dùng dễ dàng cấu hình và chuyển đổi qua lại giữa các công cụ agent như Claude Code, Codex, Gemini CLI, Grok Build và Hermes Agent. `Claudian` (3) là một plugin dành cho Obsidian, biến vault ghi chú cá nhân thành thư mục làm việc trực tiếp của các agent như Claude Code hay Codex.
- **Kỹ năng chuyên biệt hóa (Agent Skills)**:
  - `video-use` (21): Cho phép người dùng trò chuyện với Claude Code để biên tập video tự động (cắt khoảng lặng, chỉnh màu bằng ffmpeg, chèn phụ đề, tạo hiệu ứng chuyển cảnh).
  - `academic-research-skills` (25): Bộ kỹ năng cho Claude Code hỗ trợ toàn bộ quy trình nghiên cứu học thuật từ tìm kiếm tài liệu, định dạng trích dẫn, kiểm tra tính nhất quán logic đến hiệu chỉnh văn phong.
  - `webnovel-writer` (59): Hệ thống hỗ trợ sáng tác truyện dài tập (quy mô tới 2 triệu chữ) chạy trên Claude Code, giải quyết triệt để vấn đề "mất trí nhớ" và ảo giác của LLM bằng cách tự động cập nhật trạng thái nhân vật, cốt truyện và đồng bộ vào cơ sở dữ liệu sau mỗi chương viết ra.
---
Hệ sinh thái [[AI Agent]] đang chuyển dịch mạnh mẽ sang việc chuẩn hóa giao tiếp thông qua MCP. Các SDK chính thức từ Model Context Protocol (bài 6, 50) cho phép các ứng dụng cung cấp ngữ cảnh cho LLM một cách nhất quán. Các công cụ như `chrome-devtools-mcp` (bài 30) và `agent-browser` (bài 36) cho phép agent tương tác trực tiếp với trình duyệt, trong khi `microsandbox` (bài 38) và `nono` (bài 53) giải quyết bài toán bảo mật bằng cách chạy các tác vụ trong môi trường cô lập (microVM) mà không cần cấu hình phức tạp. Các kho lưu trữ như `awesome-copilot` (bài 25) đóng vai trò là trung tâm tri thức, cung cấp các kỹ năng (skills) và cấu hình để tối ưu hóa trải nghiệm lập trình với AI.
Dưới đây là bản cập nhật tổng hợp tin công nghệ đã được tích hợp đầy đủ thông tin mới theo đúng các nguyên tắc yêu cầu:
- **Sự phát triển của giao thức MCP**: Model Context Protocol (MCP) đang nhanh chóng trở thành tiêu chuẩn kết nối ngữ cảnh giữa LLM và các công cụ bên ngoài. Phiên bản TypeScript SDK v2 (bài 36) đã chính thức được phát hành để hỗ trợ đặc tả MCP mới nhất (2026-07-28), tối ưu hóa thư viện cho cả máy chủ (server) và máy khách (client). Phiên bản đặc tả mới này đi kèm các gói `@modelcontextprotocol/server` và `@modelcontextprotocol/client`, hỗ trợ đa dạng môi trường chạy bao gồm Node.js, [[Radar — Công cụ phát triển & Quản lý môi trường lập trình|Bun]] và [[Radar — Thư viện lập trình & Framework cốt lõi|Deno]].
- **Tích hợp từ các nền tảng lớn**:
  - **[[Radar — Khung kết nối phần mềm thiết kế Flora Ivy|Figma]]** (bài 28): Cung cấp [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)|Figma MCP]] server cho phép AI agent truy cập thông tin thiết kế trực tiếp để chuyển đổi file thiết kế Figma thành mã nguồn, thậm chí vẽ và chỉnh sửa trực tiếp trên canvas. Tính năng ghi canvas (write to canvas) hiện đang thử nghiệm miễn phí trong giai đoạn Beta (có giới hạn cuộc gọi theo gói tài khoản).
  - **Directus** (bài 49): Tích hợp MCP server gốc, giúp các AI agent tương tác trực tiếp với dữ liệu SQL thông qua phân quyền chi tiết.
  - **Google Stitch** (bài 55): Ra mắt thư viện Stitch Design Skills tuân thủ tiêu chuẩn mở Agent Skills, tương thích với Claude Code, Cursor và Gemini CLI.
  - **Google Workspace CLI (`gws`)**: Hỗ trợ hơn 40 kỹ năng AI Agent, tự động xây dựng giao diện dòng lệnh động từ Google Discovery Service để tương tác với các dịch vụ như Drive, [[Radar — Bảo mật dữ liệu trên ứng dụng email Sunflower AI|Gmail]], Calendar, v.v.
- **Quản lý bộ nhớ và kỹ năng chuyên biệt**:
  - **[[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory)|TencentDB Agent Memory]]** (bài 9): Giải quyết bài toán mất ngữ cảnh bằng cách chuyển đổi hội thoại, tài liệu và mã nguồn thành 4 loại tài sản bộ nhớ dùng chung cho các agent.
  - **[[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)|ext-apps]]** (bài 8) & **[[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)|MCP Apps]]**: Cung cấp đặc tả và SDK để xây dựng giao diện tương tác (biểu đồ, biểu mẫu, bảng điều khiển) hiển thị trực tiếp (inline) trong các trình chat AI như Claude hoặc ChatGPT. Dự án [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)|MCP Apps]] đi kèm 4 kỹ năng tự động hóa để tạo, di chuyển hoặc tích hợp UI vào máy chủ MCP hiện có.
  - **Bộ kỹ năng nội địa [[Radar — Kỹ năng và Giao thức Kết nối cho AI Agent (MCP)|k-skill]]**: Bộ kỹ năng tối ưu cho người dùng [[Radar — Phong trào Phổ cập và Thi đấu AI Toàn dân tại Hàn Quốc|Hàn Quốc]], cho phép [[AI Agent]] thực hiện các tác vụ nội địa như đặt vé tàu SRT/KTX, tra cứu kết quả xổ số, tìm kiếm lưu trữ KakaoTalk trên macOS, kiểm tra tình trạng tắc nghẽn tại Seoul mà không cần thêm lớp API trung gian.
  - **Ứng dụng bảo mật**:
    - **Trail of Bits** (bài 30): Phát hành các kỹ năng kiểm thử hợp đồng thông minh và kiểm tra an toàn GitHub Actions. Đây đồng thời là chợ ứng dụng kỹ năng dành cho Claude Code tập trung vào nghiên cứu bảo mật, phát hiện lỗ hổng và kiểm toán mã nguồn (đặc biệt là bảo mật hợp đồng thông minh trên 6 blockchain khác nhau).
    - **`reverse-skill`** (bài 35): Cung cấp bộ công cụ tự động hóa pentest và dịch ngược mã nguồn dành riêng cho [[AI Agent]].
    - **`HexStrike AI`** (bài 25): Cung cấp máy chủ MCP bảo mật nâng cao (HexStrike AI MCP Agents) tích hợp hơn 150 công cụ an ninh mạng và 12 agent tự trị phục vụ [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]], săn lỗi nhận thưởng ([[Radar — Gia tăng nguy cơ tấn công mạng hỗ trợ bởi AI và phản ứng của Chính phủ Mỹ|bug bounty]]) và giải CTF.

## Nguồn (58)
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
- [[2026-08-01_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-01_radar_google-labs-codestitch-skills|google-labs-code/stitch-skills]] · [link](https://github.com/google-labs-code/stitch-skills)
- [[2026-08-01_radar_modelcontextprotocoltypescript|modelcontextprotocol/typescript-sdk]] · [link](https://github.com/modelcontextprotocol/typescript-sdk)
- [[2026-08-01_radar_openaicodex|openai/codex]] · [link](https://github.com/openai/codex)
- [[2026-08-01_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-08-01_radar_githubawesome-copilot|github/awesome-copilot]] · [link](https://github.com/github/awesome-copilot)
- [[2026-08-01_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [[2026-07-31_radar_vercel-labsagent-browser|vercel-labs/agent-browser]] · [link](https://github.com/vercel-labs/agent-browser)
- [[2026-07-31_radar_superradcompanymicrosandbox|superradcompany/microsandbox]] · [link](https://github.com/superradcompany/microsandbox)
- [[2026-07-31_radar_modelcontextprotocolrust-sdk|modelcontextprotocol/rust-sdk]] · [link](https://github.com/modelcontextprotocol/rust-sdk)
- [[2026-07-31_radar_microsoftazure-devops-mcp|microsoft/azure-devops-mcp]] · [link](https://github.com/microsoft/azure-devops-mcp)
- [[2026-07-31_radar_nolabs-ainono|nolabs-ai/nono]] · [link](https://github.com/nolabs-ai/nono)
- [[2026-07-31_radar_microsoftflint-chart|microsoft/flint-chart]] · [link](https://github.com/microsoft/flint-chart)
- [[2026-08-03_radar_rohitg00agentmemory|rohitg00/agentmemory]] · [link](https://github.com/rohitg00/agentmemory)
- [[2026-08-03_radar_Zipstackunstract|Zipstack/unstract]] · [link](https://github.com/Zipstack/unstract)
- [[2026-08-03_radar_NomaDamask-skill|NomaDamas/k-skill]] · [link](https://github.com/NomaDamas/k-skill)
- [[2026-08-02_radar_trailofbitsskills|trailofbits/skills]] · [link](https://github.com/trailofbits/skills)
- [[2026-08-02_radar_zhaoxuya520reverse-skill|zhaoxuya520/reverse-skill]] · [link](https://github.com/zhaoxuya520/reverse-skill)
- [[2026-08-02_radar_modelcontextprotocolext-apps|modelcontextprotocol/ext-apps]] · [link](https://github.com/modelcontextprotocol/ext-apps)
- [[2026-08-02_radar_googleworkspacecli|googleworkspace/cli]] · [link](https://github.com/googleworkspace/cli)
- [[2026-08-02_radar_figmamcp-server-guide|figma/mcp-server-guide]] · [link](https://github.com/figma/mcp-server-guide)
- [[2026-08-02_radar_0x4m4hexstrike-ai|0x4m4/hexstrike-ai]] · [link](https://github.com/0x4m4/hexstrike-ai)
- [[2026-08-02_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)