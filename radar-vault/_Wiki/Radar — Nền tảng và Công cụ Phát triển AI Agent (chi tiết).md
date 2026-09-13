---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-31'
---

# Nền tảng và Công cụ Phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Công cụ Phát triển AI Agent]] · 15 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

Thị trường [[AI Agent]] đang chứng kiến sự bùng nổ với hàng loạt công cụ và nền tảng mới nhằm nâng cao khả năng của các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]], đặc biệt trong lĩnh vực lập trình.

Các công cụ cốt lõi như **Pi** (5) và **[[Radar — Hệ sinh thái Agent lập trình & Công cụ hỗ trợ|oh-my-pi]]** (2) cung cấp bộ công cụ AI Agent mạnh mẽ cho terminal, với khả năng chỉnh sửa code được neo bằng hash, bộ công cụ tối ưu hóa, hỗ trợ LSP và tích hợp trình duyệt. **jcode** (20) là một harness agent thế hệ mới, tập trung vào hiệu suất và khả năng tùy chỉnh cho các quy trình làm việc đa phiên, với mức tiêu thụ RAM thấp hơn đáng kể so với các đối thủ như Claude Code hay OpenCode. **pi-web** (36) cung cấp giao diện web cho Pi, giúp quản lý phiên làm việc, cấu hình model và xem trước dự án dễ dàng hơn.

Để quản lý và điều phối nhiều agent, **Orca** (8) nổi bật như một "AI Orchestrator" cho phép chạy song song các coding agent như [[Radar — Tối ưu hóa ngữ cảnh và kỹ năng cho AI Coding Agents|Codex]], ClaudeCode, [[Radar — Trợ lý lập trình AI (AI Coding Agents) & Công cụ hỗ trợ Developer|OpenCode]], hoặc Pi trong các worktree riêng biệt, theo dõi và hợp nhất kết quả. Orca còn có ứng dụng di động, chế độ thiết kế UI và tích hợp GitHub/Linear. **[[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|AstrBot]]** (22) là một framework phát triển AI Agent đa năng, tích hợp nhiều nền tảng IM, LLM và plugin, hỗ trợ sandbox cho việc thực thi code an toàn. **SkyPilot** (27) là nền tảng điện toán AI giúp quản lý và mở rộng khối lượng công việc AI trên mọi hạ tầng, với tính năng SkyPilot Sandboxes cho phép chạy code do LLM tạo ra trên Kubernetes. Danh sách **awesome-ai-agents** (29) tổng hợp hơn 300 tài nguyên về AI Agent, nhấn mạnh xu hướng các agent vượt trội hơn LLM truyền thống.

Trong quy trình phát triển phần mềm, **OpenSpec** (7) giới thiệu phương pháp phát triển dựa trên đặc tả (SDD) cho các trợ lý lập trình AI, với quy trình làm việc hướng tạo tác (artifact-guided workflow) giúp AI đề xuất, thiết kế và thực hiện các thay đổi. **Serena** (28) đóng vai trò như một IDE cho AI Agent, cung cấp các công cụ truy xuất, chỉnh sửa, tái cấu trúc và gỡ lỗi code ở cấp độ ký hiệu thông qua giao thức **[[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]** ([[Radar — Các tiến bộ công nghệ, ứng dụng AI mới và hoạt động gọi vốn|Model Context Protocol]]). **[[Radar — Tác nhân AI tự động hóa Quy trình & Giao dịch|git-ai]]** (12) là một [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|tiện ích]] mở rộng Git giúp theo dõi code do AI tạo ra, liên kết từng dòng code với agent, model và prompt đã tạo ra nó. **[[Radar — Nền tảng và Công cụ Phát triển AI Agent|OpenCodeReview]]** (35) của Alibaba là một công cụ CLI đánh giá code bằng AI, sử dụng kiến trúc lai (hybrid architecture) để đưa ra các bình luận chính xác ở cấp độ dòng, tiết kiệm token và đạt hiệu suất cao hơn các agent đa năng.

Việc tối ưu hóa và mở rộng khả năng của agent cũng được chú trọng. **SkillOpt** (30) của Microsoft là một trình tối ưu hóa không gian văn bản, huấn luyện các "kỹ năng" ngôn ngữ tự nhiên có thể tái sử dụng cho các LLM agent thông qua các chỉnh sửa dựa trên quỹ đạo và cập nhật có kiểm định. **awesome-claude-skills** (38) là danh sách tổng hợp hơn 1000 kỹ năng và plugin cho Claude AI, cho phép agent thực hiện các hành động thực tế trên 500+ ứng dụng thông qua Composio. **text-to-cad** (37) là một thư viện kỹ năng agent chuyên biệt cho thiết kế CAD, robot và phần cứng, giúp agent tạo, kiểm tra và xử lý các tạo tác CAD.

## Nguồn (15)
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

## Liên quan
- [[Radar — Giao thức & Hạ tầng cho AI Agent]]
- [[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)]]
- [[Radar — Hệ sinh thái Agent lập trình & Công cụ hỗ trợ]]
- [[Radar — Giải pháp AI chuyên biệt và Ứng dụng]]