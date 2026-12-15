---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-07
---

# Trợ lý và Khung phát triển Lập trình AI (AI Coding Agents & Frameworks) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trợ lý và Khung phát triển Lập trình AI (AI Coding Agents & Frameworks)]] · 6 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **[[Radar — Trợ lý và Khung phát triển Lập trình AI (AI Coding Agents & Frameworks)|Qwen Code]]**: Trợ lý [[Radar — Quy trình Lập trình Kết hợp Gemini Neon và Claude Code|lập trình AI]] mã nguồn mở hoạt động trên [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]], hỗ trợ Auto-[[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]], Auto-[[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]], SubAgents, và giao thức MCP. Công cụ này không bị khóa nhà cung cấp (no vendor lock-in), hỗ trợ nhiều API (OpenAI, Anthropic, Gemini, Qwen) và các mô hình chạy cục bộ (Ollama, vLLM). Qwen Code đang tự cải tiến bằng cách sử dụng chính agent của mình để báo lỗi, gửi PR và chạy thử nghiệm.
- **AionUi**: Nền tảng Cowork miễn phí, mã nguồn mở cho phép [[AI Agent]] hoạt động trực tiếp trên tệp tin, viết mã, duyệt web và tự động hóa tác vụ với sự kiểm soát của người dùng. Hỗ trợ truy cập từ xa qua WebUI và các ứng dụng nhắn tin (Telegram, WeChat, Lark). AionUi hợp tác với Kimi để cung cấp gói Kimi "Allegretto" miễn phí cho các nhà đóng góp.
- **BitFun**: Ứng dụng desktop kết hợp runtime Rust, cho phép biến mọi tác vụ thành một ứng dụng nhỏ (Mini App). BitFun hỗ trợ lập trình trong kho lưu trữ Git thực tế, nghiên cứu văn phòng, thực thi trên desktop và đồng bộ hóa đa thiết bị tự lưu trữ ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]) không qua đám mây trung gian.
- **Open SWE**: Khung phát triển bất đồng bộ mã nguồn mở xây dựng trên LangGraph và Deep Agents. Nó cung cấp kiến trúc tương tự các hệ thống nội bộ của Stripe (Minions), Ramp (Inspect), và Coinbase (Cloudbot), bao gồm sandbox đám mây, tích hợp [[Radar — Tự host dịch vụ và rời bỏ SaaS lớn|Slack]]/Linear, điều phối [[Radar — Châm biếm và trò chơi về văn hoá AI trên Show HN|subagent]] và tự động tạo PR.
- **[[Radar — Trợ lý và Khung phát triển Lập trình AI (AI Coding Agents & Frameworks)|Code Puppy]]**: Trợ lý AI viết mã được phát triển nhằm phản ứng lại việc Windsurf và Cursor tăng giá và giới hạn mô hình. Nó hỗ trợ plugin DBOS để thực thi bền bỉ, giúp khôi phục các phiên chạy dài của agent sau khi gặp sự cố.
- **Agent Skills**: Bộ kỹ năng kỹ thuật chuẩn hóa dành cho AI coding agent, đóng gói dưới dạng các lệnh slash tương ứng với vòng đời phát triển phần mềm (như `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`). Lệnh `/build` có khả năng tự động tạo kế hoạch và thực thi toàn bộ tác vụ trong một lượt duyệt duy nhất của người dùng.

## Nguồn (6)
- [[2026-08-07_radar_QwenLMqwen-code|QwenLM/qwen-code]] · [link](https://github.com/QwenLM/qwen-code)
- [[2026-08-07_radar_iOfficeAIAionUi|iOfficeAI/AionUi]] · [link](https://github.com/iOfficeAI/AionUi)
- [[2026-08-07_radar_GCWingBitFun|GCWing/BitFun]] · [link](https://github.com/GCWing/BitFun)
- [[2026-08-07_radar_langchain-aiopen-swe|langchain-ai/open-swe]] · [link](https://github.com/langchain-ai/open-swe)
- [[2026-08-06_radar_mpfaffenbergercode_puppy|mpfaffenberger/code_puppy]] · [link](https://github.com/mpfaffenberger/code_puppy)
- [[2026-08-06_radar_addyosmaniagent-skills|addyosmani/agent-skills]] · [link](https://github.com/addyosmani/agent-skills)