---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Module 4"]
summary: "Mô-đun thực hiện tương tác thông tin toàn cục trong FGI-Net thông qua cơ chế shift window attention."
---

# Global Information Fusion module

Mô-đun thực hiện tương tác thông tin toàn cục trong [[FGI-Net (Lightweight Gaze Estimation Model)]] thông qua cơ chế shift window attention.

## Cơ chế Hoạt động
Global Information Fusion module (còn được gọi là Module 4) được thiết kế dựa trên cơ chế shift window attention nhằm mở rộng trường thụ cảm (receptive field) và thực hiện tương tác thông tin toàn cục. Thay vì áp dụng phương pháp chồng lớp convolution và pooling, mô-đun này cải tiến cơ chế shift window để tăng cường khả năng mô hình hóa các phụ thuộc xa (long-range dependencies).

## Thông số Kỹ thuật và Luồng Dữ liệu
Quá trình xử lý dữ liệu trong mô-đun được thực hiện qua các bước điều chỉnh kích thước và số kênh cụ thể:

- **Giai đoạn Stage 3**: Sau khi dữ liệu được xử lý bởi Module 3, đầu vào sẽ được downsampled 16 lần và có số kênh là 112.
- **Giai đoạn tương tác cuối cùng**: Trước khi thực hiện lần tương tác thông tin toàn cục cuối cùng, dữ liệu được giảm chiều và downsampling 32 lần, kết quả là bản đồ đặc trưng (feature map) có số kênh là 96.

## Liên quan
- [[Lightweight Gaze Estimation Model Via Fusion Global Information]]