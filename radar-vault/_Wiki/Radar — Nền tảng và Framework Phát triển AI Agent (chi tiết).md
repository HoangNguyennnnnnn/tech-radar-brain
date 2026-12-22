---
source_count: 18
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-19
---

# Nền tảng và Framework Phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Framework Phát triển AI Agent]] · 18 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **Hạ tầng và Runtime**:
    - **Agent Substrate**: Dự án (không thuộc diện hỗ trợ chính thức của Google) giúp chạy các agent quy mô lớn bằng cách ánh xạ tập hợp lớn các "actors" (agent) lên tập hợp nhỏ các "workers" sẵn sàng hoạt động, tận dụng thời gian rảnh của agent để tối ưu hóa tài nguyên phần cứng. Hỗ trợ microVMs và gVisor trên nền Kubernetes.
    - **Nasiko**: Control plane cho các agent giao tiếp qua giao thức A2A (Agent-to-Agent). Nó xử lý TLS, xác thực, định tuyến thông minh và giám sát lưu lượng mà không cần gateway hay sidecar.
- **Framework điều phối và phát triển**:
    - **[[Radar — Nền tảng và Framework Phát triển AI Agent|Microsoft Agent Framework]] (MAF)**: Framework [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] (.NET và Python) hỗ trợ các mô hình đồ thị như tuần tự, đồng thời, bàn giao tác vụ (handoff) và cộng tác nhóm, hướng tới môi trường production bền vững.
    - **n8n**: Nền tảng tự động hóa quy trình tích hợp AI nguyên bản, hỗ trợ hơn 1500 tích hợp và 9000 mẫu quy trình, cho phép kết hợp giao diện trực quan với code tùy chỉnh (JS/Python).
    - **Pipecat**: Framework Python mã nguồn mở chuyên cho voice agent và ứng dụng đa phương thức (multimodal) thời gian thực, hỗ trợ truyền phát âm thanh/video và điều phối đa agent.
    - **Ruflo & ECC**: Các bộ khung ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) tối ưu hóa hiệu suất cho Claude Code và Codex, hỗ trợ tự tổ chức [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|swarm]] (bầy đàn), bộ nhớ tự học và bảo mật doanh nghiệp.
    - **Nakama**: Nền tảng agent AI dành cho đội ngũ, cung cấp dashboard chat giống ChatGPT, cho phép mỗi agent sử dụng công cụ, bộ nhớ và kết nối các kênh (Telegram, WhatsApp, Discord).
    - **Apache Maka (Incubating)**: Không gian làm việc agent cục bộ (local-first), ghi lại mọi tin nhắn, cuộc gọi công cụ và quyết định dưới dạng nhật ký append-only (Runtime [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|Event Log]]).
    - **Cline**: Agent lập trình tự trị dưới dạng SDK, extension IDE ([[Radar — Công cụ phân tích và Thuật ngữ AI Coding|VS Code]], JetBrains) hoặc CLI assistant.
    - **[[Radar — Nền tảng và Framework Phát triển AI Agent|Magnitude]]**: Agent mã nguồn mở chạy hoàn toàn ngoại tuyến (offline) và [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]], tự động cấu hình mô hình phù hợp với phần cứng của máy mà không cần Ollama hay model server.
- **[[Radar — Nền tảng và Framework Phát triển AI Agent|Microsoft Agent Framework]] (MAF)**: Là khung phát triển mã nguồn mở hỗ trợ cả .NET và Python, giúp các nhóm phát triển đưa agent từ giai đoạn thử nghiệm (prototype) lên vận hành thực tế (production). MAF hỗ trợ các mô hình điều phối dạng đồ thị (graph-based) như tuần tự, đồng thời, bàn giao nhiệm vụ (handoff) và cộng tác nhóm, tích hợp sâu với Azure OpenAI, Microsoft Foundry và GitHub Copilot SDK.
- **Agent Substrate**: Một dự án không chính thức từ Google, thiết kế để quản lý vòng đời của các sandbox chứa agent (hỗ trợ microVMs và gVisor). Hệ thống này cho phép tạm dừng/khôi phục agent trong chưa đầy một giây, giúp tối ưu hóa hạ tầng bằng cách dồn nhiều agent chạy trên cùng một tài nguyên phần cứng (multiplexing).
- **Letta Code**: Hướng tới việc tạo ra các agent "giống con người" hơn là công cụ đơn thuần. Các agent này có bộ nhớ dài hạn, danh tính riêng, tự cải tiến thông qua việc viết lại bộ nhớ, kỹ năng và prompt của chính mình. Người dùng có thể tương tác qua CLI, ứng dụng desktop, web hoặc các nền tảng nhắn tin như Telegram, Slack, Discord.
- **[[Radar — Nền tảng và Framework Phát triển AI Agent|Maka]] & [[Radar — Nền tảng và Framework Phát triển AI Agent|Magnitude]]**: [[Radar — Nền tảng và Framework Phát triển AI Agent|Maka]] (đang trong giai đoạn ấp ủ của Apache) là không gian làm việc [[AI Agent]] ưu tiên chạy cục bộ ([[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|local-first]]), ghi lại mọi hoạt động dưới dạng nhật ký bất biến (append-only log). [[Radar — Nền tảng và Framework Phát triển AI Agent|Magnitude]] là agent mã nguồn mở chạy offline hoàn toàn, tự động phân tích cấu hình phần cứng để đề xuất mô hình cục bộ tối ưu nhất mà không cần cài đặt Ollama hay máy chủ suy luận phức tạp.
- **Superpowers**: Cung cấp một phương pháp luận [[Radar — Phát triển Phần mềm, Hệ điều hành và Công cụ Lập trình|phát triển phần mềm]] cho coding agent, bắt đầu từ [[Radar — AI và việc làm — lập trình viên, freelancer, tổ chức|việc làm]] rõ yêu cầu (spec), [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] thực thi chi tiết theo chuẩn TDD (Test-Driven Development) và vận hành thông qua các sub-agent.

## Nguồn (18)
- [[2026-08-22_radar_langfuselangfuse|langfuse/langfuse]] · [link](https://github.com/langfuse/langfuse)
- [[2026-08-22_radar_ahmadrosidnakama|ahmadrosid/nakama]] · [link](https://github.com/ahmadrosid/nakama)
- [[2026-08-22_radar_anthropicsclaude-quickstarts|anthropics/claude-quickstarts]] · [link](https://github.com/anthropics/claude-quickstarts)
- [[2026-08-22_radar_n8n-ion8n|n8n-io/n8n]] · [link](https://github.com/n8n-io/n8n)
- [[2026-08-22_radar_tinyhumansaiopenhuman|tinyhumansai/openhuman]] · [link](https://github.com/tinyhumansai/openhuman)
- [[2026-08-22_radar_Nasiko-Labsnasiko|Nasiko-Labs/nasiko]] · [link](https://github.com/Nasiko-Labs/nasiko)
- [[2026-08-22_radar_forcedotcomsf-skills|forcedotcom/sf-skills]] · [link](https://github.com/forcedotcom/sf-skills)
- [[2026-08-22_radar_googleadk-samples|google/adk-samples]] · [link](https://github.com/google/adk-samples)
- [[2026-08-22_radar_ruvnetruflo|ruvnet/ruflo]] · [link](https://github.com/ruvnet/ruflo)
- [[2026-08-22_radar_affaan-mECC|affaan-m/ECC]] · [link](https://github.com/affaan-m/ECC)
- [[2026-08-21_radar_pipecat-aipipecat|pipecat-ai/pipecat]] · [link](https://github.com/pipecat-ai/pipecat)
- [[2026-08-21_radar_agent-substratesubstrate|agent-substrate/substrate]] · [link](https://github.com/agent-substrate/substrate)
- [[2026-08-21_radar_magnitudedevmagnitude|magnitudedev/magnitude]] · [link](https://github.com/magnitudedev/magnitude)
- [[2026-08-21_radar_apachemaka|apache/maka]] · [link](https://github.com/apache/maka)
- [[2026-08-21_radar_clinecline|cline/cline]] · [link](https://github.com/cline/cline)
- [[2026-08-21_radar_microsoftagent-framework|microsoft/agent-framework]] · [link](https://github.com/microsoft/agent-framework)
- [[2026-08-20_radar_letta-ailetta-code|letta-ai/letta-code]] · [link](https://github.com/letta-ai/letta-code)
- [[2026-08-20_radar_obrasuperpowers|obra/superpowers]] · [link](https://github.com/obra/superpowers)