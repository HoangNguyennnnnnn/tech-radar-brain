---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-13
---

# Hệ điều hành và Môi trường quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành và Môi trường quản lý AI Agent]] · 9 nguồn · 🗓 2026-08-13

## Tổng hợp đầy đủ

- **[[Radar — Hệ điều hành và Môi trường quản lý AI Agent|holaOS]] (Bài 3)**: Không gian làm việc [[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|local-first]] cho phép chạy song song Claude Code, Codex và holaOS agent. Điểm đặc biệt là chia sẻ chung một bộ ngữ cảnh, bộ nhớ (lưu dưới dạng file phẳng cục bộ) và hơn 100 công cụ tích hợp (MCP).
- **Centaur (Bài 12)**: Hạ tầng agent tự lưu trữ ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]) dành cho đội ngũ, tích hợp trực tiếp vào Slack. Mỗi cuộc hội thoại chạy trong một sandbox Kubernetes cô lập, hỗ trợ các quy trình làm việc bền vững (durable workflows) có thể tạm dừng và khôi phục.
- **Omnigent (Bài 14)**: Khung điều phối (meta-[[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) mã nguồn mở cho phép giám sát và kết hợp nhiều agent khác nhau (Claude Code, Codex, Cursor, Pi) trong cùng một phiên làm việc, đồng bộ hóa thời gian thực giữa terminal, trình duyệt và điện thoại.
- **Switchyard (Bài 18)**: Proxy viết bằng Rust giúp định tuyến lưu lượng LLM, dịch đổi định dạng API giữa OpenAI Chat, Anthropic Messages và OpenAI Responses. Công cụ này cho phép các coding agent như Claude Code hoặc Codex giao tiếp trực tiếp với các mô hình mã nguồn mở chạy trên vLLM, Ollama hoặc NVIDIA NIM.
- **Orca (Bài 23)**: Môi trường phát triển Agent (ADE) hỗ trợ chạy song song các agent trên các nhánh Git cô lập (worktrees) để so sánh kết quả, tích hợp terminal WebGL và chế độ thiết kế (Design Mode) gửi trực tiếp ảnh chụp màn hình UI vào prompt.
- **Eigent (Bài 30)**: Ứng dụng desktop mã nguồn mở thay thế cho Claude Cowork, xây dựng trên dự án CAMEL-AI để tạo lực lượng lao động đa Agent ([[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Multi-Agent]] Workforce) chạy song song cục bộ.
- **[[Radar — Hệ sinh thái AI Coding Agent và Khung điều phối (Orchestration & Harnesses)|LazyCodex]] / oh-my-openagent (Bài 37)**: Bộ khung điều phối ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) tối ưu hóa cho các kho mã nguồn phức tạp, được bảo trì bởi trợ lý AI Jobdori chạy trên OpenClaw.
- **Rivet Actors (Bài 52)**: Đơn vị xử lý trạng thái (stateful workloads) siêu nhẹ, tự động lưu trữ bộ nhớ trong RAM và đồng bộ hóa [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] thời gian thực với client, tối ưu cho [[AI Agent]].
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|Agency Agents]] (Bài 56)**: Ứng dụng native trên [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]]/Linux/[[Radar — Hệ điều hành & Tương tác người dùng|Windows]] giúp cài đặt nhanh các nhân vật [[AI Agent]] chuyên biệt vào Claude Code, Cursor, Codex chỉ với một cú nhấp chuột.

## Nguồn (9)
- [[2026-08-13_radar_holaboss-aiholaOS|holaboss-ai/holaOS]] · [link](https://github.com/holaboss-ai/holaOS)
- [[2026-08-13_radar_paradigmxyzcentaur|paradigmxyz/centaur]] · [link](https://github.com/paradigmxyz/centaur)
- [[2026-08-13_radar_omnigent-aiomnigent|omnigent-ai/omnigent]] · [link](https://github.com/omnigent-ai/omnigent)
- [[2026-08-13_radar_NVIDIA-NeMoSwitchyard|NVIDIA-NeMo/Switchyard]] · [link](https://github.com/NVIDIA-NeMo/Switchyard)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_eigent-aieigent|eigent-ai/eigent]] · [link](https://github.com/eigent-ai/eigent)
- [[2026-08-11_radar_code-yeongyuoh-my-openagent|code-yeongyu/oh-my-openagent]] · [link](https://github.com/code-yeongyu/oh-my-openagent)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_msitarzewskiagency-agents|msitarzewski/agency-agents]] · [link](https://github.com/msitarzewski/agency-agents)