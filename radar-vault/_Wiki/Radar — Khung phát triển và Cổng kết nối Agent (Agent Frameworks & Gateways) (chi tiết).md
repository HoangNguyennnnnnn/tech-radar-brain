---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-28
---

# Khung phát triển và Cổng kết nối Agent (Agent Frameworks & Gateways) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Cổng kết nối Agent (Agent Frameworks & Gateways)]] · 8 nguồn · 🗓 2026-08-28

## Tổng hợp đầy đủ

- **agentgateway**: [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|Proxy]] mã nguồn mở đầu tiên hỗ trợ đầy đủ các giao thức kết nối [[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]] (MCP & A2A). Công cụ này cung cấp khả năng bảo mật, giám sát và quản trị cho các luồng giao tiếp giữa agent-to-LLM, agent-to-tool và agent-to-agent. Nó hỗ trợ định tuyến suy luận thông minh đến các mô hình tự lưu trữ trên Kubernetes dựa trên hiệu suất GPU, kiểm soát ngân sách chi tiêu và áp dụng các bộ lọc an toàn (guardrails) đa lớp.
- **Khung phát triển Agent**:
  - `Mastra`: Khung phát triển TypeScript hiện đại cho ứng dụng AI và agent. Mastra hỗ trợ định tuyến mô hình qua hơn 40 nhà cung cấp, xây dựng agent tự trị có khả năng suy luận mục tiêu và sử dụng công cụ, đồng thời cung cấp công cụ xây dựng quy trình làm việc dạng đồ thị (workflows) với cú pháp trực quan.
  - `Deep Agents` (LangChain): Bộ khung agent tích hợp sẵn (batteries-included) chạy trên LangGraph, tối ưu hóa cho các tác vụ dài hạn, nhiều bước. Hỗ trợ phân rã tác vụ cho các sub-agents, quản lý bộ nhớ vĩnh viễn, truy cập hệ thống tệp và cơ chế phê duyệt từ con người (human-in-the-loop).
  - `cloudflare-os`: Môi trường năng suất AI xây dựng trên Cloudflare Workers, cung cấp giao diện chat, phát triển ứng dụng trong sandbox và khung bảo mật Gatekeepers để đảm bảo an toàn dữ liệu doanh nghiệp.
- **Giao dịch tài chính và điều phối**:
  - `Link CLI` (Stripe): Cho phép [[AI Agent]] nhận thông tin thanh toán một lần an toàn từ ví Link để thực hiện mua sắm thay cho người dùng mà không làm lộ thông tin thẻ thực tế. Công cụ hỗ trợ xuất thẻ ảo (PAN) cho các biểu mẫu thanh toán web tiêu chuẩn hoặc Shared Payment Token (SPT) cho các giao thức thanh toán máy (MPP), đồng thời có thể chạy như một MCP server cục bộ.
  - `traycer`: Ứng dụng điều phối AI nâng cao, cho phép chạy song song nhiều agent từ các nhà cung cấp khác nhau, chia sẻ ngữ cảnh và thiết lập các vòng lặp giao tiếp trực tiếp giữa các agent để phản biện kiến trúc hoặc duyệt mã nguồn.
  - `open-webui`: Nền tảng AI tự lưu trữ (self-hosted) thân thiện với người dùng, hỗ trợ kết nối linh hoạt các mô hình cục bộ qua Ollama hoặc các API tương thích OpenAI, tích hợp sẵn công cụ RAG và phân quyền người dùng chi tiết (RBAC).
  - `aisuite` & `OpenWorker` ([[Radar — Sự phát triển của các mô hình AI chạy cục bộ|Andrew Ng]]): Thư viện Python hợp nhất giao diện gọi API của nhiều nhà cung cấp AI và ứng dụng đồng nghiệp AI desktop [[Radar — Hệ sinh thái AI Agent & MCP (Model Context Protocol)|OpenWorker]] thực hiện các tác vụ văn phòng tự động (đọc tệp, kết nối Slack/email, tạo tài liệu).

---

## Nguồn (8)
- [[2026-08-28_radar_agentgatewayagentgateway|agentgateway/agentgateway]] · [link](https://github.com/agentgateway/agentgateway)
- [[2026-08-28_radar_open-webuiopen-webui|open-webui/open-webui]] · [link](https://github.com/open-webui/open-webui)
- [[2026-08-28_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)
- [[2026-08-28_radar_andrewyngaisuite|andrewyng/aisuite]] · [link](https://github.com/andrewyng/aisuite)
- [[2026-08-27_radar_stripelink-cli|stripe/link-cli]] · [link](https://github.com/stripe/link-cli)
- [[2026-08-27_radar_mastra-aimastra|mastra-ai/mastra]] · [link](https://github.com/mastra-ai/mastra)
- [[2026-08-27_radar_cloudflarecloudflare-os|cloudflare/cloudflare-os]] · [link](https://github.com/cloudflare/cloudflare-os)
- [[2026-08-25_radar_trayceraitraycer|traycerai/traycer]] · [link](https://github.com/traycerai/traycer)