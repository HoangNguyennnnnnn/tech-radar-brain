---
source_count: 1
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Hướng dẫn kỹ thuật chi tiết về cách sử dụng LLM để xây dựng hệ thống tri thức cá nhân dựa trên phương pháp của Andrej Karpathy."
aliases: ["LLM Wiki Pattern Guide", "Karpathy Wiki Construction"]
---

# Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy

Hướng dẫn chi tiết do Dylan Boudro biên soạn dựa trên bài đăng viral của Andrej Karpathy vào tháng 4 năm 2026 về việc sử dụng LLM để xây dựng [[Personal Knowledge Management|hệ thống tri thức cá nhân]].

## Bối cảnh và Tác động
Vào tháng 4 năm 2026, Andrej Karpathy đã đăng bài trên X về việc tận dụng các [[Large Language Model|LLM]] để xây dựng [[Knowledge base|cơ sở tri thức]] cá nhân. Bài đăng này nhanh chóng đạt hiện tượng mạng với hơn 16 triệu lượt xem, tiếp theo là một GitHub Gist thu hút hơn 5.000 sao chỉ trong vài ngày. Theo quan sát thực tế từ Karpathy's wiki, một [[Wiki Index|wiki]] tập trung vào một chủ đề nghiên cứu đơn lẻ có thể phát triển quy mô lên tới khoảng 100 bài viết và 400.000 từ. Hướng dẫn xây dựng hệ thống này do Dylan Boudro chấp bút nhằm cụ thể hóa các bước triển khai kỹ thuật cho cộng đồng.

## Cấu trúc Thư mục và Các Thành phần Cốt lõi
[[LLM Wiki Pattern by Andrej Karpathy]] định nghĩa một cấu trúc thư mục rõ ràng và cố định nhằm tối ưu hóa khả năng tự động hóa của Claude:
- `raw/`: Thư mục chứa các tài liệu nguồn không thể thay đổi (immutable source documents), tuyệt đối không được chỉnh sửa trực tiếp.
- `wiki/`: Thư mục lưu trữ các trang markdown do [[Large Language Model|LLM]] tự động tạo lập và duy trì.
- [[Index (wiki-index.md)|`wiki/index.md`]]: Đóng vai trò là danh mục nội dung chính, bắt buộc phải được cập nhật sau mỗi thao tác (operation).
- [[Log vận hành (wiki-log.md)|`wiki/log.md`]]: Nhật ký vận hành chỉ ghi nối tiếp (append-only operation log).
- `outputs/`: Thư mục chứa các báo cáo được sinh ra, bài thuyết trình, và kết quả kiểm tra lỗi (`lint`).

Người dùng có thể sử dụng [[Obsidian]] làm giao diện hiển thị và điều hướng [[LLM Wiki]] bằng cách mở trực tiếp thư mục `wiki/` dưới dạng một [[VaultFS|vault]].

## Ngưỡng Vận hành và So sánh với RAG
Mô hình [[LLM Wiki]] tự định vị như một giải pháp thay thế có trạng thái (stateful) và đơn giản hơn so với [[Retrieval Augmented Generation|RAG]] truyền thống khi áp dụng cho quy mô cá nhân hoặc nhóm nhỏ. 

| Đặc điểm / Thành phần | [[LLM Wiki]] (Cơ bản) | Hệ thống [[Retrieval Augmented Generation|RAG]] |
| :--- | :--- | :--- |
| **Trạng thái lưu trữ** | Có trạng thái (Stateful markdown files) | Không có trạng thái / Truy xuất động |
| **Quy mô tối ưu (Sweet spot)** | Dưới khoảng 100 - 200 tài liệu nguồn | Phù hợp với cơ sở dữ liệu lớn (hàng triệu doc) |
| **Công cụ tìm kiếm kết hợp** | [[QMD]] ([[Thuật toán — BM25|BM25]] + vector search + LLM re-ranking) | [[Vector Database]] truyền thống |

Minimum Viable Stack (Ngăn xếp tối thiểu khả thi) để vận hành bao gồm: Claude (hoặc bất kỳ [[AI Agent|LLM agent]] nào khác) kết hợp cùng cấu trúc thư mục tiêu chuẩn bao gồm `raw/`, `wiki/`, và file lược đồ Claude.

## Liên quan
- [[Công cụ và Thực thi LLM Wiki]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki Pattern by Andrej Karpathy]]