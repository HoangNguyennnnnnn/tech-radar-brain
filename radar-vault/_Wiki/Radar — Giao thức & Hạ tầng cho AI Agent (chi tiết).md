---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-31
---

# Giao thức & Hạ tầng cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức & Hạ tầng cho AI Agent]] · 6 nguồn · 🗓 2026-07-31

## Tổng hợp đầy đủ

- **[[Radar — Rủi ro tạm khóa tài khoản đám mây bất ngờ khi sử dụng AI API|Azure]] [[Radar — Hệ sinh thái Công cụ và Hạ tầng Mã nguồn Mở cho DevOps và Kubernetes|DevOps]] [[Radar — Tối ưu hóa ngữ cảnh và kỹ năng cho AI Coding Agents|MCP Server]] (Microsoft)**: Mang ngữ cảnh của [[Radar — Rủi ro tạm khóa tài khoản đám mây bất ngờ khi sử dụng AI API|Azure]] [[Radar — Hệ sinh thái Công cụ và Hạ tầng Mã nguồn Mở cho DevOps và Kubernetes|DevOps]] trực tiếp đến các [[AI Agent]]. Công cụ hỗ trợ các truy vấn như liệt kê dự án, build, repo, kế hoạch kiểm thử, vòng lặp (iterations), và quản lý các trang wiki (tạo mới, cập nhật, lấy nội dung). Microsoft khuyến nghị sử dụng Remote MCP Server thay vì máy chủ cục bộ để không cần cài đặt và nhận tính năng mới nhanh hơn.
- **[[Radar — Giao thức & Hạ tầng cho AI Agent|AG-UI]] Protocol**: Một giao thức hướng sự kiện, mã nguồn mở và gọn nhẹ nhằm tiêu chuẩn hóa cách các [[AI Agent]] kết nối với ứng dụng phía người dùng (frontend). Giao thức này định nghĩa khoảng 16 loại sự kiện tiêu chuẩn, hỗ trợ nhiều phương thức truyền tải (SSE, WebSockets, webhooks) và đi kèm một bản triển khai HTTP tham chiếu.
- **[[Radar — Giao thức & Hạ tầng cho AI Agent|Composio]] SDK**: Cung cấp cho [[AI Agent]] hơn 1000 bộ công cụ đã được xác thực trước, quản lý phiên làm việc theo từng người dùng, cơ chế kích hoạt (triggers) và môi trường sandbox. Dự án hỗ trợ cả TypeScript SDK (`@composio/core`) và Python SDK, tương thích với các framework lớn như OpenAI Agents, Claude Agent SDK, [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] [[Radar — Hệ sinh thái và Framework phát triển AI Agent|AI SDK]] và [[Radar — Khung tối ưu chi phí trợ lý bán lẻ NVIDIA Nemotron|LangChain]].
- **[[Radar — Giao thức & Hạ tầng cho AI Agent|Agentgateway]]**: Giải pháp [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|proxy]] kết nối hoàn chỉnh cho [[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]] dựa trên các giao thức MCP và A2A. Nó cung cấp các tính năng bảo mật, quan sát và quản trị cho lưu lượng truy cập từ agent đến LLM (hỗ trợ OpenAI, Anthropic, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Bedrock), kết nối công cụ qua MCP, và giao tiếp an toàn giữa các agent (A2A) với khả năng tự khám phá năng lực và đàm phán phương thức giao tiếp.
- **[[Radar — Giao thức & Hạ tầng cho AI Agent|BAML]] (BoundaryML)**: [[Radar — Ngôn ngữ lập trình mới — Truss cho agent, Type-C, và Advent of Code 2026|Ngôn ngữ lập trình]] được thiết kế riêng cho [[AI Agent]]. [[Radar — Giao thức & Hạ tầng cho AI Agent|BAML]] có cú pháp giống [[Radar — Công cụ Lập trình, Tối ưu hóa và Đóng gói Ứng dụng|TypeScript]] nhưng sở hữu hệ thống kiểu dữ liệu mạnh mẽ như Rust, tốc độ biên dịch nhanh hơn Go, hỗ trợ phân tích lỗi tĩnh, kiểm thử tích hợp (eval) và có thể chạy độc lập hoặc tích hợp dần vào các dự án TS, Python, Go, C#, Java.
- **RMCP (Rust SDK cho MCP)**: Bộ SDK chính thức bằng Rust cho Model Context Protocol, sử dụng runtime bất đồng bộ tokio. SDK này triển khai đặc tả ổn định MCP 2026-07-28, tương thích ngược với bản 2025-11-25, hỗ trợ các tính năng như khám phá máy chủ, đăng ký không phụ thuộc phương thức truyền tải, tác vụ chạy lâu dài, lưu bộ nhớ đệm phản hồi và định tuyến HTTP.

---

## Nguồn (6)
- [[2026-07-31_radar_microsoftazure-devops-mcp|microsoft/azure-devops-mcp]] · [link](https://github.com/microsoft/azure-devops-mcp)
- [[2026-07-31_radar_ag-ui-protocolag-ui|ag-ui-protocol/ag-ui]] · [link](https://github.com/ag-ui-protocol/ag-ui)
- [[2026-07-31_radar_ComposioHQcomposio|ComposioHQ/composio]] · [link](https://github.com/ComposioHQ/composio)
- [[2026-07-31_radar_agentgatewayagentgateway|agentgateway/agentgateway]] · [link](https://github.com/agentgateway/agentgateway)
- [[2026-07-31_radar_BoundaryMLbaml|BoundaryML/baml]] · [link](https://github.com/BoundaryML/baml)
- [[2026-07-31_radar_modelcontextprotocolrust-sdk|modelcontextprotocol/rust-sdk]] · [link](https://github.com/modelcontextprotocol/rust-sdk)