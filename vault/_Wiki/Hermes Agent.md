---
aliases:
- Hermes Agent
- Hermes tự cải thiện
source_count: 2
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|Hermes Agent README (GitHub)]]'
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|2026-06-21 httpsrawgithubusercontentcomnousresearch]]'
status: review
summary: AI agent tự cải thiện mã nguồn mở của Nous Research với vòng lặp tự học khép
  kín chạy nền.
tags:
- type/entity
type: entity
updated: '2026-07-24'
---

# Hermes Agent

**Hermes Agent** là **[[AI Agent]] tự cải thiện** (self-improving) mã nguồn mở của
[[AI Hermes (Nous Research)]] (phát hành 2/2026). Khác [[Large Language Model|LLM]] chat thường, nó có **vòng lặp tự học
khép kín** chạy nền lâu dài.

## Năng lực (theo README chính thức)
- **Skill từ kinh nghiệm:** sau tác vụ phức tạp, agent **tự viết skill file** tái dùng; skill
  tự cải thiện khi dùng.
- **Bộ nhớ bền:** **FTS5 session search** + tóm tắt LLM cho recall xuyên phiên; agent-curated
  memory + nudge định kỳ; mô hình hoá người dùng (Honcho dialectic).
- **Model-agnostic:** dùng bất kỳ model (Nous Portal, OpenRouter 200+, [[NVIDIA]] NIM…), đổi bằng
  `hermes model`, không lock-in.
- **Đa nền tảng:** Telegram/Discord/Slack/WhatsApp/Signal/CLI qua 1 gateway; chạy
  local/Docker/SSH/Modal/Daytona ($5 VPS hoặc serverless).
- **Lịch tự động:** cron tích hợp (daily report, nightly backup, weekly audit); spawn subagent
  song song. Tương thích chuẩn mở agentskills.io.

## Liên hệ Second Brain
Minh chứng SOTA cho hướng [[Nightly Dreaming (LLM Wiki)]] + [[Wiki Compiler]]: "skill từ kinh
nghiệm" ≈ playbook, **FTS5 memory** ≈ tầng tìm kiếm nhanh (hướng mở rộng khi vault lớn). So với [[Mem0]] /
[[A-MEM (Agentic Memory)]] (bộ nhớ), [[AI Hermes (Nous Research)|Hermes]] là **runtime agent** đầy đủ. Nhẹ hơn nhiều so với
[[AutoGPT]] (cần Docker, UI) — thiết kế CLI/script, chạy serverless gần như $0.

## Cài đặt (chính thức)
- Linux/macOS/WSL: `curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash`
- Windows: `iex (irm https://hermes-agent.nousresearch.com/install.ps1)`

## Liên quan
- [[Forge]]
- [[Frontier LLMs]]
- [[Agentic System with Latent Context]]
- [[LangChain]]
- [[OpenHermes (Dataset)]]
- [[Agentic RAG]]

## Cập nhật [2026-07-24]

**Hermes Agent** là một hệ thống [[AI Agent]] tự cải thiện (self-improving [[AI Agent]]) được phát triển bởi [[Nous Research]]. Điểm cốt lõi của Hermes Agent là vòng lặp học tập tích hợp (built-in learning loop), cho phép nó tự động tạo kỹ năng từ kinh nghiệm thực tế, tinh chỉnh trong quá trình sử dụng, chủ động củng cố tri thức, tìm kiếm qua lịch sử hội thoại và xây dựng mô hình người dùng theo thời gian.

### Tính năng và Kiến trúc nổi bật
- **Đa nền tảng & Giao diện:** Cung cấp giao diện TUI (Terminal User Interface) đầy đủ tính năng cùng cổng kết nối đa nền tảng chat qua [[AI Hermes (Nous Research)]] bao gồm Telegram, Discord, Slack, WhatsApp, Signal và CLI chỉ từ một tiến trình gateway duy nhất.
- **Linh hoạt Mô hình (Model Agnostic):** Hỗ trợ chuyển đổi linh hoạt qua lệnh `hermes model` giữa hàng trăm mô hình từ Nous Portal, OpenRouter, NovitaAI, [[NVIDIA]] NIM, OpenAI hoặc các endpoint tuỳ chỉnh mà không cần sửa đổi mã nguồn.
- **Hệ thống Kỹ năng & Trí nhớ:** Tự động tạo kỹ năng (skills) sau các tác vụ phức tạp, tích hợp tìm kiếm văn bản đầy đủ (FTS5) kết hợp tóm tắt bằng LLM để truy hồi xuyên phiên (cross-session recall), cùng cơ chế mô hình hóa người dùng thông qua phương pháp Honcho dialectic.
- **Tự động hóa & Phân rã tác vụ:** Tích hợp bộ lập lịch cron cho các tác vụ định kỳ, khả năng sinh các subagent độc lập để xử lý song song, và hỗ trợ nhiều backend thực thi terminal khác nhau (local, Docker, SSH, Singularity, Modal, Daytona).

Xem thêm chi tiết tại [[Hermes 3 (LLM)]], [[OpenHermes (Dataset)]], và các công cụ liên quan như [[RAG-MCP]], [[Agentic RAG]].