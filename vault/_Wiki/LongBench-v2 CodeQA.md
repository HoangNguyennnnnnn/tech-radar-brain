---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Đánh giá hiểu mã nguồn LongBench-v2", "Codebase Question Answering Benchmark"]
summary: "LongBench-v2 CodeQA là bài toán trắc nghiệm đánh giá khả năng hiểu codebase và suy luận phức tạp của LLM trên số lượng tệp cố định."
---

# LongBench-v2 CodeQA

Bài toán trắc nghiệm đánh giá khả năng hiểu và suy luận trên kho lưu trữ mã nguồn (codebase) với số lượng tệp cố định.

## Đặc điểm kỹ thuật
**LongBench-v2 CodeQA** là một bài toán trắc nghiệm (multiple-choice) được thiết kế để đánh giá khả năng hiểu kho lưu trữ mã nguồn (codebase understanding) của các [[Large Language Model]]. Điểm đặc trưng của nhiệm vụ này là yêu cầu mô hình phải thực hiện các quy trình suy luận phức tạp trên một số lượng tệp cố định (fixed number of files) trong cùng một codebase. 

Việc giải quyết thành công LongBench-v2 CodeQA đòi hỏi sự phối hợp giữa khả năng truy xuất thông tin ([[Information retrieval]]) và khả năng duy trì tính nhất quán của dữ liệu trong [[KV Cache]] khi xử lý khối lượng mã nguồn lớn.

## Vai trò trong hệ sinh thái AI
Trong các nghiên cứu về [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]], bài toán này đóng vai trò là thước đo quan trọng để kiểm tra giới hạn suy luận của mô hình đối với dữ liệu cấu trúc. Khác với các benchmark văn bản thông thường như [[2WikiMultiHopQA (Benchmark)]], LongBench-v2 CodeQA tập trung vào các mối quan hệ logic và sự phụ thuộc giữa các module trong lập trình. 

Các hệ thống [[AI Agent]] hiện đại, ví dụ như [[Claude Code]] hoặc các mô hình chuyên biệt như [[Qwen3-Coder]], thường sử dụng benchmark này để chứng minh năng lực hiểu hệ thống mã nguồn toàn diện thay vì chỉ đọc hiểu các đoạn code đơn lẻ. Nhiệm vụ này cũng đặt ra thách thức cho các kỹ thuật nén ngữ cảnh ([[Context Compression SOTA Methods]]) khi phải giữ lại các chi tiết quan trọng phục vụ cho việc suy luận chính xác qua nhiều tệp tin.

## Liên quan
- [[HotpotQA (Benchmark)]]
- [[LongCoT-mini]]
- [[LongBench (Benchmark)]]
- [[OOLONG]]