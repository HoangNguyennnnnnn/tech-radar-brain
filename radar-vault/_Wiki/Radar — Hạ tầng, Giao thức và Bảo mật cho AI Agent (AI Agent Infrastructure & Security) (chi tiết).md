---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-14'
---

# Hạ tầng, Giao thức và Bảo mật cho AI Agent (AI Agent Infrastructure & Security) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng, Giao thức và Bảo mật cho AI Agent (AI Agent Infrastructure & Security)]] · 6 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **[[Radar — Hạ tầng, Giao thức và Bảo mật cho AI Agent (AI Agent Infrastructure & Security)|Promptfoo]]**: Thư viện và CLI mã nguồn mở (giấy phép MIT) dùng để đánh giá và [[Radar — Nền tảng red-teaming DecodingTrust-Lab đánh giá rủi ro AI Agent|red-teaming]] các ứng dụng LLM. Công cụ này giúp quét lỗ hổng bảo mật, so sánh hiệu năng giữa các mô hình (GPT, Claude, Gemini, DeepSeek) và tích hợp vào quy trình CI/CD. Promptfoo hiện đã sáp nhập vào OpenAI nhưng vẫn giữ nguyên trạng thái mã nguồn mở.
- **Agent Toolkit for AWS**: Bộ công cụ chính thức do AWS hỗ trợ nhằm giúp các [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]] agent (Claude Code, Codex, Cursor, Kiro) xây dựng, triển khai và quản lý ứng dụng trên AWS. Bộ công cụ cung cấp các plugin như `aws-core` (CDK, [[Radar — Công cụ Phát triển và Triển khai Ứng dụng|serverless]], containers, storage), `aws-agents` ([[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|Amazon Bedrock]]) và `aws-data-analytics`.
- **ADR ([[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]] Detection and Response)**: Hệ thống bảo mật cấp doanh nghiệp được [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|Uber]] triển khai trong thực tế và được chấp nhận tại hội nghị MLSys 2026. ADR cung cấp 4 khả năng: Giám sát hoạt động của agent (trên macOS, Linux, Windows), Đánh giá phòng thủ (ADR-Bench với hơn 300 tác vụ, 133 máy chủ MCP), Phát hiện hành vi rủi ro qua kiến trúc hai tầng, và Ngăn chặn hành động không an toàn.
- **Cloudflare Computer**: Giải pháp lưu trữ trạng thái hệ thống tệp ảo trong SQLite thông qua Durable Object. Hệ thống hỗ trợ ba backend thực thi: Container (ánh xạ trạng thái vào sandbox container qua FUSE mount), Isolate shell (chạy bash trong Dynamic Worker) và Isolate JavaScript (chạy module ECMAScript trong Dynamic Worker).
- **LiteLLM**: Cổng kết nối AI Gateway hiệu năng cao (lõi Rust, SDK Python) cho phép gọi hơn 100 API LLM dưới định dạng chuẩn của OpenAI. LiteLLM hỗ trợ các tính năng doanh nghiệp như khóa ảo (virtual keys), theo dõi chi tiêu, thiết lập rào cản bảo vệ (guardrails) và cân bằng tải.
- **[[Radar — -Hạ tầng dữ liệu & RAG cho AI-|τ-Bench]] (Tau-Bench)**: Khung đánh giá ([[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]]) cho các tương tác đa lượt giữa công cụ, agent và người dùng. Phiên bản mới bổ sung miền kiến thức ngân hàng (banking_knowledge) với đường ống RAG cấu hình được, hỗ trợ đánh giá giọng nói song công (voice full-duplex) với các nhà cung cấp thời gian thực và sửa đổi hơn 75 lỗi tác vụ để nâng cao chất lượng đánh giá.

## Nguồn (6)
- [[2026-08-07_radar_promptfoopromptfoo|promptfoo/promptfoo]] · [link](https://github.com/promptfoo/promptfoo)
- [[2026-08-07_radar_awsagent-toolkit-for-aws|aws/agent-toolkit-for-aws]] · [link](https://github.com/aws/agent-toolkit-for-aws)
- [[2026-08-06_radar_uberADR|uber/ADR]] · [link](https://github.com/uber/ADR)
- [[2026-08-06_radar_sierra-researchtau2-bench|sierra-research/tau2-bench]] · [link](https://github.com/sierra-research/tau2-bench)
- [[2026-08-06_radar_cloudflarecomputer|cloudflare/computer]] · [link](https://github.com/cloudflare/computer)
- [[2026-08-06_radar_BerriAIlitellm|BerriAI/litellm]] · [link](https://github.com/BerriAI/litellm)

## Liên quan
- [[Radar — Phân tích mã nguồn và Đóng gói dữ liệu cho LLM]]
- [[Radar — Bảo mật, Đánh giá và Kiểm thử Hệ thống AI (AI Security & Evaluation)]]