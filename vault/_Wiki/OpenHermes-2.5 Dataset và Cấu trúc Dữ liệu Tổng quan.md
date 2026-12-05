---
type: concept
source_count: 1
sources:
- 2026-07-12_tekniumOpenHermes-25_Datasets_at_Hugging
status: draft
tags:
- type/concept
updated: '2026-12-06'
summary: Tổng quan về bộ dữ liệu OpenHermes-2.5, bao gồm quy mô, thành phần tập huấn
  và các thông số kỹ thuật trên Hugging Face.
aliases:
- OpenHermes-2.5
---

# OpenHermes-2.5 Dataset và Cấu trúc Dữ liệu Tổng quan

Tổng quan về bộ dữ liệu [[OpenHermes (Dataset)]] phiên bản 2.5 với các thông số quy mô, thành phần tập huấn và phân phối dữ liệu huấn luyện mã nguồn mở.

## Quy mô và Thông số Kỹ thuật
[[OpenHermes (Dataset)]] (được biết đến qua [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]] và [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]) là một bộ dữ liệu quy mô lớn chuyên dùng cho các mô hình [[Large Language Model]]. 

Theo các số liệu thống kê trên [[Hugging Face]]:
- Tập huấn luyện mặc định (default subset và train split) chứa chính xác $1.001.551$ hàng (rows), thường được ước tính khoảng $1\text{M}$ mẫu hướng dẫn và trò chuyện chủ yếu được sinh tự động ([[Synthetic Data]]).
- Tổng dung lượng file (total file size) của bộ dữ liệu đạt $1.94\text{ GB}$.
- Về mức độ phổ biến cộng đồng, bộ dữ liệu ghi nhận $16.852$ lượt tải xuống (downloads) trong tháng trước và được tích hợp trong $17$ Spaces khác nhau sử dụng `teknium/OpenHermes-2.5`.
- Phiên bản OpenHermes 2.5 này đã được công bố chính thức trên [[Hugging Face]] vào năm 2023.

## Nguồn dữ liệu và Các Thành phần Đóng góp
Bộ dữ liệu tích hợp nhiều nguồn tri thức và tập huấn luyện đa dạng từ cộng đồng nghiên cứu AI, tiêu biểu như WizardLM – đơn vị đã cung cấp các tập dữ liệu Evol Instruct với quy mô $70\text{K}$ và $140\text{K}$ mẫu. Ngoài ra, dự án còn tổng hợp từ nhiều nguồn khác nhau bao gồm cả tập Unnatural Instructions GPT4 do các tác giả Baolin Peng, Chunyuan Li, Pengcheng He, Michel Galley và Jianfeng Gao phát triển. Sự kết hợp này giúp cải thiện đáng kể khả năng [[Prompt engineering]], lập luận logic và giải quyết các bài toán phức tạp cho các mô hình [[Frontier LLMs]].

## Liên quan
- [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]
- [[Hermes 3 SFT Dataset]]
- [[Hermes 3 (LLM)]]
- [[ResearchyQuestions Dataset]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[AI Hermes (Nous Research)]]
- [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]