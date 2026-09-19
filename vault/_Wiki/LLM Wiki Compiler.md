---
aliases:
- LLM Wiki Compiler v2.1
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud|2026-06-20 GitHub - ussumantllm-wiki-compiler
  Claud]]'
status: draft
summary: Công cụ biên dịch tài liệu thô thành wiki chủ đề giúp tiết kiệm 90% chi phí
  ngữ cảnh token, tích hợp hai lớp tài liệu Global và Local.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# LLM Wiki Compiler

Công cụ biên dịch [[Raw sources|tài liệu thô]] thành wiki chủ đề giúp tiết kiệm khoảng 90% chi phí ngữ cảnh ngữ token, tích hợp hai lớp tài liệu Global và Local.

## Phương pháp Biên dịch và Giảm thiểu Ngữ cảnh
LLM Wiki Compiler giảm thiểu chi phí ngữ cảnh khoảng 90% bằng cách chuyển đổi các tệp tri thức thô hoặc mã nguồn thành hệ thống wiki theo chủ đề 2. Thay vì phải đọc từ 13 tệp thô trở lên (~3.200 dòng) cho mỗi phiên làm việc, hệ thống chỉ yêu cầu đọc `INDEX` cùng 2 bài viết chủ đề (~330 dòng) 6. 

Trong một thử nghiệm thực tế với dự án chứa 1.183 tệp markdown (bao gồm tài liệu họp và chiến lược), bộ biên dịch đã nén tổng cộng 880.000 token nguồn. Chi phí cho lần biên dịch đầu tiên khoảng $13.00 khi dùng mô hình Opus và $2.60 khi dùng Sonnet 55, 59. Các bản cập nhật gia tăng hàng ngày với 100.000 token tốn khoảng $1.50 trên Opus và $0.30 trên Sonnet 60.

Hiệu quả nén chi tiết được tổng hợp qua bảng benchmark sau:

| Chỉ số Thử nghiệm | Trước khi dùng Wiki | Sau khi dùng Wiki | Mức độ cải thiện / Giảm thiểu |
| :--- | :--- | :--- | :--- |
| **Ngữ cảnh khởi động phiên (Session startup)** | ~79.000 token (13 tệp) | 8.500 token | Giảm **89%** token 56 |
| **Nghiên cứu theo câu hỏi (Per-question research)** | ~8.000 token (10+ tệp) | 600 token (1 bài viết) | Tối ưu hóa truy vấn đơn lẻ 57 |
| **Tỷ lệ nén dung lượng tệp** | 383 tệp (13 MB) | 13 bài viết (161 KB) | Giảm **84%** dung lượng 7 |
| **Tỷ lệ nén toàn bộ dự án** | 1.183 tệp markdown | 14 bài viết chủ đề | Đạt hệ số nén **84x** 64 |

## Cấu trúc Tài liệu và Hai lớp Quản lý
Hệ thống hỗ trợ hai lớp tài liệu gồm [[Global wiki]] và Local wiki 9. Vị trí mặc định của [[Global wiki]] là thư mục `~/Knowledge` 10. Người dùng có thể thay đổi đường dẫn này bằng cách thiết lập biến môi trường `LLM_WIKI_GLOBAL_DIR` trỏ tới các thư mục như `$HOME/CompanyKnowledge` 11.

Đầu ra của wiki bao gồm các tệp markdown thuần túy sử dụng liên kết hai chiều theo phong cách [[Obsidian]] (`wikilinks`) 46. Trong lần chạy biên dịch đầu tiên, tệp `schema.md` được tự động tạo ra trong thư mục đầu ra nhằm định nghĩa cấu trúc [[Knowledge base|cơ sở tri thức]] 35, 51. Các thành phần `Summary` và `Sources` là bắt buộc trong mảng `article_sections` và không thể bị loại bỏ 54.

## Phân loại Mức độ Phủ sóng và Kiểm soát Thời gian
Hệ thống đánh giá độ tin cậy dựa trên số lượng nguồn trích dẫn:
- **High coverage**: Gắn nhãn khi phần nội dung được hỗ trợ bởi từ 5 nguồn trở lên (ví dụ: bài viết mẫu `auth-service` định danh mức độ phủ sóng cao dựa trên 8 đến 12 nguồn) 15, 18, 39, 62.
- **Medium coverage**: Hỗ trợ từ 2 đến 4 nguồn 40.
- **Low coverage**: Hỗ trợ từ 0 đến 1 nguồn 41.

Đối với các chủ đề nhạy cảm về thời gian, bộ biên dịch sẽ gắn biểu tượng cảnh báo cho các khiếu nại/thông tin cũ hơn 18 tháng 43. Riêng các chủ đề ổn định như phát triển sự nghiệp hoặc cá nhân, ngưỡng thời gian suy giảm được nâng lên 24 hoặc 48 tháng 44.

## Liên quan
- [[Wiki Compiler]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[LCLM (Latent Context Language Models)]]
- [[Obsidian Web Clipper]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Compiler App (ussumant)]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]