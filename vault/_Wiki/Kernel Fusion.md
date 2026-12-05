---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Gộp Kernel GPU
- GPU Kernel Fusion
- Operator Fusion
summary: "Kỹ thuật gộp nhiều thao tác tính toán thành một kernel GPU duy nhất để giảm chi phí khởi chạy và tăng tốc suy luận LLM."
---

# Kernel Fusion

Kỹ thuật gộp nhiều thao tác tính toán nhỏ thành một kernel GPU duy nhất nhằm loại bỏ chi phí khởi chạy kernel, giúp tăng tốc trực tiếp quá trình suy luận của các [[Large Language Model|mô hình ngôn ngữ lớn]].

---

## Cơ chế và Nguyên lý Tối ưu của Kernel Fusion

Trong hạ tầng [[LLM Serving]], thời gian thực thi của mỗi kernel FP16 trên dòng phần cứng GPU 4090 rất nhỏ, chỉ vào khoảng 0.01 ms. Con số này tương đương với chi phí quản lý khởi chạy (kernel launch overhead) của GPU. Việc gọi liên tục nhiều kernel nhỏ rải rác sẽ khiến hệ thống mất phần lớn thời gian chờ khởi tạo thay vì thực sự xử lý tính toán.

Kỹ thuật **Kernel Fusion** giải quyết nút thắt này bằng cách giảm bớt số lần gọi kernel thông qua gộp các thao tác liên tiếp. Chi phí khởi chạy được tối thiểu hóa mang lại hiệu quả tăng tốc trực tiếp cho quá trình thực thi, đặc biệt mượt mà đối với các kiến trúc mô hình như Falcon và StarCoder.

## Ứng dụng Kernel Fusion trong Kiến trúc TinyChat

Trong khung triển khai của [[TinyChat]], giải pháp kernel fusion được áp dụng một cách toàn diện trên các tầng tính toán chính:

* **Tầng Layer Normalization**: Gộp toàn bộ các phép toán của layer normalization thành một kernel xử lý duy nhất.
* **Tầng Attention**: Gộp tất cả các phép chiếu QKV (Query-Key-Value) trong [[Attention Mechanism]] vào cùng một kernel.
* **Tính toán Positional Embedding**: Thực hiện tính toán vị trí tại chỗ (on-the-fly) ngay trong luồng xử lý mà không cần gọi thêm bước truy xuất phụ.
* **Tối ưu bộ nhớ**: Cấp phát trước không gian cho [[KV Cache]] để cho phép cập nhật trực tiếp dữ liệu ngay bên trong kernel attention.