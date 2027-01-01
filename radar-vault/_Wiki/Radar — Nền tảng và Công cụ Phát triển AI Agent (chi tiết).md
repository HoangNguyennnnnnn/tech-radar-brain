---
source_count: 73
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-01
---

# Nền tảng và Công cụ Phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Công cụ Phát triển AI Agent]] · 73 nguồn · 🗓 2026-11-01

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật, tích hợp đầy đủ và tối ưu hóa các thông tin cũ và mới:

# BẢN TỔNG HỢP TIN CÔNG NGHỆ: AI AGENT & HỆ SINH THÁI

Thị trường [[AI Agent]] đang chứng kiến sự bùng nổ với hàng loạt công cụ và nền tảng mới nhằm nâng cao khả năng của các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]], đặc biệt trong lĩnh vực lập trình. Làn sóng này đang chuyển dịch mạnh mẽ từ các chatbot đơn lẻ sang các hệ thống đa agent (multi-agent) có khả năng phối hợp phức tạp, chạy cục bộ, hướng tới các khung phát triển có định kiểu (typed frameworks), các môi trường phát triển tích hợp (IDE agentic) và khả năng tự lưu trữ (self-hosted).

### Công cụ và Framework phát triển Agent
- **Pi** (5) và **[[Radar — Hệ sinh thái Agent lập trình & Công cụ hỗ trợ|oh-my-pi]]** (2): Cung cấp bộ công cụ [[AI Agent]] mạnh mẽ cho [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]], với khả năng chỉnh sửa code được neo bằng hash, bộ công cụ tối ưu hóa, hỗ trợ LSP và tích hợp trình duyệt.
- **jcode** (20): [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] agent thế hệ mới, tập trung vào hiệu suất và khả năng tùy chỉnh cho các quy trình làm việc đa phiên, tiêu thụ RAM thấp.
- **pi-web** (36): Cung cấp giao diện web cho Pi, giúp quản lý phiên làm việc, cấu hình model và xem trước dự án.
- **[[Radar — Hệ sinh thái và Framework phát triển AI Agent|OpenFang]]** (5): "Agent Operating System" mã nguồn mở, tập trung vào các agent tự động hoạt động 24/7.
- **Agent-Native** (54): Framework TypeScript để xây dựng các ứng dụng agentic với giao diện người dùng tích hợp.
- **[[Radar — Nền tảng và Công cụ Phát triển AI Agent|Pydantic AI]]**: SDK Python hỗ trợ định kiểu toàn diện (typed end-to-end) cho agent và xây dựng vòng lặp agent hướng kiểu (typed agent loop), tích hợp tạo ảnh, xử lý giọng nói, nhúng (embeddings), Pydantic Graph (luồng kiểm soát), Pydantic Evals (kiểm thử), cùng Pydantic Logfire (tích hợp sẵn khả năng quan sát) và [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Pydantic AI]] Gateway để giám sát chi phí thời gian thực.
- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|VoltAgent]]**: Nền tảng kỹ nghệ [[AI Agent]] mã nguồn mở gồm Framework TypeScript ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]], RAG, Guardrails, MCP, Voice, Workflow) và VoltOps Console để giám sát, đánh giá và triển khai agent trong sản xuất, hỗ trợ hệ thống đa agent với agent giám sát (supervisor).
- **[[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|AstrBot]]** (22): Framework phát triển [[AI Agent]] đa năng, tích hợp nhiều nền tảng IM, LLM và plugin, hỗ trợ sandbox thực thi code an toàn.
- **Desktop CC GUI**: Cung cấp giao diện đồ họa trực quan thay thế cho dòng lệnh terminal truyền thống, hiển thị trực quan các bước suy nghĩ (thinking traces) và lượt gọi công cụ (tool calls).
- **OpenClaude** (1): CLI mã nguồn mở cho coding agent, chạy trên nhiều mô hình (OpenAI-compatible, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], GitHub Models, Ollama), quy trình terminal-first với bash, file, grep, glob, MCP và tiện ích [[Radar — Công cụ phân tích và Thuật ngữ AI Coding|VS Code]].
- **[[Radar — Nền tảng xây dựng & Chạy AI Agent cục bộ|MaxKB]]** (4): Nền tảng mã nguồn mở cho agent doanh nghiệp, tích hợp RAG pipeline, workflow mạnh mẽ, sử dụng công cụ MCP, hỗ trợ đa mô hình (private/public) và đa phương thức.
- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Cindy]]** (15): [[AI Agent]] mã nguồn mở chạy cục bộ, kết hợp nhiều [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] (Claude Code, Codex), mô hình và công cụ để điều khiển trình duyệt, máy tính và điện thoại.
- **oh-my-claudecode** (18): Điều phối đa agent cho Claude Code và OpenAI Codex CLI, phiên bản nhẹ là `gajae-code` với đường dẫn tích hợp dựa trên SDK.
- **CrewAI** (32): Framework Python cho phép các [[AI Agent]] cộng tác hiệu quả thông qua cấu trúc "Crews" và "Flows".
- **HarnessRouter** (17): Giao diện thống nhất cho nhiều loại harness AI, hỗ trợ chuyển đổi giữa các mô hình và tối ưu hóa chi phí/độ trễ.
- **OpenBot** (18, 48): Không gian làm việc desktop cho [[AI Agent]], cấp môi trường riêng biệt cho mỗi agent (trình duyệt, tệp tin, công cụ).
- **KiroCrew** (6): Không gian làm việc phát triển bền vững và tự cải thiện cho các đội ngũ agent.
- **Jan** (1): Giải pháp thay thế ChatGPT mã nguồn mở, hoạt động hoàn toàn offline.
- **[[Radar — IDE, Terminal và Ngôn ngữ Lập trình Agentic|NyaTerm]]** (3): Terminal [[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp|workspace]] hiện đại có tích hợp trợ lý AI trực tiếp.
- **Kimi Code CLI** (22): [[AI Agent]] hỗ trợ lập trình chạy trực tiếp trong terminal.
- **GenOffice** (47): Bộ ứng dụng văn phòng AI mã nguồn mở, hỗ trợ làm việc với các định dạng tệp thực tế.
- **ThinkRail** (23): Môi trường phát triển tích hợp (IDE) agentic, có khả năng tùy chỉnh linh hoạt theo quy trình làm việc của người dùng.

### Điều phối, Quản lý và Hạ tầng
- **Orca** (8, 47): "AI Orchestrator" cho phép chạy song song các coding agent (Codex, ClaudeCode, [[Radar — Trợ lý lập trình AI (AI Coding Agents) & Công cụ hỗ trợ Developer|OpenCode]], Pi) trong các worktree riêng biệt, tích hợp GitHub/Linear, ứng dụng di động và chế độ thiết kế UI.
- **OpenRig** và **Zeron**: Đóng vai trò là lớp điều khiển cục bộ (control plane), cho phép chạy đồng thời Claude Code và Codex trong cùng một hệ thống để giải quyết vấn đề quản lý và vận hành; trong đó OpenRig hỗ trợ sử dụng YAML để định nghĩa đội ngũ agent.
- **SkyPilot** (27): Nền tảng điện toán AI quản lý khối lượng công việc trên mọi hạ tầng, với SkyPilot Sandboxes chạy code trên Kubernetes.
- **[[Radar — Hạ tầng và nền tảng vận hành AI Agent ở quy mô lớn|StarNet]]**: Công cụ [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|điều phối agent]] (desktop [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) với giao diện trạm vũ trụ pixel-art sinh động giúp hình ảnh hóa trạng thái hoạt động và runtime của agent, hỗ trợ kết nối các mô hình qua OpenRouter hoặc tài khoản trực tiếp với khóa bảo mật lưu trong OS keychain.
- **AgentENV (AENV)**: Nền tảng phân tán huấn luyện học tăng cường (RL) quy mô lớn cho mô hình Kimi K3, hỗ trợ chạy hàng triệu môi trường Firecracker siêu nhanh và overlaybd để quản lý tới 1,5 triệu hình ảnh container.
- **Windows-MCP** (34): Dự án mã nguồn mở cho phép AI agent tương tác liền mạch với Windows (điều hướng file, điều khiển ứng dụng, tương tác UI, kiểm thử QA) với mọi LLM mà không cần thị giác máy tính truyền thống.
- **Herdr** (26): Runtime cho phép các [[AI Agent]] duy trì hoạt động liên tục ngay cả khi ngắt kết nối.
- **OpenMausBot** (9): Giải pháp thay thế Grok Bot mã nguồn mở, hỗ trợ tạo và quản lý nhóm các bot AI.
- **Codync** (58): Nền tảng giao tiếp cho phép nhắn tin và trao đổi công việc với các AI coding agent như đồng nghiệp.
- **Pi-subagents** (10): Tiện ích cho phép agent Pi ủy quyền và phân chia công việc cho các agent con.
- **Logto** (37): Hạ tầng xác thực và ủy quyền dành cho các ứng dụng SaaS và ứng dụng AI.
- **[[Radar — Hạ tầng & Gateway cho LLM|SMG]]** (56): Gateway LLM độc lập với engine (engine-agnostic) đạt hiệu suất cao.
- **Otari** (59): Gateway LLM tương thích với OpenAI, hỗ trợ định tuyến linh hoạt đến nhiều nhà cung cấp mô hình.

### Bộ nhớ, Dữ liệu và Tích hợp
- **Atlas** (10): Hệ thống kiểm soát phiên bản cho các agent lập trình.
- **LibreChat** (17): Bản sao ChatGPT nâng cao với nhiều tính năng agentic.
- **ZeroClaw** (30): Trợ lý AI cá nhân tự động, triển khai linh hoạt.
- **Cognee**: Nền tảng bộ nhớ AI mã nguồn mở, cung cấp giải pháp lưu trữ bộ nhớ dài hạn cục bộ bằng cách chuyển đổi tài liệu, mã nguồn và hội thoại thành đồ thị tri thức tự lưu trữ.
- **[[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|AnythingMCP]]**: Máy chủ và cổng kết nối MCP tự lưu trữ không cần code, chuyển đổi API (REST, SOAP, GraphQL, SQL...) thành công cụ tương thích MCP, hỗ trợ 265 cổng kết nối và hệ thống ERP lớn (SAP, Odoo, WooCommerce).
- **TencentDB-Agent-[[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]]** (41): Tạo "bộ nhớ" cho nhóm [[AI Agent]], biến tài liệu và mã nguồn thành tài sản tái sử dụng.
- **CodeGraph**: Đồ thị tri thức mã nguồn được lập chỉ mục trước hoàn toàn cục bộ, giảm token và số lượng cuộc gọi công cụ.
- **XERJ** (35): Công cụ tìm kiếm AI cục bộ lập chỉ mục thư mục (mã nguồn, log, PDF), giảm 40 lần token so với grep, tương thích Elasticsearch và tích hợp với Claude Code/Cursor.
- **Repowise** (9): Cung cấp thông tin tình báo [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn|codebase]] (điểm sức khỏe, tài liệu tự động, phân tích git, mã chết) thông qua MCP, giúp giảm 31.6% đầu ra của agent.
- **[[Radar — AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent|Obsidian Second Brain]]** (13): Giải pháp bộ nhớ bền vững cho nhiều [[AI Agent]], lưu trữ dưới dạng các tệp Markdown trong Obsidian.
- **Model Context Protocol (MCP) Integrations** (15, 28, 29, 37, 56, 59): Giao thức mở rộng khả năng tương tác hệ thống của agent, hỗ trợ kết nối trực tiếp với Home Assistant (15), Firebase (29) và nhiều nền tảng khác.

### Đánh giá, Kiểm thử và Kỹ năng
- **OpenSpec** (7): Phương pháp phát triển dựa trên đặc tả (SDD) cho trợ lý [[Radar — Quy trình Lập trình Kết hợp Gemini Neon và Claude Code|lập trình AI]].
- **Serena** (28): IDE cho [[AI Agent]], cung cấp công cụ truy xuất, chỉnh sửa, gỡ lỗi qua giao thức **[[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]**.
- **[[Radar — Tác nhân AI tự động hóa Quy trình & Giao dịch|git-ai]]** (12): [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|Tiện ích]] mở rộng Git liên kết code với agent/model/prompt tạo ra nó.
- **[[Radar — Nền tảng và Công cụ Phát triển AI Agent|OpenCodeReview]]** (35, 40): Công cụ CLI đánh giá code bằng AI, sử dụng kiến trúc lai để bình luận chi tiết ở cấp độ dòng.
- **[[Radar — Bảo mật AI & Kiểm thử Xâm nhập Tự động (AI Security, Red-Teaming & Pentesting)|PentAGI]]** (48): Hệ thống [[AI Agent]] tự động cho kiểm thử thâm nhập.
- **iFixAi**: Công cụ kiểm toán độc lập đánh giá vai trò agent dựa trên KPI doanh nghiệp, thực hiện 32 bài kiểm tra trong 120 giây.
- **SkillOpt** (30): Trình tối ưu hóa không gian văn bản cho các "kỹ năng" LLM agent.
- **awesome-claude-[[Radar — Tùy chỉnh và Mở rộng Khả năng AI|skills]]** (38): Danh sách 1000+ kỹ năng/plugin cho Claude qua Composio.
- **[[Radar — Thư viện Kỹ năng (Agent Skills) và Tối ưu hóa cho AI Agent|text-to-cad]]** (37): Thư viện kỹ năng chuyên biệt cho thiết kế [[Radar — Công cụ Phát triển & Nền tảng Hệ thống|CAD]], robot và phần cứng.
- **[[Radar — Khung phát triển & Kỹ năng cho AI Agent|Claude Skills]]** (6) và **Agent Skills** (35, 37): Định dạng mở và bộ kỹ năng chuyên biệt giúp nâng cao và mở rộng khả năng của các framework lập trình và [[AI Agent]].
- **[[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|Expo Skills]]** (8) và **[[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|Higgsfield AI]] [[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]** (11): Các bộ kỹ năng theo định dạng mở mở rộng năng lực xử lý cho agent.
- **Microsoft Skill Recorder** (12): Công cụ ghi lại phiên làm việc trên màn hình và tự động chuyển đổi thành Skill hoặc quy trình tự động hóa (Automation).
- **[[Radar — Tự động hóa Thiết kế Đồ họa và UI bằng AI Agent|Huashu Design]]** (16): Kỹ năng (skill) thiết kế cho phép agent tạo ra các sản phẩm thiết kế hoàn chỉnh có thể bàn giao.
- **Nango** (26): Kết nối ứng dụng với hơn 1000 API.
- **Gemini Skills** (52): Kỹ năng cho API Gemini.
- **Humanizer-zh**: Kỹ năng tùy chỉnh giúp tinh chỉnh văn bản tiếng Trung cho Claude Code.
- **Claude Code Usage Monitor**: Công cụ theo dõi hạn mức sử dụng API trên Windows.
- **Supabase Agent Skills** (2): Thư mục tài liệu/script giúp [[AI Agent]] sử dụng Supabase, tương thích 18+ agent (Claude Code, Copilot, Cursor).
- **SwiftUI Agent Skill** (21): Kỹ năng giúp AI viết mã SwiftUI thông minh, hiện đại.
- **Video Shotcraft** (31): Kỹ năng biến Claude Code/Codex thành studio thiết kế chuyển động với Remotion.
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|Agency Agents]]** (45): Ứng dụng quản lý, cài đặt và theo dõi [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|persona]] agent trên nhiều công cụ (Claude Code, Cursor, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI, v.v.).
- **REA (Reverse Engineer Anything)** (46): MCP cho reverse engineering binary/ứng dụng, tích hợp Hopper và Ghidra.
- **Decepticon** (22): Autonomous Hacking Agent cho Red Team, hỗ trợ đa nền tảng và tích hợp Claude Code/Codex.
- **e2e** (57): Framework kiểm thử end-to-end (web/di động) ghi lại và phát lại hành động, hỗ trợ [[Radar — Các Dự Án Mã Nguồn Mở Lập Trình, Kiểm Thử & Giải Trí Khác|Playwright]] và simulators.
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|pstack-claude]]** (59): Workflow agent tích hợp kiểm tra mô hình TLA+ và chứng minh Lean.
- **Video.js AI Quickstart** (26): Kỹ năng giúp AI đọc tài liệu Video.js phù hợp phiên bản để viết mã chính xác.

### Tài nguyên và Phân tích
- **awesome-ai-agents** (29): Tổng hợp hơn 300 tài nguyên về [[AI Agent]].
- **Hyperresearch** (56): Biến Claude Code thành [[Radar — Agent nghiên cứu khoa học — sinh giả thuyết, tự chạy thí nghiệm ML, quản trị|agent nghiên cứu]] sâu, tổng hợp thông tin vào wiki.
- **[[Radar — Tài liệu, Học tập & Cơ hội Nghề nghiệp (Educational Resources, System Design &|System Prompts Leaks]]** (55): Thu thập các prompt hệ thống bị rò rỉ.
- **[[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|AI Engineer Coach]]** (34): Phân tích việc sử dụng [[Radar — Niềm tin vào mô hình AI và tác hại trong đời sống|trợ lý AI]] để đưa ra đề xuất cải thiện.
- **Dictionary of [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI Coding]]** (32): Giải thích thuật ngữ chuyên ngành [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]].

## Nguồn (73)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)
- [[2026-10-15_radar_supabaseagent-skills|supabase/agent-skills]] · [link](https://github.com/supabase/agent-skills)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)
- [[2026-10-12_radar_Yeachan-Heooh-my-claudecode|Yeachan-Heo/oh-my-claudecode]] · [link](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [[2026-10-11_radar_twostrawsSwiftUI-Agent-Skill|twostraws/SwiftUI-Agent-Skill]] · [link](https://github.com/twostraws/SwiftUI-Agent-Skill)
- [[2026-10-10_radar_videojsvideojs|videojs/video.js]] · [link](https://github.com/videojs/video.js)
- [[2026-10-10_radar_Vincentwei1021video-shotcraft|Vincentwei1021/video-shotcraft]] · [link](https://github.com/Vincentwei1021/video-shotcraft)
- [[2026-10-10_radar_CursorTouchWindows-MCP|CursorTouch/Windows-MCP]] · [link](https://github.com/CursorTouch/Windows-MCP)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-08_radar_msitarzewskiagency-agents-app|msitarzewski/agency-agents-app]] · [link](https://github.com/msitarzewski/agency-agents-app)
- [[2026-10-08_radar_morlutorea|morluto/rea]] · [link](https://github.com/morluto/rea)
- [[2026-10-06_radar_tester-armye2e|tester-army/e2e]] · [link](https://github.com/tester-army/e2e)
- [[2026-10-06_radar_michael-denyerpstack-claude|michael-denyer/pstack-claude]] · [link](https://github.com/michael-denyer/pstack-claude)
- [[2026-10-02_radar_ifixai-aiiFixAi|ifixai-ai/iFixAi]] · [link](https://github.com/ifixai-ai/iFixAi)
- [[2026-10-02_radar_colbymchenrycodegraph|colbymchenry/codegraph]] · [link](https://github.com/colbymchenry/codegraph)
- [[2026-10-02_radar_pydanticpydantic-ai|pydantic/pydantic-ai]] · [link](https://github.com/pydantic/pydantic-ai)
- [[2026-10-01_radar_VoltAgentvoltagent|VoltAgent/voltagent]] · [link](https://github.com/VoltAgent/voltagent)
- [[2026-09-30_radar_topoteretescognee|topoteretes/cognee]] · [link](https://github.com/topoteretes/cognee)
- [[2026-09-30_radar_HelpCode-aianythingmcp|HelpCode-ai/anythingmcp]] · [link](https://github.com/HelpCode-ai/anythingmcp)
- [[2026-09-27_radar_mvschwarzopenrig|mvschwarz/openrig]] · [link](https://github.com/mvschwarz/openrig)
- [[2026-09-27_radar_androoAGIstarnet|androoAGI/starnet]] · [link](https://github.com/androoAGI/starnet)
- [[2026-09-28_radar_zenbu-labsterminal-browser|zenbu-labs/terminal-browser]] · [link](https://github.com/zenbu-labs/terminal-browser)
- [[2026-09-27_radar_zhukunpenglinyutongdesktop-cc-|zhukunpenglinyutong/desktop-cc-gui]] · [link](https://github.com/zhukunpenglinyutong/desktop-cc-gui)
- [[2026-09-27_radar_CodeZenoClaude-Code-Usage-Moni|CodeZeno/Claude-Code-Usage-Monitor]] · [link](https://github.com/CodeZeno/Claude-Code-Usage-Monitor)
- [[2026-09-26_radar_zeronshzeron|zeronsh/zeron]] · [link](https://github.com/zeronsh/zeron)
- [[2026-09-26_radar_kvcache-aiAgentENV|kvcache-ai/AgentENV]] · [link](https://github.com/kvcache-ai/AgentENV)
- [[2026-09-26_radar_op7418Humanizer-zh|op7418/Humanizer-zh]] · [link](https://github.com/op7418/Humanizer-zh)
- [[2026-09-17_radar_RightNow-AIopenfang|RightNow-AI/openfang]] · [link](https://github.com/RightNow-AI/openfang)
- [[2026-09-17_radar_Jeffallanclaude-skills|Jeffallan/claude-skills]] · [link](https://github.com/Jeffallan/claude-skills)
- [[2026-09-17_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-09-16_radar_rlaopeoh-my-hermes|rlaope/oh-my-hermes]] · [link](https://github.com/rlaope/oh-my-hermes)
- [[2026-09-16_radar_danny-avilaLibreChat|danny-avila/LibreChat]] · [link](https://github.com/danny-avila/LibreChat)
- [[2026-09-16_radar_NangoHQnango|NangoHQ/nango]] · [link](https://github.com/NangoHQ/nango)
- [[2026-09-15_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)
- [[2026-09-15_radar_mattpocockdictionary-of-ai-cod|mattpocock/dictionary-of-ai-coding]] · [link](https://github.com/mattpocock/dictionary-of-ai-coding)
- [[2026-09-15_radar_microsoftAI-Engineering-Coach|microsoft/AI-Engineering-Coach]] · [link](https://github.com/microsoft/AI-Engineering-Coach)
- [[2026-09-15_radar_tech-leads-clubagent-skills|tech-leads-club/agent-skills]] · [link](https://github.com/tech-leads-club/agent-skills)
- [[2026-09-15_radar_alibabaopen-code-review|alibaba/open-code-review]] · [link](https://github.com/alibaba/open-code-review)
- [[2026-09-15_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)
- [[2026-09-15_radar_ColeMurraybackground-agents|ColeMurray/background-agents]] · [link](https://github.com/ColeMurray/background-agents)
- [[2026-09-14_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-09-14_radar_vxcontrolpentagi|vxcontrol/pentagi]] · [link](https://github.com/vxcontrol/pentagi)
- [[2026-07-24_radar_can1357oh-my-pi|can1357/oh-my-pi]] · [link](https://github.com/can1357/oh-my-pi)
- [[2026-07-24_radar_earendil-workspi|earendil-works/pi]] · [link](https://github.com/earendil-works/pi)
- [[2026-07-24_radar_Fission-AIOpenSpec|Fission-AI/OpenSpec]] · [link](https://github.com/Fission-AI/OpenSpec)
- [[2026-07-24_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-07-24_radar_git-ai-projectgit-ai|git-ai-project/git-ai]] · [link](https://github.com/git-ai-project/git-ai)
- [[2026-07-24_radar_1jehuangjcode|1jehuang/jcode]] · [link](https://github.com/1jehuang/jcode)
- [[2026-07-24_radar_AstrBotDevsAstrBot|AstrBotDevs/AstrBot]] · [link](https://github.com/AstrBotDevs/AstrBot)
- [[2026-07-24_radar_skypilot-orgskypilot|skypilot-org/skypilot]] · [link](https://github.com/skypilot-org/skypilot)
- [[2026-07-24_radar_oraiosserena|oraios/serena]] · [link](https://github.com/oraios/serena)
- [[2026-07-24_radar_slavakurilyakawesome-ai-agents|slavakurilyak/awesome-ai-agents]] · [link](https://github.com/slavakurilyak/awesome-ai-agents)
- [[2026-07-24_radar_microsoftSkillOpt|microsoft/SkillOpt]] · [link](https://github.com/microsoft/SkillOpt)
- [[2026-07-24_radar_alibabaopen-code-review|alibaba/open-code-review]] · [link](https://github.com/alibaba/open-code-review)
- [[2026-07-24_radar_agegrpi-web|agegr/pi-web]] · [link](https://github.com/agegr/pi-web)
- [[2026-07-24_radar_earthtojaketext-to-cad|earthtojake/text-to-cad]] · [link](https://github.com/earthtojake/text-to-cad)
- [[2026-07-24_radar_ComposioHQawesome-claude-skill|ComposioHQ/awesome-claude-skills]] · [link](https://github.com/ComposioHQ/awesome-claude-skills)