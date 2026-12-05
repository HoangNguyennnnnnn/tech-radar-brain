---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Hermes-3-70B
- Nous Hermes 3 70B
summary: "Biến thể mô hình ngôn ngữ lớn thuộc dòng Hermes 3, tối ưu cho các tác vụ suy luận và hệ thống AI Agent."
---

# Hermes 3 70B

**Hermes 3 70B** là một biến thể [[Large Language Model|mô hình ngôn ngữ lớn]] thuộc dòng [[Hermes 3 (LLM)]], được tối ưu hóa thông qua quy trình huấn luyện chuyên biệt trên hạ tầng GPU để đạt hiệu suất cao trong các tác vụ suy luận.

## Tổng quan về Mô hình
Hermes 3 70B đóng vai trò là một cột mốc quan trọng trong hệ sinh thái [[AI Hermes (Nous Research)]], kế thừa các kỹ thuật tiên tiến từ [[Huấn luyện và Quy trình Đào tạo Hermes 3]]. Mô hình này được thiết kế để cung cấp khả năng xử lý mạnh mẽ cho các hệ thống [[AI Agent]], hỗ trợ tốt các tính năng như [[Hermes Function Calling]] và các kiến trúc [[Agentic RAG]] phức tạp.

## Thông số Kỹ thuật và Huấn luyện
Trong quá trình phát triển, Hermes 3 70B được thực thi với các thông số kỹ thuật nghiêm ngặt nhằm đảm bảo tính ổn định và khả năng hội tụ tối ưu. Cấu hình huấn luyện chi tiết bao gồm:

* **Hạ tầng phần cứng**: Sử dụng 48 GPU.
* **Kích thước lô (Batch size)**: 48.
* **Thời gian huấn luyện**: Tổng cộng 648 GPU hours.
* **Số lượng Epoch**: Được xác định là 3.

Tỷ lệ học tập (learning rate) của mô hình được thiết lập ở mức:
\[
LR = 7 \times 10^{-6}
\]

## So sánh các Biến thể trong Hệ sinh thái
Dưới đây là bảng so sánh các thông số huấn luyện đặc thù của Hermes 3 70B so với các định hướng cấu hình trong dòng [[Hermes 3 (LLM)]], bao gồm cả [[Hermes 3 8B]] và [[Hermes 3 405B]]:

| Thông số | Giá trị tại biến thể Hermes 3 70B | Ghi chú |
| :--- | :--- | :--- |
| Số lượng GPU | 48 | Tối ưu cho quy mô 70B |
| Batch size | 48 | Duy trì tính ổn định |
| Learning rate | $7 \times 10^{-6}$ | Tốc độ học tập tinh chỉnh |
| Thời gian huấn luyện | 648 GPU hours | Hiệu suất sử dụng tài nguyên |
| Số lượng Epoch | 3 | Chu kỳ tối ưu hóa |

Các kết quả thực nghiệm và dữ liệu chi tiết hơn về mô hình có thể được tham chiếu tại [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]. Việc lựa chọn cấu hình này giúp mô hình đạt được sự cân bằng giữa khả năng hiểu ngữ cảnh sâu và tốc độ phản hồi trong các ứng dụng thực tế.

## Liên quan
- [[OpenHermes (Dataset)]]
- [[Hermes Agent]]