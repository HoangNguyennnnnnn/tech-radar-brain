---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-10-24
---

# Môi trường làm việc (Workspace) và Điều phối Đa Agent (Multi-Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường làm việc (Workspace) và Điều phối Đa Agent (Multi-Agent]] · 11 nguồn · 🗓 2026-10-24

## Tổng hợp đầy đủ

- **[[Radar — Môi trường làm việc (Workspace) và Điều phối Đa Agent (Multi-Agent|OpenBot]] & Ghostex**: OpenBot (thuộc CopilotKit) đóng vai trò là mẫu mở nguồn cấp cho mỗi AI đồng nghiệp một máy tính riêng biệt với trình duyệt, tệp tin và công cụ được phân quyền, cho phép can thiệp khi cần. Ghostex cung cấp không gian làm việc native bằng Rust/GPUI hỗ trợ cùng lúc hơn 20 agent trên máy tính và ứng dụng di động.
- **Tự động hóa vận chuyển nội dung và dự án**: Beav (tiền thân là RedBox) tập trung vào quy trình sáng tạo nội dung mạng xã hội (Tiểu Hồng Thư, Bilibili, YouTube) từ bước thu thập tin tức, phân tích cấu trúc video đến dựng nội dung và tạo gói bài đăng. It's a Plan đóng vai trò là công cụ theo dõi vấn đề/dự án hỗ trợ Agent tham gia nhận nhiệm vụ trực tiếp trên bảng công việc.
- **Hệ thống chuyên dụng cho Agent**: Comp AI CRM hoạt động theo nguyên tắc Agent tự quản lý danh sách việc cần làm, nghiên cứu thông tin dựa trên ngân sách token và ghi chép minh chứng xác thực mà không tự suy đoán độ tin cậy. PilotDeck 2.0 (phát triển bởi THUNLP, ModelBest, OpenBMB) mang đến hệ điều hành Agent dựa trên khái niệm WorkSpace, duy trì theo dõi công việc qua hơn 2.000 tin nhắn tương tác.
- **Điều phối và Tương tác**: [[Radar — Môi trường & Công cụ Điều phối Coding Agent|Codync]] và Rakazo biến các coding agent cục bộ (Claude Code, Codex, Cursor...) thành các bot duy trì phản hồi qua tin nhắn di động hoặc giao diện web. oh-my-claudecode (OMC) hỗ trợ điều phối đa agent cho Claude Code. LibreChat v0.8.8 cập nhật Agent Management API, cho phép cấp không gian làm việc gắn kèm để Agent chạy lệnh Bash và quản lý tệp tin. CopilotKit giới thiệu Open Intelligent UI – khung làm việc tạo giao diện sinh (Generative UI) cho phép trả lời câu hỏi bằng các công cụ tính toán, mô hình 3D và bảng so sánh trực quan.

---

## Nguồn (11)
- [[2026-10-24_radar_CopilotKitOpenBot|CopilotKit/OpenBot]] · [link](https://github.com/CopilotKit/OpenBot)
- [[2026-10-22_radar_JamailarBeav|Jamailar/Beav]] · [link](https://github.com/Jamailar/Beav)
- [[2026-10-21_radar_trycompaicrm|trycompai/crm]] · [link](https://github.com/trycompai/crm)
- [[2026-10-21_radar_croffasiaitsaplan|croffasia/itsaplan]] · [link](https://github.com/croffasia/itsaplan)
- [[2026-10-21_radar_leepokaiCodync|leepokai/Codync]] · [link](https://github.com/leepokai/Codync)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-19_radar_maddadaGhostex|maddada/Ghostex]] · [link](https://github.com/maddada/Ghostex)
- [[2026-10-19_radar_OpenBMBPilotDeck|OpenBMB/PilotDeck]] · [link](https://github.com/OpenBMB/PilotDeck)
- [[2026-10-19_radar_elie222rakazo|elie222/rakazo]] · [link](https://github.com/elie222/rakazo)
- [[2026-10-13_radar_CopilotKitOpenIntelligentUI|CopilotKit/OpenIntelligentUI]] · [link](https://github.com/CopilotKit/OpenIntelligentUI)
- [[2026-10-12_radar_Yeachan-Heooh-my-claudecode|Yeachan-Heo/oh-my-claudecode]] · [link](https://github.com/Yeachan-Heo/oh-my-claudecode)