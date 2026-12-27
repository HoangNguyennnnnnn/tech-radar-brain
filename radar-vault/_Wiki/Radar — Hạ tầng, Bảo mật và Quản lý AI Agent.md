---
aliases:
- ArcBox
- SkillSpector
- OpenShell
- Open Interpreter
- CC Switch
- AI Agent Security
- Sandbox
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: '2026-10-27'
---

# Hạ tầng, Bảo mật và Quản lý AI Agent

> 📈 Xu hướng · 9 nguồn · 🗓 🔄 Cập nhật 2026-09-19

## Điểm chính

- [[NVIDIA]] giới thiệu SkillSpector (quét lỗ hổng bảo mật của Agent) và OpenShell (môi trường thực thi sandbox an toàn được kiểm soát bằng chính sách YAML).
- ArcBox cung cấp giải pháp chạy [[AI Agent]] trong các microVM cô lập siêu nhanh (<100ms boot) trên hệ điều hành macOS bằng ngôn ngữ Rust.
- Các công cụ quản lý như CC Switch và Open Interpreter hỗ trợ tối ưu hóa hiệu năng và chuyển đổi linh hoạt giữa các mô hình lớn, đặc biệt là mô hình Kimi K3 mới ra mắt.
- Trình duyệt chuyên dụng [[Radar — Trình duyệt Agentic và Tự động hóa tương tác giao diện|BrowserOS]] neo và CLI [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|agent-browser]] hỗ trợ tự động hóa các tác vụ duyệt web song song cho [[AI Agent]].
- Nghiên cứu thực tế chỉ ra 26.1% kỹ năng ([[Radar — Tùy chỉnh và Mở rộng Khả năng AI|skills]]) của [[AI Agent]] chứa [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|lỗ hổng bảo mật]] và 5.2% có dấu hiệu độc hại.
- [[NVIDIA]] ra mắt OpenShell, một runtime an toàn và riêng tư sử dụng các hộp cát (sandboxed environments) để cô lập hoạt động của agent tự trị.
- [[NVIDIA]] giới thiệu SkillSpector, công cụ quét tĩnh giúp phát hiện [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]], rò rỉ dữ liệu và [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]] trong các kỹ năng của agent trước khi cài đặt.
- SkillSpector là một phần của đường ống kiểm duyệt "NVIDIA Verified Skills" nhằm đánh giá và ký xác nhận an toàn cho các kỹ năng trước khi đưa lên catalog.
- [[NVIDIA]] giới thiệu SkillSpector, công cụ quét tĩnh giúp phát hiện [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]], rò rỉ dữ liệu và [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]] trong các kỹ năng của agent trước khi cài đặt.
- SkillSpector là một phần của đường ống kiểm duyệt "NVIDIA Verified Skills" nhằm đánh giá và ký xác nhận an toàn cho các kỹ năng trước khi đưa lên catalog.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent (chi tiết)|Hạ tầng, Bảo mật và Quản lý AI Agent — chi tiết]]

## Nguồn (9)
- [[2026-09-04_radar_browseros-aiBrowserOS|browseros-ai/BrowserOS]] · [link](https://github.com/browseros-ai/BrowserOS)
- [[2026-09-04_radar_earendil-workspi|earendil-works/pi]] · [link](https://github.com/earendil-works/pi)
- [[2026-09-04_radar_arcboxlabsarcbox|arcboxlabs/arcbox]] · [link](https://github.com/arcboxlabs/arcbox)
- [[2026-09-04_radar_vercel-labsagent-browser|vercel-labs/agent-browser]] · [link](https://github.com/vercel-labs/agent-browser)
- [[2026-09-04_radar_NousResearchhermes-agent|NousResearch/hermes-agent]] · [link](https://github.com/NousResearch/hermes-agent)
- [[2026-09-03_radar_farion1231cc-switch|farion1231/cc-switch]] · [link](https://github.com/farion1231/cc-switch)
- [[2026-09-03_radar_NVIDIASkillSpector|NVIDIA/SkillSpector]] · [link](https://github.com/NVIDIA/SkillSpector)
- [[2026-09-03_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-09-01_radar_openinterpreteropeninterpreter|openinterpreter/openinterpreter]] · [link](https://github.com/openinterpreter/openinterpreter)

## Liên quan
- [[Radar — Bảo mật & Kiểm soát AI Agent]]
- [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]]
- [[Radar — Giao thức MCP & Bảo mật cho AI Agent (chi tiết)]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn (chi tiết)]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn]]
- [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)]]