---
type: note
source_count: 2
sources: ["2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论"]
status: review
tags:
- type/note
updated: '2026-09-19'
aliases:
- MediaCrawler
- NanmiCoder/MediaCrawler
summary: "MediaCrawler (NanmiCoder) là dự án mã nguồn mở bằng Python chuyên thu thập dữ liệu từ mạng xã hội và thương mại điện tử với cộng đồng lớn."
---

# MediaCrawler (NanmiCoder)

MediaCrawler (NanmiCoder) (tác giả MediaCrawler (NanmiCoder)) là một dự án mã nguồn mở chuyên thu thập dữ liệu mạng xã hội và thương mại điện tử với độ phổ biến cao trên GitHub.

## Thông số Kho lưu trữ và Mã nguồn GitHub
Kho lưu trữ chính thức của MediaCrawler (NanmiCoder) ghi nhận các số liệu ấn tượng từ cộng đồng lập trình viên:
- Sở hữu **52.4k stars** và **10.9k forks** trên GitHub.
- Có tổng cộng **776 commits** trong lịch sử phát triển.
- Ghi nhận **223 watchers** theo dõi dự án.
- Về cấu trúc ngôn ngữ lập trình, kho lưu trữ được viết hoàn toàn bằng **100.0% Python**.
- Hiện tại, dự án **không có published releases** chính thức nào trên trang phân phối.

| Chỉ số GitHub | Giá trị thống kê |
| :--- | :--- |
| **Stars** | 52.4k |
| **Forks** | 10.9k |
| **Commits** | 776 |
| **Watchers** | 223 |
| **Ngôn ngữ chính** | Python (100.0%) |

## Môi trường Thực thi và Cấu hình Kỹ thuật
Để vận hành MediaCrawler (NanmiCoder) một cách ổn định, hệ thống yêu cầu các thành phần phần mềm và cấu hình môi trường chuẩn xác:
- Thư viện phụ thuộc trong tệp `requirements.txt` được xây dựng và tương thích dựa trên phiên bản **Python 3.11**.
- Đối với môi trường thực thi phụ trợ, dự án yêu cầu **Node.js** phiên bản **16.0.0** hoặc cao hơn.
- Trong trường hợp sử dụng chế độ Chrome browser CDP (Chrome DevTools Protocol) mode configuration, khuyến nghị sử dụng trình duyệt **Chrome browser** phiên bản **144** hoặc cao hơn.
- Dịch vụ WebUI API mặc định chạy trên cổng **port 8080**.

## Tích hợp Dịch vụ Bên ngoài
MediaCrawler (NanmiCoder) hỗ trợ mở rộng khả năng thu thập thông tin thông através các nền tảng dịch vụ bên thứ ba như [[TikHub.io]]. Cụ thể, [[TikHub.io]] cung cấp hơn **900** giao diện dữ liệu có độ ổn định cao, bao phủ trên **14** nền tảng chủ lực cả trong nước lẫn quốc tế. Hệ sinh thái này có thể được kết nối với các công cụ như MediaCrawler (NanmiCoder) hoặc khai thác trong các hệ thống [[Enterprise AI]] và [[Knowledge base]] cá nhân nhằm phục vụ mục đích phân tích dữ liệu lớn.

## Liên quan
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[Git Version Control for Wikis]]
- [[ussumantllm-wiki-compiler-github-repository]]

## Cập nhật [2026-09-19]

**MediaCrawler** là công cụ crawler mã nguồn mở (bởi NanmiCoder) dùng để thu thập bài viết, bình luận từ các nền tảng mạng xã hội Trung Quốc như 小红书 (Xiaohongshu), Douyin, Weibo, Bilibili, Kuaishou.

> Nguồn: `00_Inbox/2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论.md`

## Tính năng
- Hỗ trợ nhiều nền tảng: 小红书, 抖音, 微博, B站, 快手
- Thu thập bài viết, bình luận, thông tin người dùng
- Hỗ trợ login bằng QR code hoặc cookie
- Lưu trữ vào CSV/JSON/database

## Xem thêm
- [[Tool — Capture (nạp nguồn)]]

Về mặt tính năng nền tảng, MediaCrawler hỗ trợ cào dữ liệu cho nhiều nền tảng lớn bao gồm Xiaohongshu, Douyin, Kuaishou, Bilibili, Weibo, Baidu Tieba và Zhihu. Hệ thống cũng hỗ trợ cào bình luận cho video Douyin, video Kuaishou, video Bilibili, bài đăng Weibo, bài đăng trên Baidu Tieba (bao gồm cả bình luận và phản hồi), cũng như các bài viết hỏi đáp và bình luận trên Zhihu.

MediaCrawler sử dụng framework tự động hóa trình duyệt Playwright để quản lý trạng thái đăng nhập. Về yêu cầu môi trường, dự án yêu cầu Node.js phiên bản 16.0.0 trở lên và trình duyệt Chrome phiên bản 144 trở lên để chạy ở chế độ Chrome DevTools Protocol (CDP). Dịch vụ WebUI của MediaCrawler mặc định chạy trên cổng 8080.

Ngoài ra, hệ thống tích hợp với [[TikHub.io]], nơi cung cấp hơn 900 giao diện dữ liệu (data interfaces) và hơn 40 triệu tập dữ liệu cấu trúc (structured datasets). Dữ liệu sau khi cào có thể được lưu trữ linh hoạt dưới nhiều định dạng khác nhau như CSV, JSON, JSONL, Excel, SQLite và MySQL.

Open-source data crawling tool built primarily in Python for major domestic and foreign platforms.

Để vận hành hệ thống này, dự án yêu cầu Node.js phiên bản 16.0.0 trở lên, trong khi các phụ thuộc trong tệp `requirements.txt` dựa trên nền tảng Python phiên bản 3.11. Đối với cấu hình chế độ CDP (Chrome DevTools Protocol), trình duyệt Chrome browser phiên bản 144 trở lên được khuyến nghị sử dụng. Dịch vụ WebUI API service mặc định chạy trên cổng 8080. Ngoài ra, hệ thống tích hợp dịch vụ bên ngoài như [[TikHub.io]], cung cấp hơn 900 giao diện dữ liệu độ ổn định cao bao gồm hơn 14 nền tảng chủ lực trong và ngoài nước.