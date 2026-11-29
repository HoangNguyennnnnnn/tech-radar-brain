---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-29'
---

# Hạ tầng, Sandbox và Điều phối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng, Sandbox và Điều phối AI Agent]] · 10 nguồn · 🗓 2026-09-27

## Tổng hợp đầy đủ

- **Điều phối và Quản lý Quy mô**: Google `AX` (tin 43) là một runtime điều phối agentic mã nguồn mở, cung cấp các cơ chế sandbox, cô lập mạng và quản lý tài nguyên cho các tác vụ agent tích lũy trạng thái. `AgentENV` (tin 15) là nền tảng phân tán chạy các môi trường Firecracker siêu nhanh (khởi động <50ms), hỗ trợ huấn luyện học tăng cường (RL) cho mô hình Kimi K3 của Moonshot AI.
- **Môi trường Sandbox Cục bộ**: `Monty` (tin 19) từ Pydantic là một trình thông dịch Python tối giản, an toàn viết bằng Rust, khởi động sandbox trong dưới 1ms mà không cần container. `SmolVM` (tin 53) cho phép quản lý và chạy các máy ảo Linux tùy chỉnh cục bộ với thời gian khởi động lạnh dưới một giây, đóng gói toàn bộ trạng thái vào một file duy nhất.
- **Tương tác Trình duyệt và Công cụ**: `Stagehand` (tin 55) là SDK (TypeScript, Python, Go) được thiết kế riêng cho agent để trích xuất dữ liệu và tương tác với web thông qua Playwright nhưng sử dụng AI để tự phục hồi khi giao diện thay đổi. `Treg` (tin 38) hoạt động như một "OpenRouter dành cho công cụ", tổng hợp hơn 3.000 endpoint từ 60+ nhà cung cấp giúp agent gọi API chỉ với một token duy nhất.
- **Giao diện và Trải nghiệm**: `StarNet` (tin 14) là một không gian làm việc desktop cục bộ hiển thị dưới dạng trạm không gian pixel-art, nơi các agent thực hiện công việc thực tế dựa trên sơ đồ bố trí phòng ốc. `thinking-orbs` (tin 45) cung cấp các hiệu ứng tải (loading indicator) dạng quả cầu chấm động được tinh chỉnh cho các trạng thái suy nghĩ khác nhau của agent. `mcp-server-cloudflare` (tin 56) kết nối các client MCP với tài khoản Cloudflare để quản lý hạ tầng bằng ngôn ngữ tự nhiên. `agenticSeek` (tin 28) là một giải pháp thay thế Manus AI hoàn toàn cục bộ, hỗ trợ duyệt web và lập trình tự trị mà không cần API đám mây.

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