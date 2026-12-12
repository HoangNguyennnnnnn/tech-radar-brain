---
source_count: 21
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống]] · 21 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Hệ sinh thái [[AI Agent]] cho lập trình và tự động hóa đang phát triển mạnh mẽ theo hướng đa đại lý (multi-agent) và tương tác trực tiếp với môi trường hệ điều hành:
- **Điều phối và Quản lý Đại lý ([[Radar — Hệ sinh thái Agent & Công cụ hỗ trợ (Frameworks & Orchestration)|Orchestration]] & Switching):** *[[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống|CLI Agent Orchestrator]] (CAO)* quản lý các đại lý CLI trong các phiên tmux cô lập; *CC-Switch CLI* hỗ trợ quản lý và chuyển đổi nhanh giữa Claude Code, Codex, Gemini, OpenCode; *HarnessRouter* triển khai chuẩn UHP với API tương thích OpenAI Responses giúp kết nối 30 cấu hình đại lý khác nhau để tối ưu chi phí và độ trễ. Các ứng dụng desktop như *Orkas*, *Kiro Crew* và *OpenBot* cung cấp không gian làm việc cục bộ cho phép nhiều AI đại lý phân chia công việc, giao tiếp agent-to-agent và chạy tự động.
- **Tương tác môi trường & Thiết bị:** *phone-harness* cho phép đại lý điều khiển iPhone (qua iPhone Mirroring) hoặc Android (qua ADB) với thao tác vuốt, chạm, gõ phím mà không cần cài thêm ứng dụng trên điện thoại; *[[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|agent-desktop]]* giúp đại lý đọc và thao tác ứng dụng máy tính thông qua cây truy cập ([[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|Accessibility tree]]) ở định dạng [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]]; *[[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|pi-subagents]]* mở rộng cho Pi chia nhỏ công việc cho các đại lý con xử lý bất đồng bộ.
- **Khung đại lý & Ghi nhận quy trình:** *AgentScope 2.0* ra mắt các tính năng giọng nói (WebRTC, voice cloning) và hỗ trợ quy trình SOP đa bước; *Skill Recorder* của Microsoft ghi lại các thao tác nhấp chuột, chuyển cửa sổ, lệnh terminal của người dùng rồi dùng Copilot SDK tái tạo thành Skill ([[Radar — Tính năng tạo Skill và tham chiếu tài liệu trên Gemini Chrome|SKILL.md]]) hoặc Automation tái sử dụng được; *mini-swe-agent* chứng minh [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|thiết kế agent]] cực giản (khoảng 100 dòng mã Python) vẫn đạt kết quả cao trên bảng xếp hạng [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]] (>74%).
---
Việc ứng dụng AI đang chuyển dịch mạnh mẽ từ các cửa sổ chat đơn lẻ sang mô hình phối hợp đa agent chuyên môn hóa:
- **Khung điều phối & Giao thức**: `crewAIInc/crewAI` tiếp tục phát triển framework hỗ trợ xây dựng workflow đa agent tự trị (Crews) kết hợp luồng sự kiện (Flows). `HarnessRouter/harnessrouter` giới thiệu chuẩn Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP), đóng vai trò lớp hạ tầng chuyển đổi các backend agent (Codex, Claude Code, Pi...) thành các dịch vụ API dễ dàng hoán đổi để tối ưu chi phí và độ trễ.
- **Môi trường làm việc Đa Agent**: `Orkas-AI/Orkas`, `Anil-matcha/open-duet` và `milind-soni/OpenMausBot` cung cấp ứng dụng máy tính hỗ trợ nhóm [[AI Agent]] làm việc cục bộ. Trong đó, một Chỉ huy (Commander) hoặc Lead Agent sẽ nhận mục tiêu, chia nhỏ công việc và giao cho các agent chuyên trách. `Donchitos/Claude-Code-Game-Studios` biến một phiên Claude Code thành studio game với 49 agent và 72 skill theo phân cấp quản lý thực tế.
- **Runtime & Persistence**: `herdrdev/herdr` đóng vai trò runtime chạy ngầm giữ cho terminal của agent hoạt động liên tục ngay cả khi đóng client. `JetBrains/thinkrail` giới thiệu IDE agentic tối ưu quanh agent `pi`, phân tách công việc bằng git-worktrees cách ly. `nightly-labs/openbot` và `kirodotdev/KiroCrew` cung cấp không gian làm việc tự học, tự duy trì công việc giữa các phiên. `liguobao/ds-harness-remote` hỗ trợ truy cập P2P mã hóa đầu cuối vào DeepSeek Harness từ PC, Android và Web.
- **Mở rộng & Lưu trữ trí nhớ**: `nicobailon/pi-subagents` cho phép agent Pi ủy quyền công việc cho các subagent phụ trách code review, scouting. `eugeniughelbur/obsidian-second-brain` bổ sung Crew logbook giúp các agent Claude Code, Codex, Cursor và Grok Bot dùng chung bộ nhớ lưu trữ trong Obsidian Vault.
- **Chuẩn hóa hạ tầng Agent:** HarnessRouter (Bài 58) giới thiệu chuẩn Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP) và API tương thích OpenAI Responses, cho phép đóng gói các công cụ CLI agent thành hạ tầng backend có thể hoán đổi, quản lý phiên làm việc, luồng dữ liệu và xử lý lỗi đồng nhất.
- **Môi trường làm việc đa Agent trên Desktop:** Các ứng dụng mã nguồn mở làm việc cục bộ như OpenBot (Bài 59), Orkas (Bài 40), OpenMausBot (Bài 44), KiroCrew (Bài 45) tập trung vào giao diện desktop, cho phép người dùng giao mục tiêu cho một agent chỉ huy (Commander) để phân rã công việc và điều phối các agent chuyên trách (Codex, Claude, Grok, Hermes, OpenCode) chạy song song hoặc nối tiếp.
- **Phân công và Điều phối nâng cao:**
  - AWS CAO (Bài 10) sử dụng phiên làm việc tmux cô lập để điều phối nhiều CLI agent lập trình.
  - Claude Code Game Studios (Bài 39) chia 49 agent chuyên biệt và 74 kỹ năng thành hệ thống phân cấp studio game thực tế (Director, Department Lead, Specialist).
  - `pi-subagents` (Bài 51) mở rộng công cụ Pi với khả năng ủy quyền công việc cho các agent con (subagent) thực hiện review mã, kiểm thử hoặc đào sâu mã nguồn bất đồng bộ.
- **Khung làm việc Agent tối giản & Hiện đại:**
  - AgentScope 2.0 (Bài 11) ra mắt kiến trúc tập trung vào khả năng suy luận tự do của LLM, hỗ trợ nhân bản giọng nói, hội thoại WebRTC thời gian thực và quy trình vận hành chuẩn SOP.
  - `mini-swe-agent` (Bài 17) đạt kết quả >74% trên chuẩn đánh giá [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]] Verified chỉ với khoảng 100 dòng mã Python cốt lõi cho lớp agent.
[[Radar — Xu hướng Phát triển, Hiệu năng và Ứng dụng Mô hình AI (LLM)|Xu hướng phát triển]] agent AI đang chuyển dịch mạnh mẽ từ các mô hình hội thoại đơn lẻ sang môi trường điều phối đa agent (Multi-Agent Orchestration). AWS Labs đóng góp bộ công cụ CLI Agent Orchestrator (CAO) vận hành qua tmux, cho phép agent giám sát phân chia công việc cho các agent chuyên môn chạy trên nhiều công cụ CLI như Claude Code, Codex, Kiro, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Copilot. Song song đó, dự án HarnessRouter đóng vai trò như lớp hạ tầng tự máy chủ (self-hosted) triển khai Giao thức [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Hợp nhất (UHP), giúp ứng dụng dễ dàng tích hợp và chuyển đổi qua lại giữa 30 cấu hình agent khác nhau để tối ưu hóa chi phí và tốc độ.
Ở góc độ tối ưu hóa mã nguồn, dự án mini-swe-agent từ nhóm nghiên cứu đằng sau SWE-bench đã chứng minh rằng một agent lập trình viết gọn trong 100 dòng Python vẫn có thể đạt điểm số trên 74% ở bài kiểm tra SWE-bench verified, vượt qua nhiều mô hình phức tạp. Ngược lại, đối với các quy trình công việc quy mô lớn, Claude Code Game Studios cung cấp cấu hình 49 agent chuyên biệt mô phỏng toàn bộ bộ máy một studio game (từ đạo diễn, trưởng bộ phận đến kỹ sư), còn Orkas và Kiro Crew xây dựng môi trường làm việc dài hạn trên máy tính cá nhân, duy trì bộ nhớ dự án và chạy các quy trình tự động theo lịch trình.
Về phía ứng dụng nghiên cứu và mở rộng công năng, Google Research giới thiệu PaperOrchestra - khung làm việc tự động hóa quá trình viết bài báo khoa học AI từ ghi chú thử nghiệm thô thành bản thảo LaTeX hoàn chỉnh. Dự án AgentScope 2.0 cập nhật khả năng giao tiếp giọng nói thời gian thực qua WebRTC, hỗ trợ quy trình SOP đa bước và nhân bản giọng nói, trong khi extension pi-subagents cho phép công cụ Pi ủy quyền tác vụ bất đồng bộ cho các agent con đảm nhận đánh giá mã nguồn, kiểm thử và phân tích.
Nhằm giải quyết giới hạn của một phiên trò chuyện đơn lẻ, các giải pháp điều phối đa agent tập trung vào tính tương tác và quản lý ngữ cảnh chung:
- **Chuẩn hóa API & Routing**: `HarnessRouter` triển khai Giao thức Harness Hợp nhất (UHP), chuyển đổi các công cụ harness như Codex, Claude Code, Hermes thành hạ tầng backend có thể cắm-rút, tối ưu chi phí và độ trễ. `cc-switch-cli` hỗ trợ chuyển đổi nhanh giữa các giao diện CLI agent khác nhau qua TUI.
- **Điều phối tác vụ cục bộ**: AWS phát triển `CLI Agent Orchestrator` (CAO) để giám sát và chạy song song các agent CLI trong các phiên `tmux` độc lập. `pi-subagents` cho phép agent chính ủy quyền bài toán cho các agent con làm việc bất đồng bộ.
- **Môi trường làm việc Desktop**: `Orkas`, `OpenBot` và `OpenMausBot` cung cấp ứng dụng máy tính lưu trữ trạng thái làm việc, tích hợp trình duyệt nhúng, hàng đợi công việc và khả năng trao đổi trực tiếp giữa các agent. `KiroCrew` xây dựng không gian phát triển bền vững, tự cải thiện qua thời gian.
- **Bộ nhớ chung liên Agent**: `obsidian-second-brain` (với tính năng Crew) tạo ra nhật ký chung trên tập tin Markdown local (Obsidian Vault), cho phép các agent như Claude Code, Codex, Cursor và Grok Bot truy cập cùng một ngân hàng tri thức và chia sẻ bài học rút ra sau từng tác vụ.
Lĩnh vực [[AI Agent]] đang chuyển dịch mạnh mẽ từ các trợ lý đơn lẻ sang các hệ thống phối hợp đa agent (multi-agent). Nổi bật trong xu hướng này là HarnessRouter (Bài 58), một hạ tầng mã nguồn mở triển khai giao thức chuẩn Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP), cho phép điều hướng tác vụ qua 30 loại [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] như Claude Code, Codex, Hermes hay OpenCode với API tương thích OpenAI.
Ở cấp độ môi trường làm việc dòng lệnh, AWS Labs phát triển CLI Agent Orchestrator (CAO) (Bài 12) giúp quản lý và điều phối các agent làm việc song song hoặc nối tiếp trong các phiên tmux độc lập. Đối với nền tảng phát triển agent, AgentScope 2.0 (Bài 13) bổ sung tính năng quản lý giọng nói, đàm thoại thời gian thực qua WebRTC, hỗ trợ mô hình MiniMax và quy trình SOP nhiều bước.
Trên giao diện máy tính cá nhân, các ứng dụng local-first bùng nổ: Orkas (Bài 39) lập kế hoạch tác vụ với 16 agent chuyên biệt tích hợp sẵn; OpenBot (Bài 60) tạo không gian làm việc độc lập cho agent kèm hàng đợi tác vụ và trình duyệt tích hợp; OpenMausBot (Bài 48) cung cấp máy ảo riêng cho từng bot trong môi trường chat; Kiro Crew (Bài 49) duy trì không gian làm việc liên tục tự cải tiến; và pi-subagents (Bài 51) mở rộng công cụ Pi với khả năng phân công tác vụ bất đồng bộ cho các agent con.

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