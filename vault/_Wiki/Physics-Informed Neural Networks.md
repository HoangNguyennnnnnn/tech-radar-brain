---
type: concept
tags:
- type/concept
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-05'
status: draft
source_count: 1
aliases:
- PINN
- Physics-Informed Neural Network
- Mạng nơ-ron thông tin vật lý
summary: Phương pháp giải PDE bằng cách nhúng định luật vật lý vào hàm mất mát; KAN-PINN
  đạt độ chính xác cao hơn 100 lần và tiết kiệm 100 lần tham số so với MLP.
---

# Physics-Informed Neural Networks

**Physics-Informed Neural Networks (PINN)** (Mạng nơ-ron thông tin vật lý) là một phương pháp [[Machine Learning|học máy]] khoa học nổi bật, sử dụng mạng nơ-ron để giải các phương trình vi phân đạo hàm riêng (Partial Differential Equations - PDE) bằng cách nhúng trực tiếp các định luật vật lý và điều kiện biên vào hàm mất mát thông qua đạo hàm tự động (automatic differentiation) ([Raissi et al., 2019](https://arxiv.org/abs/2404.19756)).

Thông thường, kiến trúc mặc định được dùng trong PINN là [[Multi-Layer Perceptron|Multi-Layer Perceptrons (MLP)]]. Tuy nhiên, nghiên cứu của [Liu et al., 2024](https://arxiv.org/abs/2404.19756) đã chứng minh rằng việc thay thế MLP bằng [[Kolmogorov-Arnold Networks (KAN)]] mở ra tiềm năng vượt trội về độ chính xác và hiệu quả tham số trong việc xấp xỉ nghiệm của PDE.

## 1. Thiết lập Bài toán Giải PDE qua PINN

Xem xét bài toán phương trình Poisson 2 chiều trên miền $\Omega = [-1, 1]^2$ với điều kiện biên Dirichlet thuần nhất:

$$\begin{cases} u_{xx} + u_{yy} = f & \text{trong } \Omega \\ u = 0 & \text{trên } \partial\Omega \end{cases}$$

Với nghiệm chính xác được chọn là $u = \sin(\pi x) \sin(\pi y^2)$, hàm vế phải tương ứng là:
$$f = -\pi^2 (1 + 4y^2) \sin(\pi x) \sin(\pi y^2) + 2\pi \sin(\pi x) \cos(\pi y^2)$$

Trong khung làm việc của PINN, hàm mất mát tổng thể $\text{loss}_{\text{pde}}$ gồm hai thành phần:

$$\text{loss}_{\text{pde}} = \alpha \, \text{loss}_i + \text{loss}_b \coloneqq \alpha \frac{1}{n_i} \sum_{i=1}^{n_i} |u_{xx}(z_i) + u_{yy}(z_i) - f(z_i)|^2 + \frac{1}{n_b} \sum_{i=1}^{n_b} u^2$$

Trong đó:
*   $\text{loss}_i$ là sai số phần dư phương trình bên trong miền, lấy mẫu đồng đều tại $n_i = 10.000$ điểm $z_i = (x_i, y_i) \in \Omega$.
*   $\text{loss}_b$ là sai số vi phạm điều kiện biên, lấy mẫu tại $n_b = 800$ điểm trên biên $\partial\Omega$.
*   $\alpha = 0.01$ là siêu tham số cân bằng giữa hai số hạng.

## 2. So sánh Hiệu năng Thực nghiệm: KAN vs. MLP

Khi so sánh KAN và MLP trên cùng điều kiện siêu tham số và đánh giá theo chuẩn $L^2$ cũng như chuẩn năng lượng Sobolev ($H^1$), KAN thể hiện ưu thế áp đảo:

| Kiến trúc | Cấu hình mạng | Số tham số | Sai số MSE ($L^2$) | Tốc độ hội tụ |
|---|---|---|---|---|
| **MLP (PINN truyền thống)** | 4 tầng, độ rộng 100 ($[2, 100, 100, 100, 1]$) | $\sim 10^4$ | $10^{-5}$ | Chậm, nhanh chóng bão hòa |
| **KAN (PINN đề xuất)** | 2 tầng, độ rộng 10 ($[2, 10, 1]$) | $\sim 10^2$ | **$10^{-7}$** | Rất nhanh, scaling law dốc |

### Kết luận quan trọng:
1.  **Chính xác hơn 100 lần**: KAN đạt sai số MSE thấp hơn hai bậc độ lớn so với MLP ($10^{-7}$ so với $10^{-5}$).
2.  **Tiết kiệm tham số 100 lần**: KAN chỉ cần mạng 2 tầng độ rộng 10 (~100 tham số) thay vì 4 tầng độ rộng 100 (~10.000 tham số) của MLP.
3.  **Scaling law dốc hơn**: Đồ thị suy giảm sai số của KAN theo số lượng tham số có độ dốc lớn hơn hẳn, chứng minh khả năng xấp xỉ các nghiệm giải tích trơn vượt trội của hàm [[B-spline]].

## 3. Thảo luận và Giới hạn

*   **Tốc độ huấn luyện**: Mặc dù vượt trội về độ chính xác và số lượng tham số, hiện thực KAN hiện tại chậm hơn khoảng 10× so với MLP trong quá trình huấn luyện do chi phí tính đạo hàm tự động bậc hai ($u_{xx}, u_{yy}$) qua các hàm spline phân tán trên cạnh.
*   **Phổ nghiệm tương thích**: Trong bài toán mẫu trên, nghiệm chính xác có dạng biểu thức giải tích điều hòa trơn. Trong các bài toán PDE thực tế với nghiệm không trơn, phân nhánh hoặc có sóng xung kích (shockwaves), ranh giới ưu thế giữa KAN và MLP vẫn cần được nghiên cứu sâu hơn.
*   **Tiềm năng thay thế**: KAN mở ra triển vọng lớn trong việc thay thế MLP làm backbone cho các phương pháp toán tử nơ-ron nâng cao như Fourier Neural Operators (FNO), Physics-Informed Neural Operators (PINO) và DeepONet.

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[Multi-Layer Perceptron]]
- [[B-spline]]
- [[Grid Extension]]