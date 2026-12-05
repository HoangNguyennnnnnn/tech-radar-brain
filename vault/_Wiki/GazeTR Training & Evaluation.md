---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- GazeTR Training Configuration
- GazeTR Evaluation Metrics
- GazeTR Hyperparameters
summary: "Chi tiết cấu hình huấn luyện, tham số tối ưu hóa, phần cứng và chỉ số đánh giá cho các biến thể GazeTR."
---

# GazeTR Training & Evaluation

Chi tiết cấu hình huấn luyện, tham số tối ưu hóa, phần cứng và chỉ số đánh giá cho các biến thể GazeTR.

## Cấu hình Huấn luyện (Training Setup)

Quá trình huấn luyện cho các biến thể [[GazeTR|GazeTR-Pure]] và [[GazeTR|GazeTR-Hybrid]] được thực hiện trên bộ dữ liệu [[Gaze Estimation Datasets]] cụ thể là ETH-XGaze. Các tham số chính được thiết lập như sau:

*   **Batch size:** 512
*   **Số epoch:** 50
*   **Tốc độ học (Learning rate):** 0.0005
*   **Weight decay:** 0.5

Để ổn định quá trình hội tụ, kỹ thuật **Linear learning rate warmup** được áp dụng với số epoch warmup khác nhau tùy theo kiến trúc:
*   [[GazeTR|GazeTR-Pure]]: 5 epoch
*   [[GazeTR|GazeTR-Hybrid]]: 3 epoch

## Bộ Tối ưu hóa và Hàm Mất mát

Mô hình sử dụng bộ tối ưu hóa **Adam** với các hệ số suy giảm (decay factors) được cố định là $\beta_{1}=0.9$ và $\beta_{2}=0.999$.

Hàm mất mát (loss function) được chọn trong quá trình huấn luyện là **L1-loss**. Việc sử dụng L1-loss thay vì L2-loss thường giúp mô hình trở nên bền vững hơn trước các outlier trong dữ liệu huấn luyện, đặc biệt quan trọng trong các bài toán hồi quy liên tục như ước tính hướng nhìn.

## Phần cứng và Triển khai

Cả hai mô hình [[GazeTR|GazeTR-Pure]] và [[GazeTR|GazeTR-Hybrid]] đều được triển khai bằng framework **PyTorch**. Quá trình huấn luyện được thực hiện trên phần cứng GPU **[[NVIDIA]] Tesla V100**.

## Đánh giá và Tiền huấn luyện (Evaluation & Pre-training)

Chỉ số đánh giá chính cho chất lượng ước tính hướng nhìn là **Sai số góc (angular error)**.

Kết quả thực nghiệm cho thấy kỹ thuật **Pre-training** mang lại cải thiện đáng kể về hiệu suất cho cả [[GazeTR|GazeTR-Hybrid]] và [[GazeTR-Conv]] trên tất cả các bộ dữ liệu đánh giá. Điều này khẳng định tầm quan trọng của việc khởi tạo trọng số từ các nhiệm vụ liên quan trước khi tinh chỉnh (fine-tune) cho nhiệm vụ [[Appearance-Based Gaze Estimation]] cụ thể.

## Bảng tổng hợp tham số

| Tham số | Giá trị / Chi tiết |
| :--- | :--- |
| **Dataset** | ETH-XGaze |
| **Framework** | PyTorch |
| **Hardware** | NVIDIA Tesla V100 |
| **Optimizer** | Adam ($\beta_{1}=0.9, \beta_{2}=0.999$) |
| **Loss Function** | L1-loss |
| **Batch Size** | 512 |
| **Epochs** | 50 |
| **Learning Rate** | 0.0005 |
| **Weight Decay** | 0.5 |
| **Warmup (Pure)** | 5 epoch (Linear) |
| **Warmup (Hybrid)** | 3 epoch (Linear) |
| **Metric** | Angular error |

## Liên quan
- [[Gaze Estimation Metrics and Loss Functions]]
- [[GazeCapture]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[GazeTR Benchmarks]]