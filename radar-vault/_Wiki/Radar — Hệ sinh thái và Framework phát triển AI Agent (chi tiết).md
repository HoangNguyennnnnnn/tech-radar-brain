---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-19
---

# Hệ sinh thái và Framework phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái và Framework phát triển AI Agent]] · 11 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật, tích hợp đầy đủ thông tin cũ và mới:

# BẢN TỔNG HỢP: Sự phát triển của AI Agent và Hệ điều hành chuyên dụng

Sự phát triển của [[AI Agent]] đang chuyển dịch mạnh mẽ từ các thư viện gọi API đơn giản sang các hệ điều hành và framework chuyên dụng, tối ưu hóa hiệu năng và khả năng tự vận hành:

- **[[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] [[Radar — Hệ sinh thái và Framework phát triển AI Agent|AI SDK]] & Eve**: [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] cung cấp [[Radar — Hệ sinh thái và Framework phát triển AI Agent|AI SDK]] dưới dạng bộ công cụ TypeScript mã nguồn mở, hỗ trợ Next.js, React, Svelte, Vue, Angular và Node.js 22+. Nó tích hợp sẵn Vercel AI Gateway để kết nối đồng thời với OpenAI, Anthropic, Google. Song song đó, framework `eve` của Vercel tổ chức agent theo cấu trúc thư mục trực quan (instructions, tools, skills, channels, schedules), giúp dễ dàng kiểm tra và vận hành. Đây là khung phát triển ưu tiên hệ thống tệp (filesystem-first), giúp cấu trúc Agent trực quan và dễ vận hành.
- **MemOS 2.0 (Stardust)**: Hệ điều hành [[Radar — Tối ưu hóa hiệu năng phần cứng và bộ nhớ cho LLM|bộ nhớ cho LLM]] và Agent, hợp nhất việc lưu trữ, truy xuất và quản lý bộ nhớ dài hạn dưới dạng đồ thị (graph) thay vì chỉ là kho lưu trữ embedding thông thường. MemOS hỗ trợ đa phương thức (văn bản, hình ảnh, dấu vết công cụ) và giúp tiết kiệm 35.24% token, đồng thời hỗ trợ DeepSeek Harness (dsh).
- **Ouroboros**: Một hệ điều hành Agent tập trung vào các quy trình lập trình AI có thể tái hiện (replayable). Agent tự động chạy, thất bại và tự thông minh hơn qua từng thế hệ mà không cần kỹ nghệ gợi ý ([[Radar — Hệ sinh thái AI Agent & Công cụ lập trình|prompt engineering]]) phức tạp, hỗ trợ 14 môi trường runtime bao gồm Claude Code, Codex CLI, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI. Hệ thống này vận hành thông qua vòng lặp tiến hóa có kiểm soát ngân sách (budgeted evolution loop).
- **[[Radar — Hệ sinh thái và Framework phát triển AI Agent|OpenFang]]**: Hệ điều hành Agent viết hoàn toàn bằng Rust với hơn 137K dòng code, biên dịch thành một file binary duy nhất khoảng 32MB. Điểm đặc biệt của OpenFang là cơ chế "Hands" - các gói tính năng tự trị chạy theo lịch trình 24/7 mà không cần người dùng nhập liệu, hoạt động độc lập thay vì chờ đợi câu lệnh.
- **ZeroClaw**: Hạ tầng trợ lý AI cá nhân viết bằng Rust, cho phép người dùng sở hữu toàn bộ dữ liệu và chạy cục bộ trên máy. ZeroClaw kết nối với hơn 20 nhà cung cấp LLM và tương tác qua hơn 30 kênh như Discord, Telegram, Matrix, email, voice, webhooks.
- **Strands Agents**: Cung cấp SDK mã nguồn mở cho Python và TypeScript để kiểm soát vòng lặp Agent, bao gồm các tính năng: giới hạn lượt, ngân sách token, hỗ trợ MCP (Model Context Protocol) và kiến trúc đa agent.
- **Rowboat**: Nền tảng biến việc sử dụng AI từ "chơi đơn" thành "chơi nhiều người" (multiplayer) thông qua các "Spaces" chia sẻ tệp và bảng trắng, cho phép mỗi thành viên chạy Agent riêng trên máy cục bộ.
- **[[Radar — Nền tảng RAG và Trợ lý AI tự lưu trữ (Self-hosted)|Octop]]**: Trợ lý AI tự lưu trữ (self-hosted) hỗ trợ đa người dùng, đa agent với các tính cách dựa trên hệ thống MBTI.
- **LibreChat v0.8.8-rc3**: Bổ sung Agent Management API và tính năng không gian làm việc thử nghiệm, cho phép Agent chạy lệnh Bash và duyệt thư mục cục bộ với quyền kiểm soát bảo mật chặt chẽ.

## Nguồn (11)
- [[2026-09-19_radar_rowboatlabsrowboat|rowboatlabs/rowboat]] · [link](https://github.com/rowboatlabs/rowboat)
- [[2026-09-19_radar_GCWingOpenBitFun|GCWing/OpenBitFun]] · [link](https://github.com/GCWing/OpenBitFun)
- [[2026-09-19_radar_strands-agentsharness-sdk|strands-agents/harness-sdk]] · [link](https://github.com/strands-agents/harness-sdk)
- [[2026-09-18_radar_vercelai|vercel/ai]] · [link](https://github.com/vercel/ai)
- [[2026-09-18_radar_verceleve|vercel/eve]] · [link](https://github.com/vercel/eve)
- [[2026-09-18_radar_TencentCloudOctop|TencentCloud/Octop]] · [link](https://github.com/TencentCloud/Octop)
- [[2026-09-18_radar_Q00ouroboros|Q00/ouroboros]] · [link](https://github.com/Q00/ouroboros)
- [[2026-09-18_radar_MemTensorMemOS|MemTensor/MemOS]] · [link](https://github.com/MemTensor/MemOS)
- [[2026-09-17_radar_RightNow-AIopenfang|RightNow-AI/openfang]] · [link](https://github.com/RightNow-AI/openfang)
- [[2026-09-16_radar_danny-avilaLibreChat|danny-avila/LibreChat]] · [link](https://github.com/danny-avila/LibreChat)
- [[2026-09-15_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)