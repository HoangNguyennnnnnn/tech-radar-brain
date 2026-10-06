---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-06
---

# Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp]] · 2 nguồn · 🗓 2026-08-06

## Tổng hợp đầy đủ

- **[[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|Uber]] [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|ADR]] ([[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]] Detection and Response):** Hệ thống bảo mật doanh nghiệp được thiết kế để bảo vệ các [[AI Agent]] tương tác với nhân viên (như Cursor, Claude Code, Codex) và khách hàng. ADR hoạt động qua 4 khả năng: Giám sát hoạt động (ghi nhận ý định, việc sử dụng công cụ trên macOS, Linux, Windows), Đánh giá phòng thủ, Phát hiện đe dọa (kiến trúc hai tầng kết hợp sàng lọc nhanh và lập luận sâu), và Ngăn chặn hành vi không an toàn. Nghiên cứu này đã được chấp nhận tại hội nghị MLSys 2026.
- **$\tau$-Bench ($\tau^3$-bench):** Bộ công cụ đánh giá chuẩn ([[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]]) cho sự tương tác giữa Công cụ - Agent - Người dùng trong các lĩnh vực thực tế. Phiên bản v1.0.1 (Tháng 7/2026) đã cập nhật sửa lỗi cho các tác vụ liên quan đến kiến thức ngân hàng, đồng thời hỗ trợ đánh giá giọng nói song công trực tiếp (Voice Full-Duplex) với các nhà cung cấp thời gian thực như OpenAI, Gemini, xAI.

---

## Nguồn (2)
- [[2026-08-06_radar_sierra-researchtau2-bench|sierra-research/tau2-bench]] · [link](https://github.com/sierra-research/tau2-bench)
- [[2026-08-06_radar_uberADR|uber/ADR]] · [link](https://github.com/uber/ADR)