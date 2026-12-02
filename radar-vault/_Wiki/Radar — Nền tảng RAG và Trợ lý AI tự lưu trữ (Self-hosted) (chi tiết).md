---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-18
---

# Nền tảng RAG và Trợ lý AI tự lưu trữ (Self-hosted) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng RAG và Trợ lý AI tự lưu trữ (Self-hosted)]] · 4 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

Xu hướng tự lưu trữ ([[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|self-hosting]]) các trợ lý [[Enterprise AI|AI doanh nghiệp]] và cá nhân đang phát triển mạnh mẽ nhằm đảm bảo quyền riêng tư dữ liệu và khả năng tùy biến cao:
- **Onyx**: Nền tảng ứng dụng cho LLM hỗ trợ các tính năng nâng cao như Agentic RAG (tìm kiếm và trả lời chất lượng cao dựa trên chỉ mục lai và [[AI Agent]]), Deep Research (quy trình nghiên cứu đa bước dẫn đầu bảng xếp hạng tính đến tháng 2/2026), tạo tài liệu (Artifacts), thực thi mã nguồn trong sandbox và tích hợp MCP.
- **[[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|Tencent]] Cloud [[Radar — Nền tảng RAG và Trợ lý AI tự lưu trữ (Self-hosted)|Octop]]**: Trợ lý AI tự lưu trữ chạy hoàn toàn trên máy cục bộ của người dùng. [[Radar — Nền tảng RAG và Trợ lý AI tự lưu trữ (Self-hosted)|Octop]] hỗ trợ kiến trúc đa agent, phân quyền cô lập người dùng bằng JWT, tích hợp 16 mẫu tính cách MBTI cho agent, và kết nối với hệ sinh thái Tencent (Docs, Weibo, News) cũng như cổng MCP.
- **Tencent WeKnora**: Khung tri thức mã nguồn mở tập trung vào việc hiểu tài liệu doanh nghiệp. WeKnora cung cấp ba khả năng cốt lõi: Hỏi đáp nhanh dựa trên RAG, ReAct Agent tự động điều phối truy xuất và công cụ MCP trong sandbox Docker/E2B, và chế độ Wiki tự động chắt lọc tài liệu thô thành cơ sở tri thức markdown liên kết chặt chẽ kèm đồ thị tri thức tương tác.
- **LibreChat v0.8.8-rc3**: Bản cập nhật của bản sao ChatGPT nâng cao này bổ sung Agent Management API cho phép tạo, khám phá và quản lý file/kỹ năng của Agent. Tính năng không gian làm việc đính kèm (thử nghiệm) cho phép Agent duyệt thư mục, đọc/tìm kiếm file, ghi nhận thay đổi và chạy lệnh Bash với thời gian chờ giới hạn.

---

## Nguồn (4)
- [[2026-09-18_radar_onyx-dot-apponyx|onyx-dot-app/onyx]] · [link](https://github.com/onyx-dot-app/onyx)
- [[2026-09-18_radar_TencentCloudOctop|TencentCloud/Octop]] · [link](https://github.com/TencentCloud/Octop)
- [[2026-09-18_radar_TencentWeKnora|Tencent/WeKnora]] · [link](https://github.com/Tencent/WeKnora)
- [[2026-09-16_radar_danny-avilaLibreChat|danny-avila/LibreChat]] · [link](https://github.com/danny-avila/LibreChat)