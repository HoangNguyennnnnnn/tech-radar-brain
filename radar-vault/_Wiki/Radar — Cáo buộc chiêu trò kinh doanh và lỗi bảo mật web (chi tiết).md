---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-21
---

# Cáo buộc chiêu trò kinh doanh và lỗi bảo mật web — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cáo buộc chiêu trò kinh doanh và lỗi bảo mật web]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Trên cộng đồng Hacker News, một người dùng đã tố cáo chiêu trò gian lận thương mại của LinkedIn. Sau khi nhận được nhiều thông báo có người gửi "yêu cầu dịch vụ" (Service Request) và được yêu cầu nâng cấp tài khoản Premium để xem chi tiết, người này đã thanh toán gói cước. Tuy nhiên, ngay sau khi trả tiền, toàn bộ danh sách yêu cầu dịch vụ trong hộp thư biến mất không dấu vết. Người dùng này khẳng định đây không phải lỗi hệ thống mà là một chiến thuật bán hàng của LinkedIn nhằm ép người dùng trả tiền cho các gói dịch vụ đắt đỏ nhất.

Trong khi đó, hệ thống bảo mật Cloudflare tiếp tục gây ra nhiều tranh cãi khi tự động chặn hoặc trả về mã lỗi khó hiểu đối với những người dùng cố gắng cấu hình trình duyệt để từ chối các kỹ thuật thu thập dấu vết ([[Radar — Cáo buộc chiêu trò kinh doanh và lỗi bảo mật web|fingerprinting]]), khiến trải nghiệm web của nhóm người dùng bảo mật bị ảnh hưởng nặng nề.

---

## Nguồn (2)
- [[2026-12-20_radar_Tell_HN_LinkedIn_is_resorting_|Tell HN: LinkedIn is resorting to fraud to sell premium]] · [link](https://news.ycombinator.com/item?id=50968901) · 📅 Sat, 19 Dec 2026 19:18:21 +0000
- [[2026-12-21_radar_Cloudflare_blocks_users_who_tr|Cloudflare blocks users who try to avoid being fingerprinted]] · [link](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) · 📅 Sun, 20 Dec 2026 11:13:15 +0000