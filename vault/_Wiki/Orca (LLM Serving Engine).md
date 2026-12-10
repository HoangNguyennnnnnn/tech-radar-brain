---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Orca Serving Engine", "Orca LLM Serving Engine", "Orca"]
summary: "Orca là hệ thống LLM serving quản lý bộ nhớ đệm KV Cache dựa trên chiến lược dự trữ không gian theo lũy thừa của 2 hoặc tối đa."
---

# Orca (LLM Serving Engine)

Orca là một hệ thống [[LLM Serving]] phục vụ [[Large Language Model|mô hình ngôn ngữ lớn]] với các chiến lược quản lý bộ nhớ đệm [[KV Cache]] dựa trên cơ chế dự trữ không gian theo lũy thừa của 2 hoặc dung lượng tối đa.

## Giới thiệu

Orca là một engine trong lĩnh vực [[LLM Serving]], tập trung vào việc quản lý không gian đệm [[KV Cache]] cho các mô hình Transformer trong quá trình suy luận. Nhằm xử lý sự biến động về độ dài của chuỗi đầu ra, Orca triển khai các chiến lược dự trữ bộ nhớ khác nhau để kiểm soát dung lượng bộ nhớ GPU được cấp phát.

## Các Biến thể Quản lý Bộ nhớ

Hệ thống cung cấp hai phương pháp dự trữ bộ nhớ chính cho các chuỗi dữ liệu trong quá trình xử lý:

- **Orca (Pow2)**: Cơ chế cấp phát dự trữ không gian cho đầu ra tối đa bằng $2\times$ độ dài thực tế của chuỗi. Ví dụ, khi một chuỗi có độ dài thực tế là 25 token, hệ thống sẽ thực hiện dự trữ không gian bộ nhớ tương ứng là 32 token.
- **Orca (Max)**: Cơ chế cấp phát cố định ở mức tối đa, luôn dự trữ không gian lên tới độ dài chuỗi tối đa của mô hình, tương ứng với $2048$ token.

## So sánh Chi tiết các Biến thể

| Biến thể | Quy tắc Cấp phát Bộ nhớ | Số liệu & Ví dụ Kỹ thuật |
| :--- | :--- | :--- |
| **Orca (Pow2)** | Dự trữ dung lượng đầu ra tối đa bằng $2\times$ độ dài thực tế | Độ dài thực: 25 token $\rightarrow$ Dự trữ: 32 token |
| **Orca (Max)** | Luôn dự trữ bộ nhớ đạt mức độ dài chuỗi tối đa | Cấp phát cố định: $2048$ token |

Những chiến lược quản lý không gian đệm này cung cấp nền tảng để so sánh và phát triển các kiến trúc phục vụ thế hệ tiếp theo như [[vLLM]] hay cơ chế phân trang [[PagedAttention]].

## Liên quan
- [[Orca (ADE)]]