---
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Tập dữ liệu gồm 100 nghìn câu hỏi phức tạp từ Bing, đòi hỏi cơ chế phân rã truy vấn và lập chỉ mục chặt chẽ."
aliases: ["ResearchyQuestions"]
---

# ResearchyQuestions Dataset

Tập dữ liệu đánh giá gồm các câu hỏi phức tạp từ Bing mang tính phi sự kiện và đa góc nhìn, đòi hỏi cơ chế phân rã truy vấn và lập chỉ mục chặt chẽ.

## Đặc điểm và Quy mô Dữ liệu

ResearchyQuestions Dataset là một tập hợp gồm 100 nghìn câu hỏi phức tạp lấy từ công cụ tìm kiếm Bing. Các câu hỏi này có đặc điểm là phi sự kiện (non-factoid), mang tính đa phương diện (multi-perspective) và đòi hỏi phải thực hiện phân rã truy vấn ([[Query Decomposition (RAG)]]) trước khi tiến hành truy hồi thông tin. 

Phiên bản ResearchyQuestions cuối cùng được sử dụng cho các mục đích đánh giá thực nghiệm chính thức bao gồm 140 instances (trường hợp kiểm thử) đã được chuẩn hóa.

## Hiệu năng Đánh giá

Khi áp dụng các chiến lược truy hồi dựa trên học tập băng-địt (như đã nêu trong [[Bandit Learning and Sub-Query Decomposition for Retrieval]]), cả hai chính sách chỉ khai thác (exploitation-only) và chỉ khám phá (exploration-only) đều đạt mức độ chính xác (precision) là $0.14$ trên tập ResearchyQuestions Dataset. Không gian siêu tham số của phương pháp tiếp cận [[Học tăng cường]] top-$k = 5$ trên tập dữ liệu này cũng được tối ưu hóa thông qua các thuật toán tối ưu hóa Bayes để tìm ra cấu hình tốt nhất cho các mục tiêu đánh giá.

## Liên quan
- [[OpenHermes-2.5 Dataset và Cấu trúc Dữ liệu Tổng quan]]
- [[MuSiQue (Benchmark)]]
- [[ImageNet Benchmark and Datasets]]