---
aliases:
- AgentENV
- Google AX
- Monty
- Stagehand
- SmolVM
- Treg
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-09-29'
---

# Hạ tầng, Sandbox và Điều phối AI Agent

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-09-27

## Điểm chính

- Các giải pháp hạ tầng tập trung vào việc chạy môi trường agent (sandbox) an toàn, hiệu năng cao và có khả năng mở rộng quy mô lớn.
- Google giới thiệu AX, một runtime [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|điều phối agent]] mang tính khai báo (declarative) tương tự như Kubernetes để quản lý hàng tỷ tác vụ.
- Các sandbox siêu nhẹ như [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent|Monty]] (viết bằng Rust cho Python) và SmolVM (máy ảo Linux siêu nhẹ) thay thế container truyền thống để giảm độ trễ và chi phí.
- AgentENV (AENV) hỗ trợ chạy môi trường agent quy mô lớn bằng cách sử dụng Firecracker, phục vụ cho việc huấn luyện RL của Kimi K3.
- Các công cụ tương tác web và API như Stagehand (SDK trình duyệt cho agent) và [[Radar — Kỹ năng và Tích hợp công cụ cho AI Agent|Treg]] ([[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở|OpenRouter]] cho các công cụ của agent) tối ưu hóa khả năng hành động của AI.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng, Sandbox và Điều phối AI Agent (chi tiết)|Hạ tầng, Sandbox và Điều phối AI Agent — chi tiết]]

## Nguồn (10)
- [[2026-09-27_radar_androoAGIstarnet|androoAGI/starnet]] · [link](https://github.com/androoAGI/starnet)
- [[2026-09-26_radar_kvcache-aiAgentENV|kvcache-ai/AgentENV]] · [link](https://github.com/kvcache-ai/AgentENV)
- [[2026-09-26_radar_pydanticmonty|pydantic/monty]] · [link](https://github.com/pydantic/monty)
- [[2026-09-26_radar_FosowlagenticSeek|Fosowl/agenticSeek]] · [link](https://github.com/Fosowl/agenticSeek)
- [[2026-09-24_radar_superdesigndevtreg|superdesigndev/treg]] · [link](https://github.com/superdesigndev/treg)
- [[2026-09-24_radar_googleax|google/ax]] · [link](https://github.com/google/ax)
- [[2026-09-24_radar_Jakubantalikthinking-orbs|Jakubantalik/thinking-orbs]] · [link](https://github.com/Jakubantalik/thinking-orbs)
- [[2026-09-22_radar_smol-machinessmolvm|smol-machines/smolvm]] · [link](https://github.com/smol-machines/smolvm)
- [[2026-09-22_radar_browserbasestagehand|browserbase/stagehand]] · [link](https://github.com/browserbase/stagehand)
- [[2026-09-22_radar_cloudflaremcp-server-cloudflar|cloudflare/mcp-server-cloudflare]] · [link](https://github.com/cloudflare/mcp-server-cloudflare)

## Liên quan
- [[Radar — Hạ tầng và nền tảng vận hành AI Agent ở quy mô lớn]]
- [[Radar — Khung phát triển và Điều phối AI Agent]]
- [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent (chi tiết)]]
- [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent]]