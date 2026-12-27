---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-07'
---

# Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent]] · 9 nguồn · 🗓 2026-08-06

## Tổng hợp đầy đủ

- **[[Radar — Công cụ tích hợp và Giao tiếp cho AI Agent (MCP & Integration Tools)|n8n-mcp]]:** Máy chủ giao thức [[Radar — Công cụ tích hợp và Giao tiếp cho AI Agent (MCP & Integration Tools)|Model Context Protocol]] ([[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|MCP]]) cung cấp cho các trợ lý AI ([[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]], Claude Code, Windsurf, Cursor) khả năng truy cập sâu vào tài liệu, thuộc tính và hoạt động của 2.412 node tự động hóa của n8n (bao gồm cả các node AI và thư viện template).
- **Weft:** Một ngôn ngữ lập trình đang trong giai đoạn thử nghiệm (POC) dành riêng cho việc điều phối AI (AI orchestrations). Weft tích hợp sẵn các nguyên mẫu để gọi LLM, khởi tạo cơ sở dữ liệu, chờ phản hồi từ con người và điều phối agent. Dự kiến phiên bản MVP sẽ ra mắt vào tháng 8 năm 2026.
- **LiteLLM:** Cổng kết nối AI Gateway mã nguồn mở, tự lưu trữ (self-hosted), cho phép gọi hơn 100 nhà cung cấp LLM (OpenAI, Anthropic, Gemini, Bedrock, Azure...) thông qua một giao diện OpenAI duy nhất. LiteLLM hỗ trợ theo dõi chi phí, cân bằng tải, thiết lập rào cản bảo vệ và đã được áp dụng bởi các doanh nghiệp lớn như Netflix.
- **Plano:** Lớp dữ liệu và proxy AI-native giúp tách biệt các tác vụ hạ tầng phức tạp khỏi logic cốt lõi của agent. Plano đảm nhận việc định tuyến giữa các agent với độ trễ thấp, lọc kiểm duyệt an toàn, và thu thập tín hiệu truy vết để cải tiến liên tục.
- **[[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|LiveKit Agents]]:** Khung phát triển hỗ trợ xây dựng các [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|agent giọng nói]] đa phương thức, có thể nghe, nhìn và hiểu. Hệ sinh thái này tích hợp sẵn bộ lập lịch công việc, kết nối WebRTC, tích hợp tổng đài điện thoại, và mô hình transformer để phát hiện lượt lời của người dùng (turn detection) nhằm giảm thiểu việc ngắt lời.
- **[[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|SkyRL]]:** Thư viện [[Radar — Tối ưu hóa Hệ thống và Học tăng cường (Reinforcement Learning)|học tăng cường (Reinforcement Learning)]] mô-đun hóa và toàn diện dành cho các mô hình ngôn ngữ lớn (LLM). SkyRL cung cấp các thành phần bao gồm `skyrl-train` (khung huấn luyện hiệu năng cao), `skyrl-tx` (backend cho Tinker API), `skyrl-agent` (lớp tối ưu hóa agent cho các tác vụ dài hạn) và `skyrl-gym` (môi trường giả lập sử dụng công cụ như toán học, viết code, [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]]).
- **Opik (bởi Comet):** Nền tảng mã nguồn mở chuyên giám sát, đánh giá và truy vết [[AI Agent]]. Opik hỗ trợ ghi nhật ký hội thoại, xây dựng cây truy vết cuộc gọi đa bước, phát hiện ảo giác (hallucination), và quản lý prompt.
- **PostHog:** Nền tảng phân tích và cung cấp công cụ cho nhà phát triển (analytics, session replay, feature flags) nay bổ sung tính năng AI observability, giúp thu thập toàn bộ ngữ cảnh cần thiết để các agent tự động chẩn đoán lỗi và tạo pull request sửa lỗi.
- **Cloudflare Computer:** Hệ thống tệp ảo hoạt động bên trong một Durable Object, lưu trữ trạng thái trong SQLite và cung cấp bề mặt thực thi thông qua ba backend: Container (sử dụng FUSE mount), Isolate shell (chạy bash trong Dynamic Worker), và Isolate JavaScript.

---

## Nguồn (9)
- [[2026-08-06_radar_czlonkowskin8n-mcp|czlonkowski/n8n-mcp]] · [link](https://github.com/czlonkowski/n8n-mcp)
- [[2026-08-06_radar_WeaveMindAIweft|WeaveMindAI/weft]] · [link](https://github.com/WeaveMindAI/weft)
- [[2026-08-06_radar_BerriAIlitellm|BerriAI/litellm]] · [link](https://github.com/BerriAI/litellm)
- [[2026-08-06_radar_NovaSky-AISkyRL|NovaSky-AI/SkyRL]] · [link](https://github.com/NovaSky-AI/SkyRL)
- [[2026-08-06_radar_cloudflarecomputer|cloudflare/computer]] · [link](https://github.com/cloudflare/computer)
- [[2026-08-05_radar_katanemoplano|katanemo/plano]] · [link](https://github.com/katanemo/plano)
- [[2026-08-05_radar_livekitagents|livekit/agents]] · [link](https://github.com/livekit/agents)
- [[2026-08-05_radar_comet-mlopik|comet-ml/opik]] · [link](https://github.com/comet-ml/opik)
- [[2026-08-05_radar_PostHogposthog|PostHog/posthog]] · [link](https://github.com/PostHog/posthog)

## Liên quan
- [[Radar — Công cụ tích hợp và Giao tiếp cho AI Agent (MCP & Integration Tools)]]