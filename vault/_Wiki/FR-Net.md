---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Frequency Residual Network"]
summary: "FR-Net là mô hình gaze estimation nhẹ lượng dùng MobileViT-v3 làm backbone và FFT Residual Block trích xuất tần số-không gian."
---

# FR-Net

FR-Net là mô hình ước lượng ánh nhìn (gaze estimation) nhẹ lượng sử dụng MobileViT-v3 làm backbone và FFT Residual Block để trích xuất đặc trưng tần số và không gian.

## Kiến trúc và Thành phần

FR-Net được thiết kế với mục tiêu tối ưu hóa hiệu suất trong bài toán ước lượng ánh nhìn dựa trên hình ảnh khuôn mặt. Về mặt kiến trúc cốt lõi, mô hình này sử dụng **MobileViT-v3** làm mạng xương sống (backbone). Việc lựa chọn MobileViT-v3 phản ánh nỗ lực cân bằng giữa khả năng biểu diễn đặc trưng và hiệu quả tính toán, phù hợp với định hướng "lightweight" (nhẹ lượng) của hệ thống.

Một đóng góp kỹ thuật nổi bật của FR-Net là việc giới thiệu **FFT Residual Block**. Khối này đóng vai trò then chốt trong quá trình xử lý tín hiệu đầu vào, cụ thể là trích xuất các đặc trưng liên quan đến vùng mắt từ hai khía cạnh:
*   **Đặc trưng tần số (Frequency features):** Tận dụng biến đổi Fourier để nắm bắt các mẫu lặp lại và cấu trúc tần số trong hình ảnh.
*   **Đặc trưng không gian (Spatial features):** Duy trì thông tin vị trí và hình học của các bộ phận khuôn mặt.

Sự kết hợp giữa đặc trưng tần số và không gian thông qua FFT Residual Block giúp mô hình hiểu sâu hơn về ngữ cảnh hình học của mắt, yếu tố quan trọng trong việc ước lượng hướng nhìn chính xác.

## Hiệu năng và Hạn chế

Mặc dù có thiết kế hướng tới sự nhẹ lượng, FR-Net đối mặt với thách thức đáng kể về mặt triển khai thực tế do sự phức tạp trong kiến trúc lai. Mô hình tích hợp đồng thời ba loại kiến trúc khác nhau:
1.  **CNN** (Convolutional Neural Networks)
2.  **Transformer**
3.  **FFT** (Fast Fourier Transform)

Sự đa dạng này dẫn đến hai vấn đề chính ảnh hưởng đến hiệu suất suy luận:
*   **Phụ thuộc phần cứng:** Việc kết hợp nhiều loại toán tử khác nhau khiến mô hình dễ bị ảnh hưởng bởi khả năng hỗ trợ của phần cứng cụ thể.
*   **Toán tử khớp nối (Operator matching):** Các toán tử thuộc các họ kiến trúc khác nhau (CNN, Transformer, FFT) không nhất quán về mặt tính toán, gây ra độ trễ khi chuyển đổi giữa các lớp.

Hệ quả trực tiếp là **thời gian suy luận (inference time) dài**, làm giảm tính thực dụng của mô hình trong các ứng dụng yêu cầu độ trễ thấp, bất chấp lợi thế về kích thước hoặc tham số mà kiến trúc lightweight mang lại.

## Tham chiếu

*   Nguồn dữ liệu: `00_Inbox/2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo.md`
*   Liên quan đến: [[FGI-Net (Lightweight Gaze Estimation Model)]], [[Gaze Estimation Datasets]], [[Appearance-Based Gaze Estimation]]