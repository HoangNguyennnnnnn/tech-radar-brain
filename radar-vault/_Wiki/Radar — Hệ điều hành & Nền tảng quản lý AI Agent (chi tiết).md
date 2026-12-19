---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-11
---

# Hệ điều hành & Nền tảng quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành & Nền tảng quản lý AI Agent]] · 10 nguồn · 🗓 2026-08-11

## Tổng hợp đầy đủ

- **Corsair**: Giải quyết vấn đề bảo mật khi cấp quyền cho Agent truy cập ứng dụng. Corsair hoạt động như một lớp trung gian, chặn các cuộc gọi nhạy cảm (như gửi email qua Gmail) và yêu cầu người dùng phê duyệt thủ công thông qua giao thức MCP.
- **Eigent & Kun**: Các không gian làm việc ưu tiên chạy cục bộ (local-first). Eigent xây dựng trên dự án CAMEL-AI hỗ trợ điều phối đa Agent song song. Kun kết nối GUI và TUI qua một runtime chung (`kun serve`), hỗ trợ lập trình, viết lách, thiết kế và nghiên cứu mà không bị bó buộc vào một mô hình duy nhất.
- **Orca**: Trình điều phối AI (ADE) cho phép chạy song song các Agent như Codex, Claude Code, OpenCode trên các nhánh Git (worktree) khác nhau, hỗ trợ ứng dụng di động để giám sát và điều khiển từ xa.
- **InsForge**: Cung cấp hạ tầng backend hoàn chỉnh (database, auth, compute, hosting, AI gateway) để Agent tự xây dựng và triển khai ứng dụng full-stack thông qua giao thức MCP hoặc CLI.
- **PraisonAI**: Khung phát triển cho phép triển khai lực lượng lao động AI hoạt động 24/7 chỉ với 5 dòng mã, tích hợp sẵn bộ nhớ, RAG và hỗ trợ hơn 100 LLM.
- **[[Radar — Hệ sinh thái Plugin, Kỹ năng (Skills) và Giao thức MCP cho AI Agent|Agentic Plugin Marketplace]]**: Cung cấp 94 plugin, 203 agent và 175 kỹ năng từ một nguồn [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] duy nhất, tương thích với Claude Code, Codex, Cursor, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI.
- **[[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &|Rivet Actors]]**: Đơn vị cơ bản (primitive) cho các tác vụ lưu trạng thái (stateful workloads) dài hạn của [[AI Agent]], hỗ trợ lưu trữ bộ nhớ tự động trong bộ nhớ (in-[[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]]).
- **OCTO Web**: Giao diện nhắn tin nguồn mở tối ưu hóa cho tương tác giữa người và Agent (Lobsters), chạy trên trình duyệt và máy tính qua [[Radar — Tối ưu hóa kiến trúc ứng dụng OpenCode với ngôn ngữ Rust|Electron]] từ một cơ sở mã React + TypeScript.

---

## Nguồn (10)
- [[2026-08-11_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-08-11_radar_eigent-aieigent|eigent-ai/eigent]] · [link](https://github.com/eigent-ai/eigent)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-09_radar_msitarzewskiagency-agents|msitarzewski/agency-agents]] · [link](https://github.com/msitarzewski/agency-agents)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_KunAgentKun|KunAgent/Kun]] · [link](https://github.com/KunAgent/Kun)
- [[2026-08-09_radar_InsForgeInsForge|InsForge/InsForge]] · [link](https://github.com/InsForge/InsForge)
- [[2026-08-08_radar_wshobsonagents|wshobson/agents]] · [link](https://github.com/wshobson/agents)
- [[2026-08-09_radar_Mininglamp-OSSocto-web|Mininglamp-OSS/octo-web]] · [link](https://github.com/Mininglamp-OSS/octo-web)
- [[2026-08-09_radar_MervinPraisonPraisonAI|MervinPraison/PraisonAI]] · [link](https://github.com/MervinPraison/PraisonAI)