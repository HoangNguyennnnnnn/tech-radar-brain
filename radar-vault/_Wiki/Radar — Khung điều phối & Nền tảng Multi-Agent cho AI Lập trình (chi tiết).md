---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-29
---

# Khung điều phối & Nền tảng Multi-Agent cho AI Lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung điều phối & Nền tảng Multi-Agent cho AI Lập trình]] · 9 nguồn · 🗓 2026-11-29

## Tổng hợp đầy đủ

[[Radar — Xu hướng Phát triển, Hiệu năng và Ứng dụng Mô hình AI (LLM)|Xu hướng phát triển]] agent AI đang chuyển dịch mạnh mẽ từ các mô hình hội thoại đơn lẻ sang môi trường điều phối đa agent (Multi-Agent Orchestration). AWS Labs đóng góp bộ công cụ CLI Agent Orchestrator (CAO) vận hành qua tmux, cho phép agent giám sát phân chia công việc cho các agent chuyên môn chạy trên nhiều công cụ CLI như Claude Code, Codex, Kiro, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Copilot. Song song đó, dự án HarnessRouter đóng vai trò như lớp hạ tầng tự máy chủ (self-hosted) triển khai Giao thức Harness Hợp nhất (UHP), giúp ứng dụng dễ dàng tích hợp và chuyển đổi qua lại giữa 30 cấu hình agent khác nhau để tối ưu hóa chi phí và tốc độ.

Ở góc độ tối ưu hóa mã nguồn, dự án mini-swe-agent từ nhóm nghiên cứu đằng sau SWE-bench đã chứng minh rằng một agent lập trình viết gọn trong 100 dòng Python vẫn có thể đạt điểm số trên 74% ở bài kiểm tra SWE-bench verified, vượt qua nhiều mô hình phức tạp. Ngược lại, đối với các quy trình công việc quy mô lớn, Claude Code Game Studios cung cấp cấu hình 49 agent chuyên biệt mô phỏng toàn bộ bộ máy một studio game (từ đạo diễn, trưởng bộ phận đến kỹ sư), còn Orkas và Kiro Crew xây dựng môi trường làm việc dài hạn trên máy tính cá nhân, duy trì bộ nhớ dự án và chạy các quy trình tự động theo lịch trình.

Về phía ứng dụng nghiên cứu và mở rộng công năng, Google Research giới thiệu PaperOrchestra - khung làm việc tự động hóa quá trình viết bài báo khoa học AI từ ghi chú thử nghiệm thô thành bản thảo LaTeX hoàn chỉnh. Dự án AgentScope 2.0 cập nhật khả năng giao tiếp giọng nói thời gian thực qua WebRTC, hỗ trợ quy trình SOP đa bước và nhân bản giọng nói, trong khi extension pi-subagents cho phép công cụ Pi ủy quyền tác vụ bất đồng bộ cho các agent con đảm nhận đánh giá mã nguồn, kiểm thử và phân tích.

---

## Nguồn (9)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)