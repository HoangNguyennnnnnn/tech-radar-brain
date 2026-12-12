---
type: entity
aliases: ["Orca ADE", "stablyai/orca", "Orca"]
source_count: 1
sources:
- 2026-06-23_GitHub_-_stablyaiorca_Orca_is_the_ADE_fo
status: draft
tags:
- type/entity
updated: '2026-12-06'
summary: Orca là ADE (Agentic Development Environment) mã nguồn mở để chạy song song
  cả đội coding agent (Claude Code, Codex, OpenCode…), mỗi agent trong một git worktree
  riêng, theo dõi tập trung, có app di động.
---

# Orca (ADE)

**Orca** (repo [stablyai/orca](https://github.com/stablyai/orca)) là một **ADE** — Agentic Development Environment — để làm việc với **một đội agent chạy song song**: chạy Codex, Claude Code, OpenCode hay Pi cạnh nhau, **mỗi agent trong một git worktree riêng**, theo dõi ở một chỗ. Dùng gói đăng ký của chính người dùng cho từng agent; có bản desktop và mobile. Tự giới thiệu là "The AI Orchestrator for 100x builders"; mã nguồn mở theo giấy phép MIT (repo gắn tag *yc-backed*).

## Tính năng chính

| Tính năng | Mô tả |
|---|---|
| **Parallel Worktrees** | Rải một prompt cho năm agent, mỗi agent một git worktree cô lập — so sánh kết quả rồi merge bản tốt nhất |
| **Mobile Companion** | Theo dõi và điều khiển agent từ điện thoại: báo khi agent xong, gửi follow-up từ bất cứ đâu (iOS, Android) |
| **Terminal Splits** | Terminal kiểu Ghostty dựng bằng WebGL, chia màn hình vô hạn, scrollback còn nguyên sau khi khởi động lại |
| **Design Mode** | Bấm vào phần tử UI trong cửa sổ Chromium thật để gửi HTML, CSS và ảnh chụp đã cắt thẳng vào prompt của agent |
| **GitHub & Linear** | Duyệt PR, issue, project board ngay trong app; mở worktree từ bất kỳ task nào, review không phải đổi ngữ cảnh |
| **SSH Worktrees** | Chạy agent trên máy remote mạnh, đủ sửa file/git/terminal; tự kết nối lại và port forwarding |
| **Annotate AI Diffs** | Comment lên từng dòng diff rồi gửi lại cho agent — review, sửa, commit không rời Orca |
| **Drag Files to Agents** | Editor của VS Code, tự lưu; kéo file/ảnh thẳng vào prompt |
| **Orca CLI** | Chính agent cũng điều khiển được Orca — script mọi workflow bằng `orca worktree create`, `snapshot`, `click`, `fill` |

Kèm theo: Quick open (tìm xuyên worktree, file, agent, lệnh, ngữ cảnh repo) · chuyển tài khoản + theo dõi usage (xem usage và lúc reset rate-limit của Claude/Codex, đổi tài khoản không cần đăng nhập lại) · xem trước Markdown/ảnh/PDF · **Computer Use** (agent thao tác app desktop khi workflow cần tương tác thật) · thông báo và trạng thái chưa đọc. Nhóm phát triển nói họ "ship hằng ngày", changelog mới là danh sách tính năng thật.

## Agent hỗ trợ

Mọi agent chạy được trong terminal — "if it runs in a terminal, it runs in Orca": Claude Code, Codex, Grok, Cursor, GitHub Copilot, OpenCode, Amp, OpenClaude, [[Antigravity]], Pi, oh-my-pi, [[AI Hermes (Nous Research)|Hermes]] Agent, Devin, Goose, Auggie, Autohand Code, Charm, Cline, Codebuff, Command Code, Continue, Droid, Kilocode, Kimi, Kiro, Mistral Vibe, Qwen Code, Rovo Dev, và bất kỳ CLI agent nào khác.

## Cài đặt

- **Desktop** (macOS Apple Silicon/Intel, Windows, Linux AppImage): tải từ onOrca.dev, hoặc `brew install --cask stablyai/orca/orca` (macOS), `yay -S stably-orca-bin` (Arch Linux, AUR).
- **Mobile Companion** (iOS App Store, Android APK): ghép đôi với app desktop.
- Telemetry ẩn danh có tài liệu hướng dẫn tắt (privacy & telemetry docs).
- Cộng đồng: Discord, X/Twitter `@orca_build`; đóng góp theo `CONTRIBUTING.md`. README có bản tiếng Tây Ban Nha, Trung, Nhật, Hàn.

## Số liệu repo (thời điểm capture, 23/6/2026)

6.1k stars · 457 forks · 12 watching · 5,300 commits · 638 releases (mới nhất `v1.4.93`, 23/6/2026).

| Ngôn ngữ | Tỷ lệ |
|---|---|
| TypeScript | 97.2% |
| JavaScript | 1.6% |
| Swift | 0.4% |
| CSS | 0.4% |
| HTML | 0.2% |
| PowerShell | 0.1% |
| Khác | 0.1% |

## Liên quan
- [[Orca (LLM Serving Engine)]]
- [[Claude Code]]
- [[Hermes Agent]]
- [[AutoGPT]]
- [[AI Agent]]