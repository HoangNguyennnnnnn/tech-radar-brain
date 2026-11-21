---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-20
---

# Khung phát triển & SDK cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển & SDK cho AI Agent]] · 5 nguồn · 🗓 2026-09-20

## Tổng hợp đầy đủ

- **[[Radar — Khung phát triển & SDK cho AI Agent|Agent Lightning]] v1.0 (Microsoft)**: Được tái cấu trúc hoàn toàn để tối giản hóa việc huấn luyện học tăng cường (RL) cho AI Agent. Khung này cho phép huấn luyện trực tiếp trên Kubernetes thông qua K8s Jobs mà không cần sandbox bên ngoài. Với chỉ 6.000 mẫu huấn luyện, quy trình làm việc end-to-end giúp cải thiện đáng kể hiệu suất giải quyết lỗi phần mềm trên [[Radar — Môi trường phát triển và Huấn luyện Agentic|SWE-bench]]. Kiến trúc gồm 3 thành phần: Trainer (chạy verl và vLLM), [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|API Gateway]] (proxy yêu cầu mô hình) và Agent Lightning proxy.
- **Strands Agents SDK**: Giải pháp thay thế cho việc tự viết vòng lặp agent thủ công. SDK này chạy trực tiếp trong tiến trình của nhà phát triển, hỗ trợ đầy đủ các tính năng kiểm soát vòng đời (giới hạn lượt, ngân sách token, hủy bỏ), MCP (Model Context Protocol), đa agent, bộ nhớ, truyền dữ liệu (streaming) và đánh giá (evals).
- **Hệ sinh thái Vercel**:
  - **Vercel AI SDK**: Bộ công cụ TypeScript hỗ trợ kết nối đồng thời nhiều nhà cung cấp lớn (OpenAI, Anthropic, Google) qua một API hợp nhất hoặc kết nối trực tiếp qua SDK riêng lẻ.
  - **Eve**: Khung phát triển agent có cấu trúc thư mục quy ước rõ ràng (agent.ts, instructions.md, tools/, skills/, channels/, schedules/), giúp các coding agent dễ dàng đọc hiểu và thao tác trực tiếp trên hệ thống tệp tin cục bộ.
- **Ouroboros**: Hệ điều hành Agent OS tập trung vào các quy trình mã hóa AI có thể tái phát (replayable). Agent tự học hỏi và sửa sai qua từng thế hệ mà không cần kỹ nghệ prompt phức tạp, hỗ trợ 14 môi trường chạy (Claude Code, Codex CLI, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI...).

---

## Nguồn (5)
- [[2026-09-20_radar_microsoftagent-lightning|microsoft/agent-lightning]] · [link](https://github.com/microsoft/agent-lightning)
- [[2026-09-19_radar_strands-agentsharness-sdk|strands-agents/harness-sdk]] · [link](https://github.com/strands-agents/harness-sdk)
- [[2026-09-18_radar_vercelai|vercel/ai]] · [link](https://github.com/vercel/ai)
- [[2026-09-18_radar_verceleve|vercel/eve]] · [link](https://github.com/vercel/eve)
- [[2026-09-18_radar_Q00ouroboros|Q00/ouroboros]] · [link](https://github.com/Q00/ouroboros)