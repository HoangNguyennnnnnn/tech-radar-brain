---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Khung phát triển (Framework) & Nền tảng triển khai AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển (Framework) & Nền tảng triển khai AI Agent]] · 7 nguồn · 🗓 2026-08-27

## Tổng hợp đầy đủ

- **Framework lập trình và điều phối**:
  - **[[Radar — Khung phát triển (Framework) & Nền tảng triển khai AI Agent|Mastra]]** hỗ trợ các nhà phát triển TypeScript xây dựng [[AI Agent]] thông qua công cụ định tuyến mô hình chuẩn hóa (OpenAI, Anthropic, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]]...) và công cụ xây dựng workflow dạng đồ thị (graph-based) với cú pháp trực quan (`.then()`, `.branch()`, `.parallel()`). Mastra cũng hỗ trợ tạm dừng agent để chờ phê duyệt từ con người (Human-in-the-loop).
  - **OpenClaw** là trợ lý AI cá nhân chạy trên thiết bị của người dùng, kết nối các mô hình, công cụ và kênh nhắn tin thông qua một Gateway duy nhất, quản lý bằng giao diện Control UI.
  - **[[Radar — Khung phát triển (Framework) & Nền tảng triển khai AI Agent|AgentCore CLI]]** của [[Radar — Tăng trưởng và Dự báo Thị trường Bán dẫn AI|AWS]] giúp các nhà phát triển tạo, kiểm thử cục bộ và triển khai [[AI Agent]] lên [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|Amazon Bedrock]] [[Radar — Khung phát triển và Giao thức kết nối AI Agent|AgentCore]] một cách nhanh chóng bằng Node.js hoặc Python.
- **Nghiên cứu chuyên sâu và Tích hợp công cụ**:
  - **Open Deep Research** (LangChain) là tác nhân nghiên cứu chuyên sâu mã nguồn mở, hoạt động dựa trên LangGraph. Dự án liên tục cập nhật hiệu năng, tích hợp GPT-5 và đạt thứ hạng cao trên các bảng xếp hạng đánh giá năng lực nghiên cứu.
  - **Composio** giải quyết bài toán kết nối ngoại vi cho AI Agent bằng cách cung cấp hơn 1000 tích hợp ứng dụng có sẵn, quản lý xác thực (authentication) và môi trường workbench an toàn để agent thực thi hành động.
  - **OpenSRE** hướng tới giải quyết bài toán khắc phục sự cố sản xuất (production incidents) - vốn phức tạp và khó mô phỏng hơn viết code cục bộ. Dự án cung cấp môi trường học máy tăng cường ([[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|reinforcement learning]]) để huấn luyện AI Agent phân tích log, metric, trace và runbook trực tiếp trên hạ tầng của doanh nghiệp.
  - **Awesome LLM Apps** tổng hợp hơn 100 ứng dụng RAG và [[AI Agent]] mã nguồn mở (giấy phép Apache-2.0) chạy được với nhiều mô hình lớn khác nhau.

---

## Nguồn (7)
- [[2026-08-27_radar_mastra-aimastra|mastra-ai/mastra]] · [link](https://github.com/mastra-ai/mastra)
- [[2026-08-27_radar_Shubhamsabooawesome-llm-apps|Shubhamsaboo/awesome-llm-apps]] · [link](https://github.com/Shubhamsaboo/awesome-llm-apps)
- [[2026-08-25_radar_openclawopenclaw|openclaw/openclaw]] · [link](https://github.com/openclaw/openclaw)
- [[2026-08-25_radar_langchain-aiopen_deep_research|langchain-ai/open_deep_research]] · [link](https://github.com/langchain-ai/open_deep_research)
- [[2026-08-25_radar_awsagentcore-cli|aws/agentcore-cli]] · [link](https://github.com/aws/agentcore-cli)
- [[2026-08-25_radar_Tracer-Cloudopensre|Tracer-Cloud/opensre]] · [link](https://github.com/Tracer-Cloud/opensre)
- [[2026-08-25_radar_ComposioHQcomposio|ComposioHQ/composio]] · [link](https://github.com/ComposioHQ/composio)

## Liên quan
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]
- [[Radar — Khung phát triển và Cổng kết nối Agent (Agent Frameworks & Gateways)]]