---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
summary: "UniNav — Cấu hình huấn luyện là trang chi tiết thông số kỹ thuật, tập dữ liệu và quy trình tối ưu hóa trong huấn luyện mô hình UniNav."
aliases: ["UniNav Training Configuration", "Thiết lập huấn luyện UniNav", "UniNav Training Config"]
---

# UniNav — Cấu hình huấn luyện

> **Type**: Sub-page
> **Summary**: Chi tiết thông số kỹ thuật, tập dữ liệu và quy trình tối ưu hóa trong huấn luyện mô hình [[UniNav]].
> **Aliases**: UniNav Training Configuration, Thiết lập huấn luyện UniNav.

## Dữ liệu huấn luyện và Đánh giá

Mô hình [[UniNav]] được đánh giá dựa trên bốn tập dữ liệu điều hướng hình ảnh-mục tiêu thực tế bao gồm: RECON, SaCSoN, GO Stanford, và SCAND. Để tăng cường khả năng học tập từ dữ liệu hỗn hợp (mixed-data training), quá trình huấn luyện còn tích hợp thêm các tập dữ liệu 3D chỉ bao gồm video (video-only) là ScanNet, DL3DV, CityWalker, và LAVN. Các thông số này giúp mô hình tối ưu hóa khả năng hiểu môi trường đa dạng trước khi triển khai các biến thể như [[UniNav-Full]] hoặc [[UniNav-Fast]].

## Cấu hình mô hình và Siêu tham số

Trong thiết lập mặc định, [[UniNav]] sử dụng các tham số cấu hình khung hình và độ phân giải cụ thể để cân bằng giữa hiệu suất và chi phí tính toán:

*   **Lịch sử khung hình (History frames)**: $C=3$.
*   **Dự đoán tương lai**: Dự đoán $K=6$ khung hình tương lai (future frames) và các [[Waypoint tokens]].
*   **Kích thước hình ảnh**: Tất cả các khung hình đầu vào được thay đổi kích thước (resize) thành $256\times 192$.

Quá trình tối ưu hóa sử dụng thuật toán AdamW với các mức tốc độ học (learning rate) khác nhau cho từng thành phần:
*   **Pretrained transformer**: $5\times 10^{-6}$.
*   **Các module mới**: $5\times 10^{-5}$ (bao gồm các thành phần liên quan đến [[Geometry-aware camera tokens]] và [[Unified Flow-Matching Objective]]).

Hàm mất mát tổng thể được điều phối thông qua các trọng số loss sau:
\[ \lambda_{\mathrm{vid}}=1, \lambda_{\mathrm{act}}=5, \lambda_{\mathrm{cam}}=0.01 \]

## Hạ tầng và Quy trình thực thi

Việc huấn luyện được thực hiện trên hạ tầng phần cứng mạnh mẽ để đảm bảo khả năng hội tụ của mô hình trong thời gian tối ưu. Chi tiết cấu hình thực nghiệm được trình bày trong bảng dưới đây:

| Thành phần | Thông số chi tiết |
| :--- | :--- |
| Phần cứng | 4x GPU NVIDIA RTX 4090 |
| Số lượng Epoch | 2 |
| Batch size | 1 (trên mỗi GPU) |
| Gradient accumulation | 4 lần lặp |
| Sampling steps (Inference) | 2 bước (mặc định) |

Các số liệu chi tiết về hiệu suất sau huấn luyện có thể tham khảo tại [[UniNav — Bảng số liệu (nguồn)]]. Trong quá trình suy luận (inference), việc sử dụng mặc định 2 bước lấy mẫu giúp duy trì tốc độ xử lý mà vẫn đảm bảo độ chính xác của quỹ đạo điều hướng.