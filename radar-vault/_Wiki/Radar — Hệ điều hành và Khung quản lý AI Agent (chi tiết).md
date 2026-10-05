---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-05'
---

# Hệ điều hành và Khung quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành và Khung quản lý AI Agent]] · 6 nguồn · 🗓 2026-08-04

## Tổng hợp đầy đủ

- **[[Radar — Hệ điều hành và Khung quản lý AI Agent|elizaOS]]**: Gồm hai phần chính: Eliza (ứng dụng trợ lý AI hỗ trợ chat, giọng nói, tự động hóa trình duyệt, ví phi lưu ký) và elizaOS (thời gian chạy - runtime và hệ điều hành bên dưới). Hệ điều hành này có thể kiểm soát toàn bộ máy tính, khởi động máy tính để bàn Linux hoặc chạy trên Android như một trợ lý hệ thống. Toàn bộ dữ liệu và mô hình đều chạy cục bộ trên thiết bị của người dùng.
- **Paperclip**: Được ví như một "công ty" quản lý các "nhân viên" là các [[AI Agent]] (như [[Radar — Trợ lý AI Cá nhân & Giao diện Web cho Agent|OpenClaw]], Claude Code, Cursor). Người dùng định nghĩa mục tiêu [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] (ví dụ: "Xây dựng ứng dụng ghi chú đạt 1 triệu USD MRR"), phân bổ ngân sách, thiết lập sơ đồ tổ chức và phê duyệt chiến lược. Paperclip sẽ điều phối các tác tử chạy tự động 24/7 và hiển thị chi phí, tiến độ trên một bảng điều khiển tập trung.
- **Sim (sim.ai)**: Một không gian làm việc đám mây hoặc tự lưu trữ (self-hosted bằng Bun và Docker) để xây dựng và triển khai các tác tử AI. Sim hỗ trợ kết nối hơn 1.000 tích hợp (Slack, Notion, HubSpot, Salesforce...) và mọi LLM lớn, tích hợp sẵn cơ sở dữ liệu (Tables), lưu trữ tệp (Files) và bộ nhớ tác tử (Knowledge).
- **ZeroClaw**: Hạ tầng trợ lý AI cá nhân chạy trên một file nhị phân Rust duy nhất. ZeroClaw kết nối với hơn 20 nhà cung cấp LLM, tiếp cận thế giới qua hơn 30 kênh (Discord, Telegram, Matrix, email, voice...) và thực thi hành động thông qua shell, trình duyệt hoặc các máy chủ MCP tùy chỉnh.
- **DeerFlow 2.0 (ByteDance)**: Được viết lại hoàn toàn từ phiên bản 1, DeerFlow 2.0 là khung siêu tác tử mã nguồn mở sử dụng hộp cát (sandboxes), bộ nhớ, kỹ năng và cổng tin nhắn để xử lý các tác vụ phức tạp. ByteDance khuyến nghị sử dụng các mô hình Doubao-Seed-2.0-Code, DeepSeek v3.2 và Kimi 2.5 để vận hành hệ thống này.

---

## Nguồn (6)
- [[2026-08-04_radar_simstudioaisim|simstudioai/sim]] · [link](https://github.com/simstudioai/sim)
- [[2026-08-04_radar_paperclipaipaperclip|paperclipai/paperclip]] · [link](https://github.com/paperclipai/paperclip)
- [[2026-08-04_radar_elizaOSeliza|elizaOS/eliza]] · [link](https://github.com/elizaOS/eliza)
- [[2026-08-04_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)
- [[2026-08-03_radar_ashishpatel26500-AI-Agents-Pro|ashishpatel26/500-AI-Agents-Projects]] · [link](https://github.com/ashishpatel26/500-AI-Agents-Projects)
- [[2026-08-03_radar_bytedancedeer-flow|bytedance/deer-flow]] · [link](https://github.com/bytedance/deer-flow)

## Liên quan
- [[Radar — Hạ tầng & Điều phối AI Agent]]