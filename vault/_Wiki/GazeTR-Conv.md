---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["- GazeTR-Conv"]
summary: "Biến thể của GazeTR thay thế khối Transformer bằng mạng MLP hai lớp để ước lượng ánh nhìn."
---

# GazeTR-Conv

GazeTR-Conv là biến thể của GazeTR thay thế khối Transformer bằng mạng MLP hai lớp, đạt hiệu suất ước lượng ánh nhìn với 11.2 triệu tham số.

**Aliases:**
- GazeTR-Conv
- GazeTR Convolutional Variant (dựa trên ngữ cảnh thay thế Transformer)
- GazeTR MLP Variant

## Kiến trúc và Thiết kế

GazeTR-Conv được phát triển như một biến thể (sub-variant) của kiến trúc [[GazeTR]]. Thay vì sử dụng cơ chế Transformer như trong các phiên bản gốc như [[GazeTR|GazeTR-Pure]] hay [[GazeTR|GazeTR-Hybrid]], GazeTR-Conv thay thế hoàn toàn thành phần Transformer bằng một mạng nơ-ron nhân tạo (MLP) hai lớp. Lớp ẩn của MLP này có kích thước 256 đơn vị. Sự thay thế này nhằm mục đích đơn giản hóa kiến trúc và giảm độ phức tạp tính toán so với các mô hình dựa trên [[Kiến trúc Transformer và Biểu diễn Token]], đồng thời vẫn duy trì khả năng xử lý dữ liệu hình ảnh khuôn mặt cho tác vụ [[Appearance-Based Gaze Estimation]].

## Thông số Kỹ thuật và Hiệu suất

Mô hình GazeTR-Conv sở hữu tổng cộng $11.2$ triệu tham số (Params). Hiệu suất của mô hình được đánh giá trên bốn bộ dữ liệu chuẩn trong lĩnh vực ước lượng ánh nhìn, cụ thể là [[Gaze Estimation Datasets]]. Các chỉ số sai số góc trung bình (Mean Angular Error - MAE) được ghi nhận như sau:

| Bộ dữ liệu | Sai số góc ($^{\circ}$) |
| :--- | :--- |
| MPIIFaceGaze | $4.21$ |
| EyeDiap | $5.35$ |
| Gaze360 | $11.09$ |
| RT-Gene | $6.95$ |

So sánh với các phương pháp khác trong [[GazeTR Benchmarks]], GazeTR-Conv thể hiện hiệu quả nhất định trên các bộ dữ liệu có độ khó khác nhau, từ MPIIFaceGaze (sai số thấp nhất $4.21^{\circ}$) đến Gaze360 (sai số cao nhất $11.09^{\circ}$). Quy trình huấn luyện và đánh giá chi tiết có thể tham khảo tại [[GazeTR Training & Evaluation]].

## Tham khảo

- [[GazeTR]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[Appearance-Based Gaze Estimation]]
- [[Gaze Estimation Datasets]]

## Liên quan
- [[iTracker]]