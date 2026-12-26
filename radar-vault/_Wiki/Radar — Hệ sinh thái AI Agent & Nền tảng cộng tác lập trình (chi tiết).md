---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Hệ sinh thái AI Agent & Nền tảng cộng tác lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Nền tảng cộng tác lập trình]] · 15 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **[[Radar — Hệ sinh thái AI Agent & Nền tảng cộng tác lập trình|Tutti]]**: Giải quyết bài toán "bàn giao công việc" giữa các Agent (ví dụ: Claude Code viết API, Codex dựng frontend, Agent khác thiết kế asset) bằng cách cung cấp một không gian làm việc chung thời gian thực, giảm thiểu việc con người phải làm trung gian truyền tin. Dự án đang phát triển Tutti VM.
- **Luvus**: Đóng vai trò là trung tâm điều khiển (Mission Control) cho các [[AI Agent]] lập trình. Hỗ trợ quản lý không gian làm việc bền vững (persistent workspaces), tự động phát hiện trạng thái Agent (đang chạy, bị chặn, hoàn thành), hỗ trợ phân tách nhánh Git (worktrees) và chạy các cổng kiểm định chất lượng (quality gates).
- **Agenta**: Không gian làm việc mã nguồn mở để xây dựng và chạy Agent. Hỗ trợ tự lưu trữ (self-host) để dùng trực tiếp tài khoản Claude/ChatGPT cá nhân thay vì trả phí API theo lượng sử dụng. Hỗ trợ các khung như Claude Code, Pi, Codex.
- **Deep Agents (từ LangChain)**: Bộ khung Agent tích hợp sẵn (batteries-included), tối ưu cho các tác vụ dài hạn, nhiều bước. Xây dựng trên LangGraph, hỗ trợ sub-agents, quản lý ngữ cảnh, bộ nhớ dài hạn và cơ chế phê duyệt từ con người (human-in-the-loop). Cung cấp CLI `dcode` chạy trực tiếp trong [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]].
- **Agentgateway**: Cổng [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|proxy]] thế hệ mới dành cho [[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]]. Hỗ trợ định tuyến LLM (OpenAI, Anthropic, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]]), tích hợp MCP (Model Context Protocol) để kết nối công cụ, hỗ trợ giao thức A2A (Agent-to-Agent) để các Agent tự đàm phán phương thức và cộng tác.
- **gstack**: Bộ thiết lập Claude Code cá nhân của Garry Tan (CEO Y Combinator), tích hợp 23 công cụ đóng vai trò từ CEO, Designer đến QA. Theo số liệu công bố, thiết lập này giúp ông đạt hiệu suất xử lý logic code năm 2026 gấp nhiều lần so với các năm trước.
- **HVE Core (Microsoft)**: Thư viện Hypervelocity Engineering dành cho GitHub Copilot, cung cấp các Agent chuyên biệt, prompt tái sử dụng và quy trình làm việc chuẩn hóa.
- **aisuite & OpenWorker (Andrew Ng)**: Thư viện `aisuite` cung cấp giao diện lập trình thống nhất cho nhiều nhà cung cấp LLM. Dự án OpenWorker (đã tách ra repo riêng) là một trợ lý ảo chạy trên máy tính, hỗ trợ đọc file, kết nối Slack/Email và chạy tự động hóa.
---
- **pacifio/[[Radar — Hệ điều hành và Khung điều phối AI Agent|atlas]]**: Công cụ kiểm soát mã nguồn (source control) dành riêng cho các coding agent. Cho phép chạy song song nhiều agent (Claude Code, Codex), theo dõi các thay đổi trên codebase và chia sẻ bộ nhớ/ngữ cảnh cục bộ (local-first) để tránh tình trạng agent bị quên thông tin khi chuyển đổi tab.
- **OpenHands Agent Canvas**: Trung tâm điều khiển nhà phát triển tự lưu trữ (self-hosted) dành cho các coding agent và tự động hóa. Hỗ trợ chạy OpenHands, Claude Code, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] trên các môi trường cục bộ, [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]], VM hoặc đám mây, đồng thời tích hợp tự động hóa với [[Radar — Tự host dịch vụ và rời bỏ SaaS lớn|Slack]], GitHub, Linear.
- **paradigmxyz/centaur**: Hạ tầng agent dùng chung cho các đội ngũ công nghệ, hoạt động trực tiếp trên Slack. Mỗi cuộc hội thoại chạy trong một sandbox Kubernetes (hoặc k3s cục bộ) cô lập, hỗ trợ các công cụ CLI như Claude Code, Codex và cho phép chia sẻ plugin công cụ bằng Python.
- **omnigent-ai/[[Radar — Hệ điều hành và Môi trường quản lý AI Agent|omnigent]]**: Khung điều phối (meta-[[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) mã nguồn mở cho phép quản lý đồng thời Claude Code, Codex, Cursor, Pi. Hỗ trợ đồng bộ hóa phiên làm việc theo thời gian thực trên nhiều thiết bị (terminal, trình duyệt, điện thoại).
- **holaboss-ai/holaOS**: Không gian làm việc [[AI Agent]] cục bộ (local-first), cho phép chạy song song Claude Code, Codex và holaOS trên cùng một tệp dữ liệu, bộ nhớ chia sẻ và hơn 100 công cụ tích hợp.
- **stablyai/orca**: Môi trường phát triển agent (ADE) hỗ trợ chạy song song các agent trên các nhánh làm việc (worktree) Git cô lập để so sánh kết quả. Tích hợp terminal WebGL, chế độ thiết kế (Design Mode) để gửi trực tiếp HTML/CSS/ảnh chụp màn hình vào prompt của agent, và ứng dụng đồng hành trên di động.
- **garrytan/gbrain**: Lớp xử lý tri thức do Garry Tan (CEO [[Radar — Hệ sinh thái Y Combinator và AI-native|Y Combinator]]) phát triển cho các agent OpenClaw và Hermes của mình. Hệ thống tự động tổng hợp thông tin, duyệt đồ thị và phân tích khoảng trống dữ liệu từ các nguồn như cuộc họp, email, tweet, cuộc gọi; hỗ trợ phân quyền truy cập dữ liệu theo tài khoản người dùng trong doanh nghiệp.

## Nguồn (15)
- [[2026-08-29_radar_microsofthve-core|microsoft/hve-core]] · [link](https://github.com/microsoft/hve-core)
- [[2026-08-29_radar_Agenta-AIagenta|Agenta-AI/agenta]] · [link](https://github.com/Agenta-AI/agenta)
- [[2026-08-28_radar_tutti-ostutti|tutti-os/tutti]] · [link](https://github.com/tutti-os/tutti)
- [[2026-08-28_radar_agentgatewayagentgateway|agentgateway/agentgateway]] · [link](https://github.com/agentgateway/agentgateway)
- [[2026-08-28_radar_andrewyngaisuite|andrewyng/aisuite]] · [link](https://github.com/andrewyng/aisuite)
- [[2026-08-28_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)
- [[2026-08-28_radar_garrytangstack|garrytan/gstack]] · [link](https://github.com/garrytan/gstack)
- [[2026-08-28_radar_RizRiyzluvus|RizRiyz/luvus]] · [link](https://github.com/RizRiyz/luvus)
- [[2026-08-15_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-08-15_radar_OpenHandsOpenHands|OpenHands/OpenHands]] · [link](https://github.com/OpenHands/OpenHands)
- [[2026-08-13_radar_paradigmxyzcentaur|paradigmxyz/centaur]] · [link](https://github.com/paradigmxyz/centaur)
- [[2026-08-13_radar_omnigent-aiomnigent|omnigent-ai/omnigent]] · [link](https://github.com/omnigent-ai/omnigent)
- [[2026-08-13_radar_holaboss-aiholaOS|holaboss-ai/holaOS]] · [link](https://github.com/holaboss-ai/holaOS)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_garrytangbrain|garrytan/gbrain]] · [link](https://github.com/garrytan/gbrain)