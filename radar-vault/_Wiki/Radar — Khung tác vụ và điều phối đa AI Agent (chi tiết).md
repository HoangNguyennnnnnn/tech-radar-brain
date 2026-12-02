---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-02
---

# Khung tác vụ và điều phối đa AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung tác vụ và điều phối đa AI Agent]] · 7 nguồn · 🗓 2026-12-02

## Tổng hợp đầy đủ

Lĩnh vực [[AI Agent]] đang chuyển dịch từ trợ lý đơn lẻ sang hệ thống đa agent (multi-agent) có phân cấp và phối hợp:
- **AWS Labs CLI Agent Orchestrator (CAO)**: Công cụ điều phối các AI coding CLI (Claude Code, Codex, Kiro, Qwen Code, v.v.) thông qua các phiên làm việc tmux cục bộ, cho phép supervisor giao việc song song hoặc nối tiếp.
- **AgentScope 2.0**: Khung tác vụ phục vụ sản xuất tích hợp quản lý/nhân bản giọng nói (tương thích OpenAI, DashScope), hỗ trợ giao tiếp hội thoại thời gian thực qua WebRTC và vận hành theo quy trình chuẩn (SOP) cũng như phân cấp TeamPipeline.
- **mini-swe-agent v2**: Dự án mã nguồn mở siêu nhỏ gọn từ đội ngũ sáng lập SWE-bench (Princeton & Stanford). Dù chỉ dùng ~100 dòng Python chính, mô hình đạt điểm số >74% trên SWE-bench verified và chạy nhanh hơn các hệ thống cồng kềnh khác.
- **Orkas & OpenMausBot**: Các ứng dụng desktop mã nguồn mở chạy local-first cho phép tạo đội ngũ bot chuyên biệt (Commander phân rã việc cho các agent chuyên môn hoặc Claude Code/Codex) để duy trì dự án, lên lịch tự động hóa và chạy trong môi trường ảo máy tính.
- **Kiro Crew**: Môi trường phát triển bền vững (persistent workspace), tự học hỏi và tự tiến hóa, cho phép các tác vụ đa bước chạy không cần giám sát liên tục.
- **pi-subagents**: Tiện ích mở rộng cho Pi 1.2.0+ hỗ trợ ủy thác công việc bất đồng bộ cho các agent con (như rà soát mã, kiểm thử, tìm kiếm thông tin) với khả năng tự cắt giảm ngữ cảnh và chia sẻ phiên.

---

## Nguồn (7)
- [[2026-11-21_radar_awslabscli-agent-orchestrator|awslabs/cli-agent-orchestrator]] · [link](https://github.com/awslabs/cli-agent-orchestrator)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)