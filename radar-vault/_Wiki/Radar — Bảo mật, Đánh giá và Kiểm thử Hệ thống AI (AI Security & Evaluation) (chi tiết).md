---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-10-11'
---

# Bảo mật, Đánh giá và Kiểm thử Hệ thống AI (AI Security & Evaluation) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật, Đánh giá và Kiểm thử Hệ thống AI (AI Security & Evaluation)]] · 4 nguồn · 🗓 2026-08-08

## Tổng hợp đầy đủ

- **Promptfoo**: Công cụ dòng lệnh và thư viện dùng để đánh giá hiệu năng, red teaming và quét lỗ hổng bảo mật cho các ứng dụng LLM. Promptfoo hỗ trợ so sánh trực quan giữa các mô hình lớn (GPT, Claude, Gemini, DeepSeek) và tích hợp tốt vào quy trình CI/CD. Dự án này hiện đã thuộc sở hữu của OpenAI nhưng cam kết duy trì mã nguồn mở dưới giấy phép [[Radar — Giải pháp toán học cho Giả thuyết Beal bằng mô hình AI của OpenAI|MIT]].
- **ADR ([[Radar — Tiến bộ trong Chẩn đoán, Giám sát và Kiểm soát AI Agent|Agentic AI]] Detection and Response)**: Hệ thống bảo mật cấp doanh nghiệp do Uber phát triển nhằm bảo vệ các [[AI Agent]] nội bộ (như Cursor, Claude Code) và các agent hỗ trợ khách hàng. ADR cung cấp 4 khả năng: Giám sát hoạt động ([[Radar — Hệ thống Giám sát, Quan sát và Phân tích Dữ liệu|observability]]), Đánh giá phòng thủ (ADR-Bench với hơn 300 tác vụ và 133 MCP server), Phát hiện hành vi rủi ro (detection) và Ngăn chặn hành động không an toàn (prevention - chưa mở mã nguồn). Nghiên cứu về ADR đã được chấp nhận tại hội nghị MLSys 2026.
- **Tau-Bench ($\tau$-Bench)**: Bộ [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] đánh giá tương tác giữa Công cụ - Agent - Người dùng trong các lĩnh vực thực tế. Bản cập nhật v1.0.1 (tháng 7/2026) đã sửa đổi các lỗi trong tác vụ `banking_knowledge` (yêu cầu chấm điểm lại các kết quả cũ), đồng thời giới thiệu khả năng đánh giá giọng nói song công thời gian thực (với OpenAI, Gemini, xAI) và cải thiện chất lượng tác vụ trên các lĩnh vực hàng không, bán lẻ.
- **VulnClaw**: Agent kiểm thử xâm nhập (penetration testing) độc lập hoạt động bằng dòng lệnh. Sử dụng chuỗi công cụ MCP và các kỹ năng bảo mật, VulnClaw cho phép người dùng nhập câu lệnh tự nhiên để tự động thực hiện 4 vòng: Thu thập thông tin -> Phát hiện lỗ hổng -> Khai thác lỗ hổng (PoC) -> Tạo báo cáo cấu trúc. Công cụ tích hợp cơ chế chống ảo giác bằng cách đối chiếu nghiêm ngặt kết quả đầu ra của công cụ thực tế trước khi xác nhận thành công.

---

## Nguồn (4)
- [[2026-08-07_radar_promptfoopromptfoo|promptfoo/promptfoo]] · [link](https://github.com/promptfoo/promptfoo)
- [[2026-08-07_radar_Unclecheng-liVulnClaw|Unclecheng-li/VulnClaw]] · [link](https://github.com/Unclecheng-li/VulnClaw)
- [[2026-08-06_radar_uberADR|uber/ADR]] · [link](https://github.com/uber/ADR)
- [[2026-08-06_radar_sierra-researchtau2-bench|sierra-research/tau2-bench]] · [link](https://github.com/sierra-research/tau2-bench)

## Liên quan
- [[Radar — An toàn AI, Red-Teaming và Đánh giá Prompt]]
- [[Radar — An ninh, Kiểm thử và Đánh giá AI]]