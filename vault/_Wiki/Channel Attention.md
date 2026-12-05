---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Channel Attention là sub-module trong CNN giúp mô hình tự động tái trọng số các kênh đặc trưng quan trọng theo chiều sâu."
aliases: ["Cơ chế chú ý kênh"]
---

# Channel Attention

**Channel Attention** (Cơ chế chú ý kênh) là một thành phần bổ trợ (sub-module) trong các kiến trúc [[CNN Architecture]], được thiết kế để nâng cao khả năng biểu diễn của mô hình bằng cách tập trung vào các đặc trưng quan trọng theo chiều sâu của khối dữ liệu.

## Tổng quan và Vai trò
Trong các mạng nơ-ron hiện đại như [[FGI-Net (Lightweight Gaze Estimation Model)]] hoặc [[Res_CBAM]], **Channel Attention** đóng vai trò cốt lõi trong việc học tương quan giữa các kênh khác nhau. Thay vì coi mọi kênh đặc trưng có vai trò ngang nhau, cơ chế này cho phép mô hình tự động xác định và tái trọng số (re-weighting) các kênh, từ đó tập trung vào "cái gì" (what) mang lại thông tin hữu ích nhất cho tác vụ dự đoán.

## Cơ chế tính toán
Module **Channel Attention** tận dụng cả thông tin trung bình và thông tin cực đại của các đặc trưng không gian để tạo ra một mô tả kênh đầy đủ. Quá trình này thường bao gồm việc nén thông tin không gian thông qua các phép toán Pooling, sau đó đi qua một mạng học tập để xác định trọng số.

Công thức toán học của module được xác định như sau:
\[M_{c}(F)=\sigma(MLP(AvgPool(F))+MLP(MaxPool(F)))\]

Trong đó:
*   $F$: Khối đặc trưng đầu vào (Feature map).
*   $AvgPool(F)$ và $MaxPool(F)$: Các phép toán Average Pooling (lấy trung bình) và Max Pooling (lấy giá trị cực đại) trên phạm vi không gian của mỗi kênh.
*   $MLP$: [[Multi-Layer Perceptrons (MLP)|Mạng Perceptron đa lớp]] ([[Multi-Layer Perceptron]]) chia sẻ trọng số, có nhiệm vụ học các mối quan hệ phi tuyến giữa các kênh.
*   $\sigma$: Hàm kích hoạt Sigmoid, giúp chuẩn hóa các giá trị đầu ra về khoảng $(0, 1)$ để làm trọng số nhân cho các kênh gốc.

## Ứng dụng trong Gaze Estimation
Trong lĩnh vực [[Appearance-Based Gaze Estimation]], việc tích hợp **Channel Attention** giúp các mô hình như [[FGI-Net (Lightweight Gaze Estimation Model)]] tối ưu hóa việc trích xuất đặc trưng từ các vùng mắt và khuôn mặt. Bằng cách học tương quan giữa các kênh, mô hình có thể loại bỏ nhiễu từ các kênh không quan trọng và tăng cường tín hiệu từ các kênh chứa thông tin về hướng nhìn, góp phần cải thiện độ chính xác trên các [[Gaze Estimation Datasets]] phổ biến. Cơ chế này thường được kết hợp song song hoặc nối tiếp với [[Attention Mechanism|Spatial Attention]] để đạt được hiệu quả hội tụ tốt nhất.