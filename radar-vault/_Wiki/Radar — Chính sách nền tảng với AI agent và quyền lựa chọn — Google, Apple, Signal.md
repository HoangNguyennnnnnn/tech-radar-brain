---
type: note
aliases:
- MCP
- Google Workspace
- WebKit
- DMA
- Signal
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-17'
---

# Chính sách nền tảng với AI agent và quyền lựa chọn — Google, Apple, Signal

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-03

## Vấn đề

- Từ 1/2/2027 Google buộc mọi công cụ do AI agent điều khiển phải vào Gmail, Drive, Calendar qua 8 MCP server Workspace, trong khi server Gmail không gửi được email [[2026-11-27_radar_Google_Will_Make_AI_Agents_Use|nguồn]]. · 🗓 2026-12-03
- Trình duyệt trên iOS vẫn phải dùng WebKit dù DMA của EU từ 2024 đã buộc [[Radar — Cập nhật Siri và Rủi ro Trì hoãn Tính năng Ghi âm trên Apple|Apple]] cho chọn trình duyệt mặc định [[2026-11-22_radar_Why_there_are_still_no_non-Web|nguồn]]. · 🗓 2026-12-03
- AI agent tích hợp sẵn trong hệ điều hành di động có thể thu thập dữ liệu của ứng dụng khác, buộc Signal phải chặn [[2026-11-21_radar_Restricting_AI_agents_in_mobil|nguồn]]. · 🗓 2026-12-03

## Điểm chính

- Google đưa 8 MCP server [[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp|Workspace]] vào GA kèm điều khoản bắt agent đi qua chúng từ 1/2/2027; server Gmail chỉ tìm, đọc, tạo nháp, sắp xếp [[2026-11-27_radar_Google_Will_Make_AI_Agents_Use|nguồn]].
- Mozilla giải thích vì sao iOS chưa có trình duyệt ngoài WebKit dù lượng dùng Firefox trên iOS đã gấp đôi [[2026-11-22_radar_Why_there_are_still_no_non-Web|nguồn]].
- Signal chặn AI agent của hệ điều hành di động thu thập dữ liệu Signal; trước đó từng làm vậy với [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] [[2026-11-21_radar_Restricting_AI_agents_in_mobil|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chính sách nền tảng với AI agent và quyền lựa chọn — Google, Apple, Signal (chi tiết)|Chính sách nền tảng với AI agent và quyền lựa chọn — Google, Apple, Signal — chi tiết]]

## Nguồn (3)
- [[2026-11-27_radar_Google_Will_Make_AI_Agents_Use|Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email]] · [link](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) · 📅 Thu, 26 Nov 2026 09:44:23 +0000
- [[2026-11-22_radar_Why_there_are_still_no_non-Web|Why there are still no non-WebKit browsers on iOS]] · [link](https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/) · 📅 Fri, 20 Nov 2026 15:03:31 +0000
- [[2026-11-21_radar_Restricting_AI_agents_in_mobil|Restricting AI agents in mobile operating systems platforms from capturing data]] · [link](https://signal.org/blog/protecting-your-privacy/) · 📅 Fri, 20 Nov 2026 09:42:16 +0000

## Liên quan
- [[Radar — Sự mở rộng của các Agent AI cá nhân trên thiết bị di động Meta Muse và Google]]