---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Drivable area compliance regularizer", "Drivable Area Compliance Regularization", "Drivable area regularizer", "Bộ chuẩn hóa tuân thủ vùng lái", "Bộ điều chuẩn vùng lái"]
summary: "Drivable-area compliance regularizer là bộ chuẩn hóa vi phân phạt góc footprint xe vượt ranh giới vùng lái trong SV-WAM."
---

# Drivable-area compliance regularizer

Bộ chuẩn hóa tuân thủ vùng lái vi phân được đề xuất trong [[SV-WAM]] để phạt các góc dấu chân xe tiếp cận hoặc vượt qua ranh giới vùng lái.

## Tổng quan và Nguyên lý hoạt động

Drivable-area compliance regularizer (hay *drivable area regularizer*, *Drivable Area Compliance Regularization*) là một bộ chuẩn hóa có thể vi phân được áp dụng trong quá trình huấn luyện của [[SV-WAM]] để phạt các góc của dấu chân xe (*vehicle-footprint corners* hoặc *vehicle footprints*) khi chúng tiến gần hoặc vượt qua các ranh giới vùng lái / ranh giới không thể lái (*non-drivable boundaries*). Mục đích chính của bộ điều chuẩn này là phạt các quỹ đạo dự đoán có footprint tiếp cận hoặc rời khỏi vùng lái được (*drivable-area*).

Trong mô hình này, dự đoán hành động sạch $\hat{A}_{0}$ được khôi phục từ đầu vào hành động nhiễu thông qua công thức:
\[\hat{A}_{0}=A_{t}-t\hat{v}_{a}\]

## Công thức Toán học và Hàm mất mát

Để tính toán khoảng cách và áp dụng hình phạt, trường khoảng cách có dấu (*signed distance field*) $\Phi$ được xây dựng theo công thức:
\[\Phi(u)=D_{\mathrm{non}}(u)-D_{\mathrm{drive}}(u)\]
Trong đó, $\Phi(u)>0$ biểu thị vị trí nằm trong vùng lái được, còn $\Phi(u) < 0$ biểu thị vị trí *off-road*.

Hàm phạt biên mượt (*smooth margin penalty*) cho mỗi khoảng cách mẫu được tính bằng:
\[\ell(d_{i,j})=\beta\log\left(1+\exp\left(\frac{m-d_{i,j}}{\beta}\right)\right)\]

Hàm mất mát tuân thủ vùng lái được $\mathcal{L}_{\mathrm{dac}}$ được định nghĩa qua công thức tổng hợp:
\[\mathcal{L}_{\mathrm{dac}}=\rho\log\left(\frac{1}{4N_{q}}\sum_{i=1}^{N_{q}}\sum_{j=1}^{4}\exp\left(\frac{\ell(d_{i,j})}{\rho}\right)\right)\]

## Tham số Siêu cấu hình (Hyperparameters)

Khi triển khai và huấn luyện trong [[SV-WAM]], bộ điều chuẩn vùng lái sử dụng các cấu hình thông số kỹ thuật cụ thể sau:

| Tên tham số / Biến | Ký hiệu / Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| Trọng số điều chuẩn | $\lambda_{\mathrm{dac}}=0.01$ | Hệ số cân đối cho bộ điều chuẩn vùng lái trong hàm mất mát tổng thể |
| Khoảng an toàn | $m=0.2$ | Safety margin cho biên giới hạn |
| Nhiệt độ softplus | $\beta=0.2$ | Softplus temperature dùng trong hàm phạt biên mượt $\ell(d_{i,j})$ |
| Nhiệt độ gom log-mean-exp | $\rho=0.1$ | Log-mean-exp aggregation temperature dùng trong $\mathcal{L}_{\mathrm{dac}}$ |