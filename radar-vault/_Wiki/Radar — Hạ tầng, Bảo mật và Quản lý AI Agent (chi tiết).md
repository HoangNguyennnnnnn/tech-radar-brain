---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-04
---

# Hạ tầng, Bảo mật và Quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]] · 9 nguồn · 🗓 2026-09-04

## Tổng hợp đầy đủ

- **Bảo mật và Môi trường cô lập cho Agent**: 
  - NVIDIA ra mắt **SkillSpector**, một công cụ quét bảo mật dành cho các kỹ năng (skills) của AI Agent (như Claude Code, Codex). Công cụ này phát hiện 71 mẫu lỗ hổng thuộc 17 danh mục (tấn công prompt injection, rò rỉ dữ liệu, rủi ro chuỗi cung ứng). Thống kê cho thấy 26.1% kỹ năng chứa lỗ hổng và 5.2% có ý đồ độc hại.
  - NVIDIA **OpenShell** cung cấp môi trường thực thi (runtime) an toàn, riêng tư cho các Agent tự trị, sử dụng các chính sách YAML khai báo để ngăn chặn truy cập tệp trái phép và rò rỉ dữ liệu.
  - **[[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent|ArcBox]]** là một runtime container và VM mã nguồn mở viết bằng Rust cho macOS, cho phép chạy các AI Agent trên các máy ảo siêu nhỏ (microVMs) dùng riêng kernel, hệ thống tệp và mạng với thời gian khởi động dưới 100ms.
- **Quản lý và Tối ưu hóa Mô hình**:
  - **CC Switch** là trợ lý All-in-One trên máy tính giúp cấu hình và chuyển đổi nhanh giữa các công cụ như Claude Code, Codex, OpenClaw, Hermes Agent và hỗ trợ mô hình Kimi K3 mới của Moonshot AI (mô hình lớp 3T với 2.8 nghìn tỷ tham số, ngữ cảnh 1 triệu token).
  - **Open Interpreter** (bản fork của OpenAI Codex) được tối ưu hóa để giả lập các harness của Agent nhằm đạt hiệu năng cao nhất trên các mô hình chi phí thấp như Kimi K3, hỗ trợ giao thức thực thi của Codex.
  - **Hermes Agent** của Nous Research tích hợp vòng lặp tự học (learning loop), tự tạo kỹ năng từ trải nghiệm thực tế, hỗ trợ giao diện TUI và kết nối đa nền tảng (Telegram, Discord, Slack).
  - **[[Radar — Hệ sinh thái Agent lập trình & Công cụ hỗ trợ|Pi Agent]] Harness** cung cấp bộ công cụ gồm runtime cốt lõi, API LLM hợp nhất đa nhà cung cấp và CLI hỗ trợ viết mã tương tác.
- **Tự động hóa trình duyệt**:
  - **[[Radar — Trình duyệt Agentic và Tự động hóa tương tác giao diện|BrowserOS]] neo** là trình duyệt phụ chuyên dụng chạy song song bên cạnh Chrome, cho phép người dùng giao việc cho các Agent (Claude Code, Codex, MCP) thực hiện các tác vụ cần đăng nhập như đăng bài mạng xã hội, dọn dẹp hộp thư, cập nhật CRM.
  - **agent-browser** là một CLI tự động hóa trình duyệt viết bằng Rust dành riêng cho các AI Agent.

---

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