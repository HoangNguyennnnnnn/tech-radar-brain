---
type: note
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-11-25'
---

# Khung đa agent và hệ thống điều phối AI tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung đa agent và hệ thống điều phối AI tự động]] · 9 nguồn · 🗓 2026-11-21

## Tổng hợp đầy đủ

Sự phát triển của [[AI Agent]] đang dịch chuyển từ các lệnh thoại đơn lẻ sang mô hình phối hợp đa agent (multi-agent [[Radar — Hệ sinh thái Agent & Công cụ hỗ trợ (Frameworks & Orchestration)|orchestration]]) có phân cấp và nhiệm vụ chuyên biệt. Google Cloud AI Research ra mắt PaperOrchestra, khung làm việc đa agent phân công các agent đảm nhận từng công đoạn từ lập dàn ý, tổng hợp tài liệu tham khảo, viết từng phần, hiệu chỉnh nội dung cho đến vẽ biểu đồ để tạo ra bản thảo bài báo khoa học hoàn chỉnh ở định dạng LaTeX.

Ở cấp độ hạ tầng và CLI, AWS Labs giới thiệu CLI Agent Orchestrator (CAO) chạy trên phiên tmux cô lập để điều khiển đồng thời nhiều công cụ coding CLI như Claude Code, Codex, Kiro, Gemini CLI. Tương tự, HarnessRouter triển khai Chuẩn Harness Thống nhất (UHP), đóng vai trò làm giao diện trung gian cho phép quản lý hơn 30 nền tảng agent CLI thông qua một API duy nhất tương thích với OpenAI Responses.

Về phía ứng dụng bàn làm việc (desktop workspace), các nền tảng bao gồm Orkas, OpenBot và Kiro Crew cung cấp môi trường làm việc cục bộ dai dẳng. Đội ngũ agent có thể tự chia nhỏ mục tiêu thành các việc cần làm (to-dos), tự động chạy các tác vụ định kỳ và phối hợp giữa các agent như Claude, Codex, Grok, OpenCode. Tiện ích pi-subagents mở rộng khả năng cho công cụ Pi bằng cách ủy quyền công việc cho các subagent chạy ngầm để thực hiện kiểm tra mã nguồn (code review) hoặc khảo sát song song. Ngoài ra, Claude Code Game Studios biến một phiên làm việc Claude Code thành một studio phát triển game với 49 agent chuyên trách theo thứ bậc từ giám đốc đến trưởng bộ phận.

---

## Nguồn (9)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)

## Liên quan
- [[Radar — Khung phát triển Agent tự động hoá nghiên cứu và quy trình công việc]]