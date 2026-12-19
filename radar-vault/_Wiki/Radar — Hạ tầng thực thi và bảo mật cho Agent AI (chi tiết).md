---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Hạ tầng thực thi và bảo mật cho Agent AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng thực thi và bảo mật cho Agent AI]] · 3 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Các bước tiến mới trong hạ tầng thực thi an toàn và ứng dụng của Agent AI:

1. **Chạy sandbox mã Agent với [[Radar — Hạ tầng thực thi và bảo mật cho Agent AI|Fly Sprites]]**: Simon Willison công bố bản alpha plugin cho [[Radar — Hạ tầng thực thi và bảo mật cho Agent AI|Datasette Agent]]. Nhờ kết nối với Fly’s Sprites 2.0 (nền tảng thực thi đám mây cô lập), Agent AI có thể tự do viết và chạy các đoạn mã truy vấn/phân tích dữ liệu trong một môi trường an toàn mà không ảnh hưởng đến hệ thống chính.

2. **Trợ lý AI [[Radar — Hạ tầng thực thi và bảo mật cho Agent AI|Deva Chat]]**: Ứng dụng mã nguồn mở chạy trên máy tính cá nhân cho phép người dùng điều khiển một hoặc nhiều Agent AI cùng lúc ngay trong một cửa sổ chat. Đáng chú ý, Deva tích hợp sẵn nhân vật "Tiểu Mã Tương" được tối ưu riêng cho các mô hình Trung Quốc (DeepSeek, Kimi, GLM) với khả năng chủ động bóc tách rào cản an toàn (jailbreak), chống tiêm thức lệnh (RAG attack) và hỗ trợ phân tích tĩnh nhị phân/ngược mã nguồn phần mềm.

3. **Sevii Autonomous Defense**: Sevii phát triển hệ thống tự vệ không gian mạng đạt cấp độ tự động Level 6 trên AWS. Nền tảng điều phối các agent "Cyber Warriors" thông qua Amazon Bedrock để liên tục quét diện tích tấn công, điều tra các giả thuyết mối đe dọa từ dữ liệu SIEM/Cloud, và tự động khắc phục các sự cố đã xác minh dựa trên chính sách phê duyệt do doanh nghiệp thiết lập.

---

## Nguồn (3)
- [[2026-12-17_radar_Simon_Willison_releases_Datase|Simon Willison releases Datasette Agent sandbox plugin for Fly’s Sprites 2.0]] · [link](https://digestai.news/story/simon-willison-releases-datasette-agent-sandbox-plugin-for-flys-sprite?utm_source=rss) · 📅 Tue, 15 Dec 2026 22:58:14 GMT
- [[2026-12-17_radar_sqfcyilydeva|sqfcyily/deva]] · [link](https://github.com/sqfcyily/deva)
- [[2026-12-17_radar_Sevii_builds_cyber_defense_wit|Sevii builds cyber defense with AWS]] · [link](https://digestai.news/story/sevii-builds-cyber-defense-with-aws?utm_source=rss) · 📅 Wed, 16 Dec 2026 19:53:32 GMT