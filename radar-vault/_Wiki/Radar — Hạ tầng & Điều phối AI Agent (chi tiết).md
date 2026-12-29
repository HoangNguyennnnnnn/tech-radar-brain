---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-05
---

# Hạ tầng & Điều phối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng & Điều phối AI Agent]] · 9 nguồn · 🗓 2026-08-05

## Tổng hợp đầy đủ

- **elizaOS**: Hệ điều hành ưu tiên cục bộ (local-first) cho phép chạy agent, dữ liệu và mô hình trực tiếp trên thiết bị. Eliza tích hợp sẵn các kênh chat (iMessage, Discord, Telegram, WhatsApp, Slack, Farcaster, X), hỗ trợ giọng nói rảnh tay và ví không lưu ký (non-custodial wallet).
- **[[Radar — Hạ tầng & Điều phối AI Agent|Plano]]**: Di chuyển các mối quan tâm cốt lõi khi triển khai agent (như định tuyến agent, ghi vết, bộ lọc an toàn và tương thích mô hình) ra khỏi mã nguồn ứng dụng chính vào một dataplane thống nhất ngoài tiến trình (out-of-process).
- **Rig**: Thư viện Rust hỗ trợ hơn 20 nhà cung cấp mô hình và 10 tích hợp kho lưu trữ vector dưới một giao diện thống nhất, hỗ trợ cả môi trường Browser-WASM (wasm32-unknown-unknown).
- **OpenPencil**: Công cụ thiết kế vector AI-native mã nguồn mở đầu tiên hỗ trợ các đội ngũ Agent chạy đồng thời (Concurrent [[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Agent Teams]]) để phân rã các trang phức tạp thành các tác vụ không gian phụ và thực thi song song trực tiếp trên live [[Radar — Tính năng lập kế hoạch cá nhân trên Google Search và AI Mode|canvas]].
- **[[Radar — Hạ tầng điều phối, Cổng kết nối và Giám sát AI Agent|LiveKit Agents]]**: Khung phát triển chuyên dụng để xây dựng các voice [[AI Agent]] thời gian thực, hỗ trợ WebRTC, tích hợp điện thoại, phát hiện lượt nói bằng mô hình transformer và tương thích giao thức MCP.
- **Quản lý đội ngũ Agent**:
  - *Paperclip* hoạt động như một bảng điều khiển quản lý doanh nghiệp AI tự chủ, cho phép phân bổ mục tiêu, ngân sách, giám sát chi phí và phê duyệt công việc của nhiều agent khác nhau (Claude Code, Cursor, OpenClaw).
  - *Sim* cung cấp không gian làm việc để xây dựng trực quan hoặc bằng mã nguồn, kết nối hơn 1.000 tích hợp và quản lý các tác vụ theo lịch trình.
- **Hạ tầng cá nhân**:
  - *ZeroClaw* là một hạ tầng trợ lý cá nhân chạy bằng một tệp nhị phân Rust duy nhất, kết nối với hơn 20 nhà cung cấp LLM và hoạt động qua 30+ kênh truyền thông.
  - *Open Brain (OB1)* xây dựng lớp hạ tầng bộ nhớ chia sẻ thông qua cơ sở dữ liệu vector và giao thức mở, giúp tất cả các công cụ AI của người dùng (Claude, ChatGPT, Cursor) chia sẻ chung một ký ức dài hạn.

## Nguồn (9)
- [[2026-08-05_radar_katanemoplano|katanemo/plano]] · [link](https://github.com/katanemo/plano)
- [[2026-08-05_radar_ZSeven-Wopenpencil|ZSeven-W/openpencil]] · [link](https://github.com/ZSeven-W/openpencil)
- [[2026-08-05_radar_0xPlaygroundsrig|0xPlaygrounds/rig]] · [link](https://github.com/0xPlaygrounds/rig)
- [[2026-08-05_radar_livekitagents|livekit/agents]] · [link](https://github.com/livekit/agents)
- [[2026-08-04_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)
- [[2026-08-04_radar_simstudioaisim|simstudioai/sim]] · [link](https://github.com/simstudioai/sim)
- [[2026-08-04_radar_paperclipaipaperclip|paperclipai/paperclip]] · [link](https://github.com/paperclipai/paperclip)
- [[2026-08-04_radar_elizaOSeliza|elizaOS/eliza]] · [link](https://github.com/elizaOS/eliza)
- [[2026-08-04_radar_NateBJones-ProjectsOB1|NateBJones-Projects/OB1]] · [link](https://github.com/NateBJones-Projects/OB1)