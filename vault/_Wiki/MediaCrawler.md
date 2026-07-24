---
aliases:
- MediaCrawler
- NanmiCoder/MediaCrawler
source_count: 2
sources:
- 00_Inbox\2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论.md
- '[[2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论|2026-06-25 GitHub - NanmiCoderMediaCrawler
  小红书笔记 评论]]'
status: draft
tags:
- type/note
type: note
updated: '2026-07-24'
---

# MediaCrawler

**MediaCrawler** là công cụ crawler mã nguồn mở (bởi NanmiCoder) dùng để thu thập bài viết, bình luận từ các nền tảng mạng xã hội Trung Quốc như 小红书 (Xiaohongshu), Douyin, Weibo, Bilibili, Kuaishou.

> Nguồn: `00_Inbox/2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论.md`

## Tính năng
- Hỗ trợ nhiều nền tảng: 小红书, 抖音, 微博, B站, 快手
- Thu thập bài viết, bình luận, thông tin người dùng
- Hỗ trợ login bằng QR code hoặc cookie
- Lưu trữ vào CSV/JSON/database

## Xem thêm
- [[Tool — Capture (nạp nguồn)]]

## Liên quan
- [[MediaCrawler (NanmiCoder)]]


- **Type**: Tool / Open Source Repository
- **Aliases**: [[MediaCrawler (NanmiCoder)]], NanmiCoder MediaCrawler
- **Summary**: Công cụ mã nguồn mở viết bằng Python (100.0%) dùng để cào dữ liệu và bình luận từ các nền tảng mạng xã hội lớn.

MediaCrawler là một dự án mã nguồn mở phổ biến (được viết hoàn toàn bằng Python, chiếm 100.0%) chuyên phục vụ việc cào dữ liệu từ các mạng xã hội. Kho lưu trữ của MediaCrawler ghi nhận 52.4k stars trên GitHub, 223 watchers, 10.9k forks và tổng cộng 776 commits trong lịch sử repository.

Về mặt tính năng nền tảng, MediaCrawler hỗ trợ cào dữ liệu cho nhiều nền tảng lớn bao gồm Xiaohongshu, Douyin, Kuaishou, Bilibili, Weibo, Baidu Tieba và Zhihu. Hệ thống cũng hỗ trợ cào bình luận cho video Douyin, video Kuaishou, video Bilibili, bài đăng Weibo, bài đăng trên Baidu Tieba (bao gồm cả bình luận và phản hồi), cũng như các bài viết hỏi đáp và bình luận trên Zhihu.

MediaCrawler sử dụng framework tự động hóa trình duyệt Playwright để quản lý trạng thái đăng nhập. Về yêu cầu môi trường, dự án yêu cầu Node.js phiên bản 16.0.0 trở lên và trình duyệt Chrome phiên bản 144 trở lên để chạy ở chế độ Chrome DevTools Protocol (CDP). Dịch vụ WebUI của MediaCrawler mặc định chạy trên cổng 8080.

Ngoài ra, hệ thống tích hợp với [[TikHub.io]], nơi cung cấp hơn 900 giao diện dữ liệu (data interfaces) và hơn 40 triệu tập dữ liệu cấu trúc (structured datasets). Dữ liệu sau khi cào có thể được lưu trữ linh hoạt dưới nhiều định dạng khác nhau như CSV, JSON, JSONL, Excel, SQLite và MySQL.


- Type: Software Repository
- Summary: Open-source data crawling tool built primarily in Python for major domestic and foreign platforms.
- Aliases: MediaCrawler repository, [[MediaCrawler (NanmiCoder)]]

MediaCrawler là một kho mã nguồn mở (repository) phổ biến được viết hoàn toàn bằng Python (100.0% Python language). Kho mã này hiện có 52.4k stars, 223 watchers và 10.9k forks trên GitHub, bên cạnh lịch sử phát triển với 776 commits nhưng không có bản phát hành chính thức nào được công bố (no published releases).

Để vận hành hệ thống này, dự án yêu cầu Node.js phiên bản 16.0.0 trở lên, trong khi các phụ thuộc trong tệp `requirements.txt` dựa trên nền tảng Python phiên bản 3.11. Đối với cấu hình chế độ CDP (Chrome DevTools Protocol), trình duyệt [[Chrome browser]] phiên bản 144 trở lên được khuyến nghị sử dụng. Dịch vụ WebUI API service mặc định chạy trên cổng 8080. Ngoài ra, hệ thống tích hợp dịch vụ bên ngoài như [[TikHub.io]], cung cấp hơn 900 giao diện dữ liệu độ ổn định cao bao gồm hơn 14 nền tảng chủ lực trong và ngoài nước.