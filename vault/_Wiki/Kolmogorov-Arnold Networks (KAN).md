---
type: concept
tags:
- type/concept
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- KAN
- Kolmogorov-Arnold Network
- Mạng Kolmogorov-Arnold
summary: 'Kiến trúc mạng nơ-ron thay thế MLP dựa trên định lý Kolmogorov-Arnold: không
  có trọng số tuyến tính, hàm kích hoạt spline học được đặt trên cạnh kết nối.'
---

# Kolmogorov-Arnold Networks (KAN)

**Kolmogorov-Arnold Networks (KAN)** là một họ kiến trúc mạng nơ-ron sâu được lấy cảm hứng từ Định lý biểu diễn Kolmogorov-Arnold ([[Kolmogorov-Arnold Representation Theorem]]), được đề xuất như một giải pháp thay thế đầy triển vọng cho Perceptron đa tầng ([[Multi-Layer Perceptrons (MLP)|Multi-Layer Perceptrons]] - [[Multi-Layer Perceptron|MLP]]) ([Liu et al., 2024](https://arxiv.org/abs/2404.19756)).

Trong khi MLP truyền thống đặt các hàm kích hoạt phi tuyến cố định tại các nút (node hay "neuron") và các trọng số tuyến tính có thể học trên các cạnh, KAN đảo ngược hoàn toàn thiết kế này: **KAN không có ma trận trọng số tuyến tính nào**, thay vào đó mỗi tham số trọng số được thay thế bằng một hàm kích hoạt 1 chiều có thể học (learnable 1D univariate function) đặt trên các cạnh (edges), và các node chỉ thực hiện phép cộng tín hiệu đơn giản.

Mã nguồn của KAN có sẵn tại `https://github.com/KindXiaoming/pykan` và có thể cài đặt qua `pip install pykan`.

## 1. So sánh cốt lõi: KAN vs. MLP

| Đặc tính | Multi-Layer Perceptron (MLP) | Kolmogorov-Arnold Network (KAN) |
|---|---|---|
| **Cơ sở lý thuyết** | Universal Approximation Theorem (UAT) | Kolmogorov-Arnold Representation Theorem (KAT) |
| **Vị trí phi tuyến** | Tại các nút (nodes / neurons) | Trên các cạnh kết nối (edges / weights) |
| **Bản chất cạnh** | Trọng số tuyến tính cố định ($w \cdot x$) | Hàm univariate khả vi có thể học ($\phi(x)$) |
| **Phép toán tại nút** | Tổng tuyến tính kèm hàm kích hoạt cố định ($\sigma(\sum w_i x_i)$) | Phép cộng thuần túy ($\sum \tilde{x}_i$, không kích hoạt phi tuyến) |
| **Bậc tự do (DOFs)** | Chỉ có bậc tự do ngoài (external DOFs - liên kết đồ thị) | Cả bậc tự do ngoài (external) lẫn bậc tự do trong (internal DOFs - spline grids) |
| **Scaling law (lý thuyết)** | Phụ thuộc số chiều $d$: $\alpha = (k+1)/d$ (chịu Curse of Dimensionality) | Độc lập số chiều dữ liệu: $\alpha = k + 1$ (với cubic spline $k=3 \implies \alpha=4$) |
| **Tốc độ huấn luyện** | Rất nhanh, tối ưu hóa ma trận song song theo batch | Hiện tại chậm hơn ~10× do tính chất các hàm spline phân tán trên cạnh |
| **Khả năng diễn giải** | "Hộp đen", cần công cụ post-hoc feature attribution | Rất trực quan; tương tác trực tiếp với con người qua đồ thị và biểu thức đại số |
| **Catastrophic Forgetting**| Nghiêm trọng do kích hoạt toàn cục (global activation) | Kháng quên tự nhiên nhờ tính cục bộ của B-spline bases |

## 2. Kiến trúc KAN tổng quát (Deep KAN Layer)

Định lý Kolmogorov-Arnold nguyên bản chỉ tương ứng với mạng 2 tầng có cấu trúc $[n, 2n+1, 1]$. Đóng góp mang tính đột phá của tác giả là tổng quát hóa biểu diễn này thành mạng có độ sâu và độ rộng tùy ý thông qua khái niệm **KAN Layer**:

Một KAN layer với đầu vào $n_{\text{in}}$ chiều và đầu ra $n_{\text{out}}$ chiều được định nghĩa là một ma trận các hàm 1 chiều:

$$\mathbf{\Phi} = \{\phi_{q,p}\}, \quad p=1,2,\dots,n_{\text{in}}, \quad q=1,2,\dots,n_{\text{out}}$$

Với cấu trúc mạng gồm $L$ tầng có số node tương ứng $[n_0, n_1, \dots, n_L]$, tín hiệu kích hoạt của neuron thứ $j$ ở tầng $l+1$ là tổng các tín hiệu qua cạnh từ tầng $l$:

$$x_{l+1,j} = \sum_{i=1}^{n_l} \tilde{x}_{l,j,i} = \sum_{i=1}^{n_l} \phi_{l,j,i}(x_{l,i}), \qquad j=1,\dots,n_{l+1}$$

Dưới dạng ma trận hàm:
$$\mathbf{x}_{l+1} = \mathbf{\Phi}_l \, \mathbf{x}_l$$

Toàn bộ mạng KAN $L$ tầng là phép hợp của $L$ ma trận hàm kích hoạt:
$$\text{KAN}(\mathbf{x}) = (\mathbf{\Phi}_{L-1} \circ \mathbf{\Phi}_{L-2} \circ \dots \circ \mathbf{\Phi}_1 \circ \mathbf{\Phi}_0) \mathbf{x}$$

Tất cả các phép toán trên đều khả vi liên tục, cho phép huấn luyện mô hình hoàn toàn bằng thuật toán lan truyền ngược (backpropagation).

## 3. Tham số hóa hàm kích hoạt (B-spline + Residual)

Để tối ưu hóa ổn định hàm kích hoạt trên cạnh $\phi(x)$, KAN sử dụng kỹ thuật kết hợp dạng phần dư:

$$\phi(x) = w_b b(x) + w_s \text{spline}(x)$$

Trong đó:
*   $b(x) = \text{silu}(x) = \frac{x}{1 + e^{-x}}$ đóng vai trò hàm cơ sở (basis function), tương tự residual connection.
*   $\text{spline}(x) = \sum_i c_i B_i(x)$ là tổ hợp tuyến tính của các hàm cơ sở B-spline bậc $k$ (mặc định $k=3$ - cubic B-splines) với các hệ số $c_i$ có thể huấn luyện.
*   $w_b$ và $w_s$ là các hệ số co giãn có thể học để điều chỉnh biên độ đóng góp.

### Số lượng tham số
Với mạng có độ sâu $L$, độ rộng đồng đều $N$, spline bậc $k$ trên $G$ khoảng lưới (grid intervals, tương ứng $G+1$ điểm lưới), tổng số tham số xấp xỉ:

$$\mathcal{O}(N^2 L (G + k)) \sim \mathcal{O}(N^2 L G)$$

Dù có thêm thừa số $G$ so với $\mathcal{O}(N^2 L)$ của MLP, KAN thường chỉ cần $N$ nhỏ hơn rất nhiều lần so với MLP để đạt cùng độ chính xác, qua đó tiết kiệm tham số tổng thể và tăng khả năng tổng quát hóa.

## 4. Các kỹ thuật then chốt

1.  **Mở rộng lưới ([[Grid Extension]])**: Huấn luyện KAN thô với số điểm lưới nhỏ ($G$ nhỏ) trước, sau đó nội suy và tinh chỉnh sang lưới mịn hơn ($G$ lớn) thông qua bài toán bình phương tối thiểu (least squares). Nhờ đó, KAN tránh được việc phải huấn luyện lại từ đầu mô hình lớn, tạo nên đường cong hàm mất mát dạng bậc thang (staircase loss curves). Việc mở rộng lưới được thực hiện độc lập cho tất cả các spline trong một KAN, khởi tạo các tham số $c^{\prime}_{j}$ bằng cách tối thiểu hóa khoảng cách giữa $f_{\text{fine}}(x)$ và $f_{\text{coarse}}(x)$:
    $$\{c_{j}^{\prime}\}=\underset{\{c_{j}^{\prime}\}}{\text{argmin}}\ \mathop{\mathbb{E}}_{x\sim p(x)}\left(\sum_{j=0}^{G_{2}+k-1}c_{j}^{\prime}B_{j}^{\prime}(x)-\sum_{i=0}^{G_{1}+k-1}c_{i}B_{i}(x)\right)^{2}$$
2.  **Đơn giản hóa và Diễn giải ([[KAN Simplification and Interpretability]])**:
    *   *Thưa hóa (Sparsification)*: Kết hợp chuẩn $L_1$ của các hàm kích hoạt và hàm entropy $S(\mathbf{\Phi})$ để dập tắt các cạnh dư thừa. Mục tiêu huấn luyện tổng quát $\ell_{\text{total}}$ bao gồm tổn thất dự đoán $\ell_{\text{pred}}$ cộng với chính quy hóa L1 và entropy của tất cả các lớp KAN:
        $$\ell_{\text{total}}=\ell_{\text{pred}}+\lambda\left(\mu_{1}\sum_{l=0}^{L-1}\left|\mathbf{\Phi}_{l}\right|_{1}+\mu_{2}\sum_{l=0}^{L-1}S(\mathbf{\Phi}_{l})\right)$$
    *   *Cắt tỉa (Pruning)*: KAN thực hiện cắt tỉa ở cấp độ nút (node level) thay vì cấp độ cạnh, loại bỏ các node có incoming score $I_{l,i}$ và outgoing score $O_{l,i}$ nhỏ hơn ngưỡng mặc định $\theta = 10^{-2}$. Khi trực quan hóa, độ trong suốt của hàm kích hoạt $\phi_{l,i,j}$ được thiết lập tỷ lệ với $\tanh(\beta A_{l,i,j})$ với $\beta=3$.
    *   *Biểu tượng hóa (Symbolification)*: Khớp hàm số học giải tích ($cf(ax+b)+d$) từ các hàm spline học được thông qua iterative grid search và linear regression để biến mạng nơ-ron thành công thức toán học minh bạch. Các tiện ích hỗ trợ bao gồm `model.fix_symbolic(l,i,j,fun)`, `model.suggest_symbolic(l,i,j)` và `model.auto_symbolic()`.
3.  **Kháng quên thảm khốc ([[Catastrophic Forgetting]])**: Do các hàm cơ sở B-spline có giá trị khác không chỉ trên một khoảng cục bộ ($[t_{-k+i}, t_{i+1}]$), việc cập nhật mẫu dữ liệu mới chỉ tác động đến các hệ số spline lân cận, bảo toàn tri thức tại các vùng phân bố khác đã học nhờ tính dẻo cục bộ (local plasticity).
4.  **Học không giám sát (Unsupervised Learning)**: Chuyển bài toán khám phá khoa học $f(x_1, \dots, x_d) \approx 0$ thành học có giám sát bằng cách định nghĩa mẫu dương từ dữ liệu thực và mẫu âm tạo ra bằng cách hoán vị ngẫu nhiên mỗi đặc trưng, kết hợp với hàm Gaussian $\sigma(x) = \exp(-\frac{x^2}{2w^2})$ có độ rộng $w$ nhỏ để KAN xác định các nhóm biến phụ thuộc.

## 5. Kết quả thực nghiệm chính

*   **Độ chính xác và Neural Scaling Laws**: KAN đạt số mũ suy giảm sai số $\alpha \approx 4$ (khớp lý thuyết $\alpha = k+1$), vượt trội hoàn toàn so với MLP vốn nhanh chóng bão hòa và chịu ảnh hưởng của Lời nguyền đa chiều (Curse of Dimensionality - COD).
*   **Giải phương trình đạo hàm riêng ([[Physics-Informed Neural Networks|PINN]])**: Trên phương trình Poisson 2D, KAN 2 tầng độ rộng 10 đạt độ chính xác cao hơn 100 lần ($10^{-7}$ so với $10^{-5}$ MSE) với số tham số ít hơn 100 lần so với MLP 4 tầng độ rộng 100.
*   **Khoa học tự nhiên (AI + Science)**:
    *   *Toán học (Lý thuyết nút - Knot theory)*: KAN kiến trúc $[17,1,14]$ ($G=3, k=3$, khoảng $200$ tham số) đạt độ chính xác test $81.6\%$ trong dự đoán signature của knot (vượt trội MLP). KAN xác định signature phụ thuộc chủ yếu vào $\mu_{r}$, và trong chế độ học không giám sát với mạng $[18,1,1]$, KAN đã tái khám phá mối quan hệ $V = \mu_{r}\lambda$ giữa cusp volume $V$, real part of meridinal translation $\mu_{r}$ và longitudinal translation $\lambda$, cũng như cận trên $2r$ cho $g_{r}$ (real part of short geodesic).
    *   *Vật lý chất ngưng tụ*: Trích xuất chính xác ranh giới chuyển pha định vị Anderson (Anderson localization mobility edges) dưới dạng biểu thức hàm 1D trong các mô hình:
        *   *Mosaic model (MM)*: $g(\lambda,E) \equiv \lambda - |f_{\kappa}(E)| = 0$.
        *   *Generalized Aubry-André model (GAAM)*: Biểu thức dạng đóng $\alpha E = 2(t-\lambda)$ với order parameter $g(\alpha,E,\lambda,\phi) = \alpha E + 2(\lambda-1)$.
        *   *Modified Aubry-André model (MAAM)*: Biên di động cho bởi biểu thức dạng đóng $\lambda\cosh(p) = E+t = E+t_{1}\exp(p)$.

## 6. Hạn chế và Hướng phát triển

*   **Nút thắt tốc độ (10× slower)**: Do các hàm kích hoạt khác nhau trên từng cạnh không thể tận dụng phép nhân ma trận đồng nhất theo lô lớn như MLP. Hướng giải quyết đề xuất: gom nhóm hàm kích hoạt ("multi-head" KAN), hiện thực kernel GPU chuyên biệt.
*   **Mạng LANs ([[Learnable Activation Networks]])**: Một biến thể trung gian đặt hàm kích hoạt có thể học trên các nút thay vì trên cạnh, giúp giữ lại cấu trúc ma trận của MLP nhưng giảm tính diễn giải so với KAN.
*   **Các hướng phát triển khác**: Thay thế MLP bằng KAN trong Deep Ritz Method, PINNs, Fourier Neural operator, PINOs, DeepONet, đề xuất **"Kansformers"** thay thế MLP trong kiến trúc transformers, sử dụng radial basis functions hoặc các local kernels khác, và áp dụng chiến lược lưới thích nghi (adaptive grid strategies).

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn)]]
- [[Kolmogorov-Arnold Representation Theorem]]
- [[B-spline]]
- [[Grid Extension]]
- [[KAN Simplification and Interpretability]]
- [[Learnable Activation Networks]]
- [[Catastrophic Forgetting]]
- [[Multi-Layer Perceptron]]
- [[Physics-Informed Neural Networks]]
- [[pykan]]