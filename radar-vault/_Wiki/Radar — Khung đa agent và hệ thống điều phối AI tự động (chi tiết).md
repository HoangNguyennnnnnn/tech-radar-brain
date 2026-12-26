---
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Khung đa agent và hệ thống điều phối AI tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung đa agent và hệ thống điều phối AI tự động]] · 13 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Sự phát triển của [[AI Agent]] đang dịch chuyển từ các lệnh thoại đơn lẻ sang mô hình phối hợp đa agent (multi-agent [[Radar — Hệ sinh thái Agent & Công cụ hỗ trợ (Frameworks & Orchestration)|orchestration]]) có phân cấp và nhiệm vụ chuyên biệt. Google Cloud AI Research ra mắt PaperOrchestra, khung làm việc đa agent phân công các agent đảm nhận từng công đoạn từ lập dàn ý, tổng hợp tài liệu tham khảo, viết từng phần, hiệu chỉnh nội dung cho đến vẽ biểu đồ để tạo ra bản thảo bài báo khoa học hoàn chỉnh ở định dạng LaTeX.
Ở cấp độ hạ tầng và CLI, AWS Labs giới thiệu CLI Agent Orchestrator (CAO) chạy trên phiên tmux cô lập để điều khiển đồng thời nhiều công cụ coding CLI như Claude Code, Codex, Kiro, Gemini CLI. Tương tự, HarnessRouter triển khai Chuẩn Harness Thống nhất (UHP), đóng vai trò làm giao diện trung gian cho phép quản lý hơn 30 nền tảng agent CLI thông qua một API duy nhất tương thích với OpenAI Responses.
Về phía ứng dụng bàn làm việc (desktop workspace), các nền tảng bao gồm Orkas, OpenBot và Kiro Crew cung cấp môi trường làm việc cục bộ dai dẳng. Đội ngũ agent có thể tự chia nhỏ mục tiêu thành các việc cần làm (to-dos), tự động chạy các tác vụ định kỳ và phối hợp giữa các agent như Claude, Codex, Grok, OpenCode. Tiện ích pi-subagents mở rộng khả năng cho công cụ Pi bằng cách ủy quyền công việc cho các subagent chạy ngầm để thực hiện kiểm tra mã nguồn (code review) hoặc khảo sát song song. Ngoài ra, Claude Code Game Studios biến một phiên làm việc Claude Code thành một studio [[Radar — Coding agent làm game và AI chơi thử game|phát triển game]] với 49 agent chuyên trách theo thứ bậc từ giám đốc đến trưởng bộ phận.
---
Các khung phát triển đang thúc đẩy việc tự động hóa các quy trình công việc phức tạp thông qua [[AI Agent]]:
- **Tự động hóa nghiên cứu**: `PaperOrchestra` của Google Cloud AI Research phối hợp các agent chuyên biệt (dàn ý, tổng hợp tài liệu tham khảo, viết nội dung, vẽ biểu đồ) để chuyển đổi ghi chú thử nghiệm thô thành bản thảo bài báo khoa học dạng LaTeX sẵn sàng nộp cho các hội nghị.
- **Agent lập trình tối giản**: `mini-swe-agent` cô đọng cấu trúc agent xuống còn khoảng 100 dòng mã Python, bỏ qua các cấu hình phức tạp nhưng vẫn đạt điểm số trên 74% trên bảng xếp hạng SWE-bench verified và vượt trội hơn trong một số bài kiểm tra điểm [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]].
- **Tự động hóa [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] & Quy trình phần mềm**: `PR-Agent` là [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|công cụ mã nguồn mở]] giúp tự động rà soát, nhận xét Pull Request trên GitHub/GitLab; `Harvey` hoạt động như một đại lý bán hàng tự động, tự tìm kiếm khách hàng tiềm năng, soạn nội dung email cá nhân hóa và quản lý phản hồi dựa trên gói đăng ký Claude/Codex có sẵn. `AgentScope 2.0` hỗ trợ xử lý quy trình thao tác chuẩn (SOP) và đàm thoại giọng nói qua WebRTC.
Hệ sinh thái Agent phát triển từ tác vụ đơn lẻ sang các mô hình phối hợp phức tạp:
- **AWS Labs CLI Agent Orchestrator (CAO)**: Chạy một `cao-server` nội cục quản lý các phiên terminal tmux để phân công công việc cho các CLI Agent (Claude Code, Codex, Cursor, Kiro, Qwen Code, v.v.).
- **AgentScope 2.0**: Framework agent hướng đến mô hình ngôn ngữ có khả năng suy luận cao, hỗ trợ nhân bản giọng nói (OpenAI/DashScope), WebRTC thoại thời gian thực, và điều phối theo SOP hoặc mô hình Leader-Member.
- **Desktop Workspaces (Orkas, OpenMausBot, Kiro Crew, OpenBot)**: Các ứng dụng chạy cục bộ trên máy tính (macOS/Windows/Linux) tích hợp giao diện làm việc đa agent. Quản lý danh sách tác vụ (task queue), chia sẻ tệp, trình duyệt tích hợp và kênh giao tiếp giữa các agent (agent-to-agent messaging).
- **HarnessRouter**: Cung cấp giao diện chuẩn tương thích với API OpenAI Responses để kết nối các hạ tầng chạy agent khác nhau (Codex, Claude Code, Aider, OpenHands...), [[Radar — Anthropic thử nghiệm tính năng Resumable Messages trên Claude API|tối ưu chi phí]] và độ trễ theo từng bài toán.
- **[[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|pi-subagents]]**: [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|Tiện ích]] cho CLI agent Pi để khởi tạo [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng|bất đồng bộ]] các phiên subagent xử lý chuyên sâu như review diff, kiểm tra giả định bảo mật hoặc quét mã nguồn.
Lĩnh vực [[AI Agent]] đang chuyển dịch từ trợ lý đơn lẻ sang hệ thống đa agent (multi-agent) có phân cấp và phối hợp:
- **AWS Labs CLI Agent Orchestrator (CAO)**: Công cụ điều phối các AI coding CLI (Claude Code, Codex, Kiro, Qwen Code, v.v.) thông qua các phiên làm việc tmux cục bộ, cho phép supervisor giao việc song song hoặc nối tiếp.
- **AgentScope 2.0**: Khung tác vụ phục vụ sản xuất tích hợp quản lý/nhân bản giọng nói (tương thích OpenAI, DashScope), hỗ trợ giao tiếp hội thoại thời gian thực qua WebRTC và vận hành theo quy trình chuẩn (SOP) cũng như phân cấp TeamPipeline.
- **mini-swe-agent v2**: Dự án mã nguồn mở siêu nhỏ gọn từ đội ngũ sáng lập SWE-bench (Princeton & Stanford). Dù chỉ dùng ~100 dòng Python chính, mô hình đạt điểm số >74% trên SWE-bench verified và chạy nhanh hơn các hệ thống cồng kềnh khác.
- **Orkas & OpenMausBot**: Các ứng dụng desktop mã nguồn mở chạy local-first cho phép tạo đội ngũ bot chuyên biệt (Commander phân rã việc cho các agent chuyên môn hoặc Claude Code/Codex) để duy trì dự án, lên lịch tự động hóa và chạy trong môi trường ảo máy tính.
- **Kiro Crew**: Môi trường phát triển bền vững (persistent workspace), tự học hỏi và tự tiến hóa, cho phép các tác vụ đa bước chạy không cần giám sát liên tục.
- **pi-subagents**: Tiện ích mở rộng cho Pi 1.2.0+ hỗ trợ ủy thác công việc bất đồng bộ cho các agent con (như rà soát mã, kiểm thử, tìm kiếm thông tin) với khả năng tự cắt giảm ngữ cảnh và chia sẻ phiên.

## Nguồn (13)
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
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)