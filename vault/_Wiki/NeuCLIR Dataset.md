---
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Tập dữ liệu đa ngôn ngữ quy mô lớn gồm tiếng Trung, Nga và Ba Tư, phục vụ đánh giá các mô hình truy hồi thông tin và phân rã truy vấn."
aliases: ["NeuCLIR"]
---

# NeuCLIR Dataset

Tập dữ liệu đa ngôn ngữ quy mô lớn chứa hàng triệu tài liệu tiếng Trung, Nga và Ba Tư, phục vụ đánh giá các mô hình truy hồi thông tin và phân rã truy vấn nâng cao.

## Tổng quan Cấu trúc Dữ liệu

NeuCLIR Dataset là một tập dữ liệu chuẩn phục vụ nghiên cứu truy hồi và tổng hợp thông tin đa ngôn ngữ. Tập dữ liệu này chứa xấp xỉ 3 triệu tài liệu tiếng Trung, 5 triệu tài liệu tiếng Nga và 2 triệu tài liệu tiếng Persian (Ba Tư). 

Mỗi yêu cầu người dùng (user request) trong NeuCLIR Dataset đi kèm các yêu cầu phức tạp cùng các hạt thông tin (nuggets) gắn liền với các tài liệu đã được gán nhãn (annotated documents). Độ dài trung bình của mỗi yêu cầu người dùng đạt $51.95 \pm 19.46$ từ.

## Ứng dụng trong Truy hồi và Phân rã Truy vấn

Trong các khung làm việc tiên tiến như [[Bandit Learning and Sub-Query Decomposition for Retrieval]], yêu cầu người dùng trên NeuCLIR Dataset được xử lý bằng cách phân rã thành $k = 16$ truy vấn phụ thông qua các lệnh gọi LLM (đặc biệt sử dụng các prompt định nghĩa vấn đề và prompt tìm kiếm thông tin chuyên biệt được minh họa tại các tài liệu trực quan hệ thống). Sau bước phân rã, công cụ tìm kiếm thực hiện truy hồi $n = 10$ tài liệu cho mỗi truy vấn phụ được sinh ra nhằm cung cấp đầu vào chất lượng cao cho các tác vụ tổng hợp và sinh báo cáo ở hạ nguồn.

## Liên quan
- [[Tài liệu Tham khảo Các Nghiên cứu Tạo sinh và Thị giác Máy tính]]
- [[RepLiQA]]
- [[RULER (Benchmark)]]