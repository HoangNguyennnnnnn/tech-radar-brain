---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Calibration", "Gaze Calibration", "Eye Tracking Calibration"]
summary: "Quy trình calibration trong gaze estimation giúp cải thiện hiệu suất, trong đó 13 điểm tốt hơn và tránh overfitting so với ít điểm."
---

# Calibration (Gaze Estimation)

Quy trình hiệu chuẩn hệ thống theo dõi mắt, trong đó việc sử dụng đầy đủ 13 điểm calibration giúp cải thiện đáng kể hiệu suất, trong khi số lượng điểm ít hơn có thể dẫn đến hiện tượng overfitting khi huấn luyện SVR.

## Tổng quan và Vai trò

Trong lĩnh vực ước lượng ánh nhìn (Gaze Estimation), đặc biệt là các hệ thống theo dõi mắt (Eye Tracking), bước **Calibration** (hiệu chuẩn) đóng vai trò then chốt để đảm bảo độ chính xác của hệ thống. Quá trình này liên quan đến việc thu thập dữ liệu từ người dùng tại các vị trí cụ thể trên màn hình hoặc không gian để huấn luyện mô hình dự đoán. Hiệu suất tổng thể của hệ thống phụ thuộc trực tiếp vào chất lượng và số lượng các điểm dữ liệu được sử dụng trong giai đoạn này.

## Ảnh hưởng của Số lượng Điểm Calibration

Số lượng điểm calibration có tác động trực tiếp đến hiệu suất của mô hình, đặc biệt là khi sử dụng thuật toán **SVR** (Support Vector Regression) cho quá trình huấn luyện.

*   **Trường hợp ít điểm calibration:** Khi hệ thống chỉ sử dụng một số lượng nhỏ các điểm hiệu chuẩn, hiệu suất có thể giảm nhẹ. Nguyên nhân chính được xác định là do hiện tượng **overfitting** (quá khớp) xảy ra trong quá trình huấn luyện SVR. Việc thiếu dữ liệu đa dạng khiến mô hình khó khái quát hóa tốt cho các vị trí chưa được quan sát trong quá trình hiệu chuẩn.
*   **Trường hợp đầy đủ điểm calibration:** Ngược lại, việc sử dụng đầy đủ **13 điểm calibration** giúp cải thiện đáng kể hiệu suất của hệ thống. Cấu hình này cung cấp đủ thông tin để SVR học được mối quan hệ phi tuyến giữa tín hiệu mắt và vị trí ánh nhìn một cách ổn định, giảm thiểu rủi ro overfitting và nâng cao độ chính xác tổng thể.

## Tham số Kỹ thuật và Thuật toán

*   **Thuật toán huấn luyện:** SVR (Support Vector Regression).
*   **Số điểm calibration tối ưu:** 13 điểm.
*   **Hiện tượng kỹ thuật:** Overfitting khi số điểm calibration thấp.

## Mối liên hệ

Quá trình calibration này là một phần không thể thiếu trong pipeline của các hệ thống như [[GazeCapture]] và [[iTracker]], nơi việc hiệu chuẩn chính xác là điều kiện tiên quyết để các mô hình như [[Appearance-Based Gaze Estimation]] hoặc [[Full-Face Gaze Estimation (Spatial Weights CNN)]] hoạt động hiệu quả. Việc tối ưu hóa số điểm calibration cũng liên quan đến các nghiên cứu về [[ERCF (Eye-ROI Context Fusion)]] và các biến thể của nó nhằm nâng cao độ tin cậy của ước lượng ánh nhìn.