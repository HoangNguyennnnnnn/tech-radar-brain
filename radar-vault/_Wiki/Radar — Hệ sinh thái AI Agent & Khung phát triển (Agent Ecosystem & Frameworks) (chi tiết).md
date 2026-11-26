---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-26'
---

# Hệ sinh thái AI Agent & Khung phát triển (Agent Ecosystem & Frameworks) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Khung phát triển (Agent Ecosystem & Frameworks)]] · 11 nguồn · 🗓 2026-09-22

## Tổng hợp đầy đủ

- **Tương tác Web & Desktop**: [[Radar — Hệ sinh thái AI Agent & Khung phát triển (Agent Ecosystem & Frameworks)|Stagehand]] (phát triển bởi Browserbase) thay thế Playwright trong việc xây dựng Agent duyệt web, hỗ trợ tự phục hồi khi giao diện thay đổi và lưu trữ session. Agent Desktop sử dụng cây tiếp cận (accessibility trees) của hệ điều hành thay vì đoán pixel để điều khiển ứng dụng desktop an toàn.
- **Quản lý Vòng lặp & Sandbox**: Flue Framework cho phép định nghĩa Agent dưới dạng hàm TypeScript chạy trong sandbox cục bộ hoặc container từ xa. Strands Agents cung cấp SDK cho cả Python và TS để quản lý ngân sách token, giới hạn lượt chạy và tích hợp MCP. Smolvm cung cấp các máy ảo Linux siêu nhẹ (microVMs) có thời gian khởi động lạnh dưới 1 giây để chạy Agent cục bộ an toàn.
- **Bộ nhớ Agent**: Mem0 ra mắt thuật toán bộ nhớ mới (tháng 4/2026) giúp giảm lượng token tiêu thụ và độ trễ (p50 khoảng 0.88s - 1.09s). Thuật toán mới sử dụng cơ chế trích xuất "chỉ thêm" (ADD-only) một lần gọi LLM, lưu trữ các sự kiện do Agent tạo ra như dữ liệu gốc, liên kết thực thể và suy luận theo thời gian (temporal reasoning).
- **Huấn luyện & Môi trường**: Agent Lightning (Microsoft) hỗ trợ huấn luyện Agent bằng học tăng cường (RL). Với chỉ 6.000 mẫu huấn luyện, quy trình này giúp mô hình Qwen3.5-9B nâng điểm SWE-bench Verified từ 41.8% lên 56.4%. WebCodex cho phép các Agent đám mây (như ChatGPT, Claude) truy cập trực tiếp vào môi trường phát triển cục bộ của người dùng thông qua OpenAI Secure Tunnel mà không cần chuyển mã nguồn lên đám mây. Coder định nghĩa môi trường phát triển đám mây bằng Terraform và tích hợp Agent chạy trực tiếp trên hạ tầng doanh nghiệp.

## Nguồn (11)
- [[2026-09-22_radar_diffusionstudioeditor|diffusionstudio/editor]] · [link](https://github.com/diffusionstudio/editor)
- [[2026-09-22_radar_krillinaiOpenCreator|krillinai/OpenCreator]] · [link](https://github.com/krillinai/OpenCreator)
- [[2026-09-22_radar_browserbasestagehand|browserbase/stagehand]] · [link](https://github.com/browserbase/stagehand)
- [[2026-09-22_radar_smol-machinessmolvm|smol-machines/smolvm]] · [link](https://github.com/smol-machines/smolvm)
- [[2026-09-21_radar_withastroflue|withastro/flue]] · [link](https://github.com/withastro/flue)
- [[2026-09-21_radar_lahfiragent-desktop|lahfir/agent-desktop]] · [link](https://github.com/lahfir/agent-desktop)
- [[2026-09-21_radar_mem0aimem0|mem0ai/mem0]] · [link](https://github.com/mem0ai/mem0)
- [[2026-09-20_radar_microsoftagent-lightning|microsoft/agent-lightning]] · [link](https://github.com/microsoft/agent-lightning)
- [[2026-09-19_radar_strands-agentsharness-sdk|strands-agents/harness-sdk]] · [link](https://github.com/strands-agents/harness-sdk)
- [[2026-09-19_radar_yyjeqhcwebcodex|yyjeqhc/webcodex]] · [link](https://github.com/yyjeqhc/webcodex)
- [[2026-09-19_radar_codercoder|coder/coder]] · [link](https://github.com/coder/coder)

## Liên quan
- [[Radar — Tự động hóa Web & Thao tác Desktop bằng Agent]]