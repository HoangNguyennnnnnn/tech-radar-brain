---
aliases:
- Hermes Agent
- Hermes tự cải thiện
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|Hermes Agent README (GitHub)]]'
status: review
summary: AI agent tự cải thiện mã nguồn mở của Nous Research với vòng lặp tự học khép
  kín chạy nền.
tags:
- type/entity
type: entity
updated: '2026-07-23'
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
- [[Agentic RAG]]