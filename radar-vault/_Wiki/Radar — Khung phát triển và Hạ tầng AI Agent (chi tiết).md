---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-22'
---

# Khung phát triển và Hạ tầng AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Hạ tầng AI Agent]] · 6 nguồn · 🗓 2026-08-21

## Tổng hợp đầy đủ

- **[[Radar — Khung phát triển và Hạ tầng AI Agent|Microsoft Agent Framework]] (MAF)**: Là khung phát triển mã nguồn mở hỗ trợ cả .NET và Python, giúp các nhóm phát triển đưa agent từ giai đoạn thử nghiệm (prototype) lên vận hành thực tế (production). MAF hỗ trợ các mô hình điều phối dạng đồ thị (graph-based) như tuần tự, đồng thời, bàn giao nhiệm vụ (handoff) và cộng tác nhóm, tích hợp sâu với Azure OpenAI, Microsoft Foundry và GitHub Copilot SDK.
- **Agent Substrate**: Một dự án không chính thức từ Google, thiết kế để quản lý vòng đời của các sandbox chứa agent (hỗ trợ microVMs và gVisor). Hệ thống này cho phép tạm dừng/khôi phục agent trong chưa đầy một giây, giúp tối ưu hóa hạ tầng bằng cách dồn nhiều agent chạy trên cùng một tài nguyên phần cứng (multiplexing).
- **Letta Code**: Hướng tới việc tạo ra các agent "giống con người" hơn là công cụ đơn thuần. Các agent này có bộ nhớ dài hạn, danh tính riêng, tự cải tiến thông qua việc viết lại bộ nhớ, kỹ năng và prompt của chính mình. Người dùng có thể tương tác qua CLI, ứng dụng desktop, web hoặc các nền tảng nhắn tin như Telegram, Slack, Discord.
- **[[Radar — Khung phát triển và Hạ tầng AI Agent|Maka]] & [[Radar — Khung phát triển và Hạ tầng AI Agent|Magnitude]]**: [[Radar — Khung phát triển và Hạ tầng AI Agent|Maka]] (đang trong giai đoạn ấp ủ của Apache) là không gian làm việc AI Agent ưu tiên chạy cục bộ ([[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|local-first]]), ghi lại mọi hoạt động dưới dạng nhật ký bất biến (append-only log). [[Radar — Khung phát triển và Hạ tầng AI Agent|Magnitude]] là agent mã nguồn mở chạy offline hoàn toàn, tự động phân tích cấu hình phần cứng để đề xuất mô hình cục bộ tối ưu nhất mà không cần cài đặt Ollama hay máy chủ suy luận phức tạp.
- **Superpowers**: Cung cấp một phương pháp luận phát triển phần mềm cho coding agent, bắt đầu từ việc làm rõ yêu cầu (spec), [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] thực thi chi tiết theo chuẩn TDD (Test-Driven Development) và vận hành thông qua các sub-agent.

## Nguồn (6)
- [[2026-08-21_radar_apachemaka|apache/maka]] · [link](https://github.com/apache/maka)
- [[2026-08-21_radar_magnitudedevmagnitude|magnitudedev/magnitude]] · [link](https://github.com/magnitudedev/magnitude)
- [[2026-08-21_radar_microsoftagent-framework|microsoft/agent-framework]] · [link](https://github.com/microsoft/agent-framework)
- [[2026-08-21_radar_agent-substratesubstrate|agent-substrate/substrate]] · [link](https://github.com/agent-substrate/substrate)
- [[2026-08-20_radar_letta-ailetta-code|letta-ai/letta-code]] · [link](https://github.com/letta-ai/letta-code)
- [[2026-08-20_radar_obrasuperpowers|obra/superpowers]] · [link](https://github.com/obra/superpowers)

## Liên quan
- [[Radar — Nền tảng và Framework Phát triển AI Agent]]