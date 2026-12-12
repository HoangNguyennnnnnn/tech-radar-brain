---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Cloudflare tự động chia sẻ thông tin trang web cho AI Crawler — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cloudflare tự động chia sẻ thông tin trang web cho AI Crawler]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Cloudflare thông báo từ ngày 15/01/2027, tính năng "[[Radar — Cloudflare tự động chia sẻ thông tin trang web cho AI Crawler|Share site and page insights]]" sẽ được bật mặc định cho toàn bộ các trang web trên hệ thống. Tính năng này chia sẻ dữ liệu thuộc tính cấp trang và cấp tên miền (như URL không chứa chuỗi truy vấn, số lượng request, mã trạng thái HTTP, hash nội dung, số lượng từ...) cho các dịch vụ AI và tìm kiếm tham gia chương trình. 

Nội dung chi tiết của trang và định danh người truy cập sẽ không bị chia sẻ. Thử nghiệm thử nghiệm trước đó với OpenAI trên 1% lưu lượng mạng lưới đã giúp AI tìm thấy hàng trăm triệu trang chưa từng được chỉ mục. Quản trị viên muốn từ chối tham gia cần truy cập `Agent Readiness > Overview` trên Cloudflare Dashboard để tắt trước mốc thời gian trên. Lưu ý rằng khi bật, trình xác thực sẽ không tuân thủ các dòng disallow chứa ký tự đại diện trong `robots.txt`.

---

## Nguồn (1)
- [[2026-12-12_radar_Cloudflare_extends_page_insigh|Cloudflare extends page insights sharing to all sites by default on Jan 15 2027]] · [link](https://digestai.news/story/cloudflare-extends-page-insights-sharing-to-all-sites-by-default-on-ja?utm_source=rss) · 📅 Thu, 10 Dec 2026 16:00:01 GMT