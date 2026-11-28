---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-28
---

# Khung điều phối và môi trường làm việc Multi-Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung điều phối và môi trường làm việc Multi-Agent]] · 8 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Lĩnh vực [[AI Agent]] đang chuyển dịch mạnh mẽ từ các trợ lý đơn lẻ sang các hệ thống phối hợp đa agent (multi-agent). Nổi bật trong xu hướng này là HarnessRouter (Bài 58), một hạ tầng mã nguồn mở triển khai giao thức chuẩn Unified Harness Protocol (UHP), cho phép điều hướng tác vụ qua 30 loại harness như Claude Code, Codex, Hermes hay OpenCode với API tương thích OpenAI.

Ở cấp độ môi trường làm việc dòng lệnh, AWS Labs phát triển CLI Agent Orchestrator (CAO) (Bài 12) giúp quản lý và điều phối các agent làm việc song song hoặc nối tiếp trong các phiên tmux độc lập. Đối với nền tảng phát triển agent, AgentScope 2.0 (Bài 13) bổ sung tính năng quản lý giọng nói, đàm thoại thời gian thực qua WebRTC, hỗ trợ mô hình MiniMax và quy trình SOP nhiều bước.

Trên giao diện máy tính cá nhân, các ứng dụng local-first bùng nổ: Orkas (Bài 39) lập kế hoạch tác vụ với 16 agent chuyên biệt tích hợp sẵn; OpenBot (Bài 60) tạo không gian làm việc độc lập cho agent kèm hàng đợi tác vụ và trình duyệt tích hợp; OpenMausBot (Bài 48) cung cấp máy ảo riêng cho từng bot trong môi trường chat; Kiro Crew (Bài 49) duy trì không gian làm việc liên tục tự cải tiến; và pi-subagents (Bài 51) mở rộng công cụ Pi với khả năng phân công tác vụ bất đồng bộ cho các agent con.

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