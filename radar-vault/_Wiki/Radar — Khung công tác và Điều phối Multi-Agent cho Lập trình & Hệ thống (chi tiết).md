---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-23
---

# Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống]] · 12 nguồn · 🗓 2026-11-23

## Tổng hợp đầy đủ

Hệ sinh thái [[AI Agent]] cho lập trình và tự động hóa đang phát triển mạnh mẽ theo hướng đa đại lý (multi-agent) và tương tác trực tiếp với môi trường hệ điều hành:
- **Điều phối và Quản lý Đại lý ([[Radar — Hệ sinh thái Agent & Công cụ hỗ trợ (Frameworks & Orchestration)|Orchestration]] & Switching):** *[[Radar — Khung công tác và Điều phối Multi-Agent cho Lập trình & Hệ thống|CLI Agent Orchestrator]] (CAO)* quản lý các đại lý CLI trong các phiên tmux cô lập; *CC-Switch CLI* hỗ trợ quản lý và chuyển đổi nhanh giữa Claude Code, Codex, Gemini, OpenCode; *HarnessRouter* triển khai chuẩn UHP với API tương thích OpenAI Responses giúp kết nối 30 cấu hình đại lý khác nhau để tối ưu chi phí và độ trễ. Các ứng dụng desktop như *Orkas*, *Kiro Crew* và *OpenBot* cung cấp không gian làm việc cục bộ cho phép nhiều AI đại lý phân chia công việc, giao tiếp agent-to-agent và chạy tự động.
- **Tương tác môi trường & Thiết bị:** *phone-harness* cho phép đại lý điều khiển iPhone (qua iPhone Mirroring) hoặc Android (qua ADB) với thao tác vuốt, chạm, gõ phím mà không cần cài thêm ứng dụng trên điện thoại; *[[Radar — AI Agent điều khiển thiết bị và ghi lại quy trình công việc|agent-desktop]]* giúp đại lý đọc và thao tác ứng dụng máy tính thông qua cây truy cập ([[Radar — Khung tương tác Máy tính & Thiết bị thực cho AI Agent|Accessibility tree]]) ở định dạng [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]]; *[[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|pi-subagents]]* mở rộng cho Pi chia nhỏ công việc cho các đại lý con xử lý bất đồng bộ.
- **Khung đại lý & Ghi nhận quy trình:** *AgentScope 2.0* ra mắt các tính năng giọng nói (WebRTC, voice cloning) và hỗ trợ quy trình SOP đa bước; *Skill Recorder* của Microsoft ghi lại các thao tác nhấp chuột, chuyển cửa sổ, lệnh terminal của người dùng rồi dùng Copilot SDK tái tạo thành Skill (SKILL.md) hoặc Automation tái sử dụng được; *mini-swe-agent* chứng minh thiết kế agent cực giản (khoảng 100 dòng mã Python) vẫn đạt kết quả cao trên bảng xếp hạng [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]] (>74%).

---

## Nguồn (12)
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