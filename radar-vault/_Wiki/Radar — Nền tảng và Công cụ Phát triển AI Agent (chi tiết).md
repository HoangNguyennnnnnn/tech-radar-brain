---
source_count: 30
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-17
---

# Nền tảng và Công cụ Phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Công cụ Phát triển AI Agent]] · 30 nguồn · 🗓 2026-09-17

## Tổng hợp đầy đủ

Thị trường [[AI Agent]] đang chứng kiến sự bùng nổ với hàng loạt công cụ và nền tảng mới nhằm nâng cao khả năng của các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]], đặc biệt trong lĩnh vực lập trình.

Các công cụ cốt lõi như **Pi** (5) và **[[Radar — Hệ sinh thái Agent lập trình & Công cụ hỗ trợ|oh-my-pi]]** (2) cung cấp bộ công cụ [[AI Agent]] mạnh mẽ cho [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]], với khả năng chỉnh sửa code được neo bằng hash, bộ công cụ tối ưu hóa, hỗ trợ LSP và tích hợp trình duyệt. **jcode** (20) là một harness agent thế hệ mới, tập trung vào hiệu suất và khả năng tùy chỉnh cho các quy trình làm việc đa phiên, với mức tiêu thụ RAM thấp hơn đáng kể so với các đối thủ như Claude Code hay OpenCode. **pi-web** (36) cung cấp giao diện web cho Pi, giúp quản lý phiên làm việc, cấu hình model và xem trước dự án dễ dàng hơn.

Các dự án như **OpenFang** (5) tự định vị là một "Agent Operating System" mã nguồn mở, tập trung vào các agent tự động hoạt động 24/7. **Atlas** (10) cung cấp hệ thống kiểm soát phiên bản cho các agent lập trình, theo dõi thay đổi và truy vấn chúng. **LibreChat** (17) là một bản sao ChatGPT nâng cao với nhiều tính năng agentic. **ZeroClaw** (30) là một trợ lý AI cá nhân tự động, có thể triển khai ở bất kỳ đâu. **Agent-Native** (54) là một framework TypeScript để xây dựng các ứng dụng agentic với giao diện người dùng tích hợp. **Hyperresearch** (56) biến Claude Code thành một agent nghiên cứu sâu, có khả năng thu thập, tìm kiếm và tổng hợp thông tin từ web vào một wiki có thể tìm kiếm.

Để quản lý và điều phối nhiều agent, **Orca** (8) nổi bật như một "AI Orchestrator" cho phép chạy song song các coding agent như [[Radar — Tối ưu hóa ngữ cảnh và kỹ năng cho AI Coding Agents|Codex]], ClaudeCode, [[Radar — Trợ lý lập trình AI (AI Coding Agents) & Công cụ hỗ trợ Developer|OpenCode]], hoặc Pi trong các worktree riêng biệt, theo dõi và hợp nhất kết quả. Orca còn có ứng dụng di động, chế độ thiết kế UI và tích hợp GitHub/Linear. **Orca** (47) cũng là một "AI Orchestrator" cho phép chạy nhiều agent lập trình song song. **[[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|AstrBot]]** (22) là một framework phát triển [[AI Agent]] đa năng, tích hợp nhiều nền tảng IM, LLM và plugin, hỗ trợ sandbox cho việc thực thi code an toàn. **SkyPilot** (27) là nền tảng điện toán AI giúp quản lý và mở rộng khối lượng công việc AI trên mọi hạ tầng, với tính năng SkyPilot Sandboxes cho phép chạy code do LLM tạo ra trên Kubernetes. Danh sách **awesome-ai-agents** (29) tổng hợp hơn 300 tài nguyên về [[AI Agent]], nhấn mạnh xu hướng các agent vượt trội hơn LLM truyền thống.

Trong quy trình phát triển phần mềm, **OpenSpec** (7) giới thiệu phương pháp phát triển dựa trên đặc tả (SDD) cho các trợ lý lập trình AI, với quy trình làm việc hướng tạo tác (artifact-guided workflow) giúp AI đề xuất, thiết kế và thực hiện các thay đổi. **Serena** (28) đóng vai trò như một IDE cho [[AI Agent]], cung cấp các công cụ truy xuất, chỉnh sửa, tái cấu trúc và gỡ lỗi code ở cấp độ ký hiệu thông qua giao thức **[[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]** ([[Radar — Các tiến bộ công nghệ, ứng dụng AI mới và hoạt động gọi vốn|Model Context Protocol]]). **[[Radar — Tác nhân AI tự động hóa Quy trình & Giao dịch|git-ai]]** (12) là một [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|tiện ích]] mở rộng Git giúp theo dõi code do AI tạo ra, liên kết từng dòng code với agent, model và prompt đã tạo ra nó. **[[Radar — Nền tảng và Công cụ Phát triển AI Agent|OpenCodeReview]]** (35) của Alibaba là một công cụ CLI đánh giá code bằng AI, sử dụng kiến trúc lai (hybrid architecture) để đưa ra các bình luận chính xác ở cấp độ dòng, tiết kiệm token và đạt hiệu suất cao hơn các agent đa năng. **OpenCodeReview** (40) là công cụ đánh giá mã nguồn AI, có khả năng tạo bình luận chi tiết ở cấp độ dòng mã. **PentAGI** (48) là hệ thống [[AI Agent]] tự động cho các tác vụ kiểm thử thâm nhập.

Việc tối ưu hóa và mở rộng khả năng của agent cũng được chú trọng. **SkillOpt** (30) của Microsoft là một trình tối ưu hóa không gian văn bản, huấn luyện các "kỹ năng" ngôn ngữ tự nhiên có thể tái sử dụng cho các LLM agent thông qua các chỉnh sửa dựa trên quỹ đạo và cập nhật có kiểm định. **awesome-claude-skills** (38) là danh sách tổng hợp hơn 1000 kỹ năng và plugin cho Claude AI, cho phép agent thực hiện các hành động thực tế trên 500+ ứng dụng thông qua Composio. **text-to-cad** (37) là một thư viện kỹ năng agent chuyên biệt cho thiết kế CAD, robot và phần cứng, giúp agent tạo, kiểm tra và xử lý các tạo tác CAD.

**[[Radar — Khung phát triển & Kỹ năng cho AI Agent|Claude Skills]]** (6) và **Agent Skills** (37) cung cấp các bộ kỹ năng chuyên biệt cho các agent lập trình, giúp chúng hoạt động hiệu quả hơn với các framework như NestJS, React, v.v. **Nango** (26) giúp xây dựng tích hợp sản phẩm với AI, kết nối ứng dụng với hơn 1000 API. **Gemini Skills** (52) cung cấp các kỹ năng cho API Gemini.

Các dự án khác như **TencentDB-Agent-Memory** (41) tập trung vào việc tạo ra "bộ nhớ" cho các nhóm AI Agent, biến cuộc trò chuyện, tài liệu và mã nguồn thành các tài sản có thể tái sử dụng. **System Prompts Leaks** (55) thu thập các prompt hệ thống bị rò rỉ từ các mô hình AI lớn, cung cấp cái nhìn sâu sắc về cách chúng hoạt động. **[[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|AI Engineer Coach]]** (34) phân tích việc sử dụng trợ lý AI để đưa ra các đề xuất cải thiện. **Dictionary of [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI Coding]]** (32) giải thích các thuật ngữ chuyên ngành [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]] bằng ngôn ngữ đơn giản.

## Nguồn (30)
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