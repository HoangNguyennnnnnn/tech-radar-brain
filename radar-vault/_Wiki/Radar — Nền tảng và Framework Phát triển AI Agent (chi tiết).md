---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-08-22
status: draft
source_count: 15
---

# Nền tảng và Framework Phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Framework Phát triển AI Agent]] · 15 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

- **Hạ tầng và Runtime**:
    - **Agent Substrate**: Dự án (không thuộc diện hỗ trợ chính thức của Google) giúp chạy các agent quy mô lớn bằng cách ánh xạ tập hợp lớn các "actors" (agent) lên tập hợp nhỏ các "workers" sẵn sàng hoạt động, tận dụng thời gian rảnh của agent để tối ưu hóa tài nguyên phần cứng. Hỗ trợ microVMs và gVisor trên nền Kubernetes.
    - **Nasiko**: Control plane cho các agent giao tiếp qua giao thức A2A (Agent-to-Agent). Nó xử lý TLS, xác thực, định tuyến thông minh và giám sát lưu lượng mà không cần gateway hay sidecar.
- **Framework điều phối và phát triển**:
    - **Microsoft Agent Framework (MAF)**: Framework đa ngôn ngữ (.NET và Python) hỗ trợ các mô hình đồ thị như tuần tự, đồng thời, bàn giao tác vụ (handoff) và cộng tác nhóm, hướng tới môi trường production bền vững.
    - **n8n**: Nền tảng tự động hóa quy trình tích hợp AI nguyên bản, hỗ trợ hơn 1500 tích hợp và 9000 mẫu quy trình, cho phép kết hợp giao diện trực quan với code tùy chỉnh (JS/Python).
    - **Pipecat**: Framework Python mã nguồn mở chuyên cho voice agent và ứng dụng đa phương thức (multimodal) thời gian thực, hỗ trợ truyền phát âm thanh/video và điều phối đa agent.
    - **Ruflo & ECC**: Các bộ khung (harness) tối ưu hóa hiệu suất cho Claude Code và Codex, hỗ trợ tự tổ chức swarm (bầy đàn), bộ nhớ tự học và bảo mật doanh nghiệp.
    - **Nakama**: Nền tảng agent AI dành cho đội ngũ, cung cấp dashboard chat giống ChatGPT, cho phép mỗi agent sử dụng công cụ, bộ nhớ và kết nối các kênh (Telegram, WhatsApp, Discord).
    - **Apache Maka (Incubating)**: Không gian làm việc agent cục bộ (local-first), ghi lại mọi tin nhắn, cuộc gọi công cụ và quyết định dưới dạng nhật ký append-only (Runtime Event Log).
    - **Cline**: Agent lập trình tự trị dưới dạng SDK, extension IDE (VS Code, JetBrains) hoặc CLI assistant.
    - **Magnitude**: Agent mã nguồn mở chạy hoàn toàn ngoại tuyến (offline) và riêng tư, tự động cấu hình mô hình phù hợp với phần cứng của máy mà không cần Ollama hay model server.

## Nguồn (15)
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
