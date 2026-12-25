---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-23
---

# Anthropic thử nghiệm tính năng Resumable Messages trên Claude API — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Anthropic thử nghiệm tính năng Resumable Messages trên Claude API]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Anthropic vừa bổ sung tính năng [[Radar — Anthropic thử nghiệm tính năng Resumable Messages trên Claude API|Resumable Messages]] thử nghiệm dành cho các nhà phát triển sử dụng [[Radar — Anthropic thử nghiệm tính năng Resumable Messages trên Claude API|Claude API]]. Nhờ tính năng này, khi một phản hồi của Claude bị ngắt giữa chừng do chạm giới hạn maxtokens hoặc sự cố timeout, hệ thống sẽ cấp một đoạn mã resumption token có giá trị trong 24 giờ. Lập trình viên có thể dùng mã này để yêu cầu AI viết tiếp thay vì phải chạy lại từ đầu toàn bộ câu lệnh.

Tuy nhiên, Anthropic áp dụng quy tắc tính phí tích lũy: phiên gọi nối lại vẫn bị tính tiền, và toàn bộ phần văn bản đầu ra đã xuất ở lượt trước sẽ bị quy đổi thành dữ liệu đầu vào (input) cho lượt tiếp theo. Hiện tại, tính năng chỉ hỗ trợ qua thẻ header beta trên các dòng mô hình Claude Opus 4.8, Claude 5 và chưa được tích hợp sẵn dưới dạng trường dữ liệu chuẩn trên các bộ SDK chính thức.

---

## Nguồn (1)
- [[2026-12-23_radar_Anthropic_launches_Resumable_M|Anthropic launches Resumable Messages beta for long API responses]] · [link](https://digestai.news/story/anthropic-launches-resumable-messages-beta-for-long-api-responses?utm_source=rss) · 📅 Tue, 22 Dec 2026 18:22:05 GMT