---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-12-02'
status: draft
source_count: 8
---

# Khung điều phối & Môi trường làm việc đa Agent (Multi-Agent Systems & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung điều phối & Môi trường làm việc đa Agent (Multi-Agent Systems &]] · 8 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Hệ sinh thái Agent phát triển từ tác vụ đơn lẻ sang các mô hình phối hợp phức tạp:
- **AWS Labs CLI Agent Orchestrator (CAO)**: Chạy một `cao-server` nội cục quản lý các phiên terminal tmux để phân công công việc cho các CLI Agent (Claude Code, Codex, Cursor, Kiro, Qwen Code, v.v.).
- **AgentScope 2.0**: Framework agent hướng đến mô hình ngôn ngữ có khả năng suy luận cao, hỗ trợ nhân bản giọng nói (OpenAI/DashScope), WebRTC thoại thời gian thực, và điều phối theo SOP hoặc mô hình Leader-Member.
- **Desktop Workspaces (Orkas, OpenMausBot, Kiro Crew, OpenBot)**: Các ứng dụng chạy cục bộ trên máy tính (macOS/Windows/Linux) tích hợp giao diện làm việc đa agent. Quản lý danh sách tác vụ (task queue), chia sẻ tệp, trình duyệt tích hợp và kênh giao tiếp giữa các agent (agent-to-agent messaging).
- **HarnessRouter**: Cung cấp giao diện chuẩn tương thích với API OpenAI Responses để kết nối các hạ tầng chạy agent khác nhau (Codex, Claude Code, Aider, OpenHands...), tối ưu chi phí và độ trễ theo từng bài toán.
- **pi-subagents**: Tiện ích cho CLI agent Pi để khởi tạo bất đồng bộ các phiên subagent xử lý chuyên sâu như review diff, kiểm tra giả định bảo mật hoặc quét mã nguồn.

---

## Nguồn (8)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)

## Liên quan
- [[Radar — Khung tác vụ và điều phối đa AI Agent]]
- [[Radar — Hệ sinh thái AI Agent & Công cụ điều phối]]