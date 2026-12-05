---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Gaze Estimation Loss Functions
- Metrics for Gaze Estimation
- Hàm mất mát và chỉ số đánh giá ước lượng hướng nhìn
summary: "Tổng hợp các hàm mất mát (loss functions) và chỉ số đánh giá (metrics) chuẩn cho các mô hình ước lượng hướng nhìn (gaze estimation)."
---

# Gaze Estimation Metrics and Loss Functions

Tổng hợp các hàm mất mát (loss functions) và chỉ số đánh giá (metrics) chuẩn được sử dụng trong các mô hình ước lượng hướng nhìn (gaze estimation), bao gồm mean square loss, cross-entropy loss, mean-squared error và sai số góc.

## Hàm mất mát trong huấn luyện

Trong lĩnh vực ước lượng hướng nhìn (gaze estimation), việc lựa chọn hàm mất mát (loss function) phù hợp đóng vai trò then chốt trong quá trình tối ưu hóa tham số của mạng nơ-ron. Theo các nghiên cứu chuyên sâu, **mean square loss** hoặc $\ell_{2}$ loss được xác định là hàm mất mát phổ biến nhất được sử dụng cho tác vụ này. Sự phổ biến của $\ell_{2}$ loss xuất phát từ khả năng xử lý các giá trị liên tục và tính chất trơn (smooth) của nó, giúp quá trình tối ưu hóa ổn định hơn so với các hàm mất mát rời rạc khác khi làm việc với các vector hướng nhìn.

Bên cạnh mean square loss, **cross-entropy loss** cũng là một hàm mất mát quan trọng, đặc biệt khi bài toán được tiếp cận dưới dạng phân loại hoặc khi cần xử lý phân phối xác suất của các hướng nhìn. Cross-entropy loss được định nghĩa bằng công thức:

\[
H(y,p)=-\sum_{i}y_{i}\log p_{i}
\]

Trong đó, $y$ đại diện cho nhãn thực tế (ground truth) và $p$ là phân phối xác suất dự đoán bởi mô hình. Hàm này đo lường sự khác biệt giữa hai phân phối xác suất, giúp mô hình học cách gán xác suất cao cho các hướng nhìn đúng và thấp cho các hướng nhìn sai.

Ngoài ra, **mean-squared error** (MSE) thường được sử dụng như một chỉ số đánh giá hoặc hàm mất mát bổ trợ để đo lường sai số trung bình giữa giá trị dự đoán và giá trị thực tế. Công thức tính MSE được biểu diễn như sau:

\[
MSE(y,p)=\frac{1}{N}\sum_{0}^{N}(y-p)^{2}
\]

Ở đây, $N$ là số lượng mẫu, $y$ là giá trị thực tế và $p$ là giá trị dự đoán. MSE cung cấp một thước đo định lượng về mức độ sai lệch tổng thể của mô hình, trong khi mean square loss thường ám chỉ tổng bình phương sai số (không chia cho $N$) hoặc dạng chưa chuẩn hóa của nó trong ngữ cảnh tối ưu hóa gradient.

## Chỉ số đánh giá hiệu suất

Để đánh giá hiệu suất của các mô hình ước lượng hướng nhìn, **sai số góc gaze** (gaze angular error) là chỉ số được sử dụng rộng rãi nhất. Chỉ số này đo lường góc lệch giữa hướng nhìn thực tế và hướng nhìn được mô hình dự đoán, thường được biểu diễn bằng đơn vị độ ($\degree$).

Công thức tính sai số góc gaze được định nghĩa thông qua tích vô hướng của hai vector hướng nhìn:

\[
\mathcal{L}_{angular}=\frac{\mathrm{g}\cdot\mathrm{\hat{g}}}{\left\|\mathrm{g}\right\|\left\|\mathrm{\hat{g}}\right\|}
\]

Trong công thức trên:
*   $\mathrm{g}$ là vector đại diện cho hướng gaze thực tế (ground truth).
*   $\mathrm{\hat{g}}$ là vector đại diện cho hướng gaze dự đoán bởi mô hình.
*   $\left\|\mathrm{g}\right\|$ và $\left\|\mathrm{\hat{g}}\right\|$ lần lượt là độ dài (norm) của các vector này.

Lưu ý rằng biểu thức $\frac{\mathrm{g}\cdot\mathrm{\hat{g}}}{\left\|\mathrm{g}\right\|\left\|\mathrm{\hat{g}}\right\|}$ thực chất là [[Cosine similarity|cosine similarity]] giữa hai vector. Trong ngữ cảnh đánh giá sai số góc, giá trị này thường được dùng để tính toán góc $\theta$ thông qua hàm arccosine ($\theta = \arccos(\text{cosine similarity})$), sau đó chuyển đổi sang đơn vị độ để báo cáo kết quả. Việc sử dụng cosine similarity đảm bảo rằng chỉ số đánh giá này bất biến đối với độ dài của vector, tập trung hoàn toàn vào sự khác biệt về hướng, đây là yếu tố cốt lõi trong bài toán ước lượng hướng nhìn.

Các chỉ số và hàm mất mát này thường được áp dụng trong các kiến trúc mạng như [[L2CS-Net]] và các mô hình dựa trên ngoại hình (appearance-based) khác, đóng vai trò là nền tảng để so sánh hiệu suất trên các bộ dữ liệu chuẩn như [[Gaze Estimation Datasets]].

## Liên quan
- [[Lightweight Gaze Estimation Model Via Fusion Global Information]]
- [[GazeTR Training & Evaluation]]
- [[Appearance-Based Gaze Estimation]]