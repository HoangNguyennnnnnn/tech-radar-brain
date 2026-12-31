---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Safety Degradation
- Prompt Injection
- Source Auditing
- Bias
updated: '2026-12-31'
status: draft
source_count: 2
---

# Vấn đề và Rủi ro trong AI

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-12-25

## Vấn đề

- Sự suy giảm an toàn (safety degradation) trong quá trình tinh chỉnh (fine-tuning) mô hình, ngay cả khi dữ liệu đầu vào trông có vẻ lành tính. · 🗓 2026-12-25
- Khó khăn trong việc kiểm chứng các mối quan hệ thương mại hoặc thiên kiến ẩn giấu giữa các nguồn tin trong kết quả tìm kiếm AI. · 🗓 2026-12-25
- Rủi ro từ các cuộc tấn công tiêm nhiễm (prompt injection) ẩn trong nội dung thông thường mà tác nhân AI tiếp cận. · 🗓 2026-12-25

## Điểm chính

- Cần các phương pháp gán nhãn gradient (như SimpleLoRIF) để phát hiện dữ liệu gây hại trong tập huấn luyện.
- Đề xuất khung "tuple" để kiểm toán nguồn tin, giúp minh bạch hóa các mối quan hệ giữa nhà xuất bản và nội dung do AI tạo ra.

## Nguồn (2)
- [[2026-12-25_radar_Follow_the_Gradient_Tracing_Sa|Follow the Gradient: Tracing Safety Degradation Back to Training Data]] · [link](https://arxiv.org/abs/2610.37481) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Google_researchers_propose_tup|Google researchers propose tuple framework to audit AI search sources]] · [link](https://digestai.news/story/google-researchers-propose-tuple-framework-to-audit-ai-search-sources?utm_source=rss) · 📅 Thu, 24 Dec 2026 20:21:41 GMT

## Liên quan
- [[Radar — Đánh giá, Kiểm thử và Độ tin cậy của AI]]
- [[Radar — Đánh giá, Kiểm soát và An toàn AI]]
- [[Radar — Bảo mật và Quản trị AI]]
- [[Radar — Bảo mật và Kiểm soát AI Agent]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Kiểm chứng, Bảo mật và Quản trị AI]]
- [[Radar — Đánh giá, An toàn và Kiểm soát mô hình (chi tiết)]]