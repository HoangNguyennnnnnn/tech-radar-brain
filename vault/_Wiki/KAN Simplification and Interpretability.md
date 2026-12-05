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
- Đơn giản hóa KAN
- Diễn giải KAN
- KAN Interpretability
summary: Tập hợp kỹ thuật thưa hóa L1+entropy, cắt tỉa node và biểu tượng hóa giải
  tích giúp KAN tương tác với nhà khoa học và trích xuất quy luật tự nhiên.
---

# KAN Simplification and Interpretability

**KAN Simplification and Interpretability** là tập hợp các kỹ thuật can thiệp và tinh gọn mô hình trong [[Kolmogorov-Arnold Networks (KAN)]], được thiết kế để biến các mạng nơ-ron học sâu từ dạng "hộp đen" thành các biểu diễn đồ thị trực quan và các công thức toán học giải tích tường minh ([Liu et al., 2024](https://arxiv.org/abs/2404.19756)).

Kỹ thuật này mở ra mô hình tương tác cộng tác người - máy (Human-AI Collaboration) chưa từng có trong [[Machine Learning|học máy]]: nhà khoa học có thể nhìn trực tiếp vào "bộ não" của KAN, đưa ra các giả thuyết miền (domain inductive biases), thực hiện "phẫu thuật" mô hình và thu về các định luật toán lý chính xác.

## 1. Bốn kỹ thuật đơn giản hóa cốt lõi

### 1. Thưa hóa hàm kích hoạt (Sparsification qua $L_1$ và Entropy)
Trong MLP, chuẩn $L_1$ được áp dụng trực tiếp lên ma trận trọng số tuyến tính. Trong KAN, do không có trọng số tuyến tính mà chỉ có các hàm 1 chiều $\phi(x)$, chuẩn $L_1$ của một hàm kích hoạt $\phi$ được định nghĩa là độ lớn trung bình của nó trên $N_p$ mẫu đầu vào:

$$|\phi|_1 \equiv \frac{1}{N_p} \sum_{s=1}^{N_p} |\phi(x^{(s)})|$$

Chuẩn $L_1$ của cả tầng KAN $\mathbf{\Phi}$ ($n_{\text{in}} \times n_{\text{out}}$ hàm kích hoạt):
$$|\mathbf{\Phi}|_1 \equiv \sum_{i=1}^{n_{\text{in}}} \sum_{j=1}^{n_{\text{out}}} |\phi_{i,j}|_1$$

Để tránh việc sinh ra nhiều hàm kích hoạt lặp lại hoặc phân tán mờ nhạt, bài báo đề xuất bổ sung thêm số hạng chính quy hóa entropy $S(\mathbf{\Phi})$:

$$S(\mathbf{\Phi}) \equiv - \sum_{i=1}^{n_{\text{in}}} \sum_{j=1}^{n_{\text{out}}} \frac{|\phi_{i,j}|_1}{|\mathbf{\Phi}|_1} \log \left( \frac{|\phi_{i,j}|_1}{|\mathbf{\Phi}|_1} \right)$$

Hàm mất mát tổng thể để huấn luyện KAN thưa:
$$\ell_{\text{total}} = \ell_{\text{pred}} + \lambda \left( \mu_1 \sum_{l=0}^{L-1} |\mathbf{\Phi}_l|_1 + \mu_2 \sum_{l=0}^{L-1} S(\mathbf{\Phi}_l) \right)$$
(thường chọn $\mu_1 = \mu_2 = 1$, $\lambda$ là trọng số điều khiển độ thưa).

### 2. Trực quan hóa độ trong suốt (Visualization)
Khi vẽ đồ thị KAN, độ trong suốt (alpha transparency) của mỗi cạnh nối biểu diễn hàm kích hoạt $\phi_{l,i,j}$ được đặt tỷ lệ với $\tanh(\beta A_{l,i,j})$ (với $\beta = 3$). Các hàm có độ lớn không đáng kể sẽ mờ nhạt dần và biến mất trên hình ảnh, giúp mắt người tập trung ngay lập tức vào luồng xử lý thông tin chính.

### 3. Cắt tỉa cấp node (Pruning)
Khác với cắt tỉa cạnh rời rạc, KAN thực hiện cắt tỉa ở cấp độ node. Điểm số vào (incoming score) và ra (outgoing score) của neuron thứ $i$ ở tầng $l$ được tính qua giá trị cực đại của các hàm kích hoạt liên thuộc:

$$I_{l,i} = \max_k (|\phi_{l-1,i,k}|_1), \qquad O_{l,i} = \max_j (|\phi_{l+1,j,i}|_1)$$

Một node chỉ được giữ lại nếu cả hai điểm số đều vượt qua ngưỡng $\theta$ ($I_{l,i} > \theta$ và $O_{l,i} > \theta$, mặc định $\theta = 10^{-2}$). Các node không thỏa mãn và tất cả các cạnh kết nối tới chúng sẽ bị xóa bỏ hoàn toàn.

### 4. Biểu tượng hóa hàm số (Symbolification & Snapping)
Khi người dùng nhận thấy một hàm kích hoạt học được có hình dáng của một hàm số học quen thuộc (ví dụ $\sin, \cos, \exp, x^2, \log$), KAN cung cấp lệnh:
$$\texttt{fix\_symbolic}(l, i, j, f)$$
để khóa hàm tại vị trí $(l,i,j)$ thành dạng giải tích $f$. Do hàm kích hoạt có thể bị co giãn và dịch trục, thuật toán sẽ tự động khớp 4 tham số affine $(a, b, c, d)$ qua tìm kiếm lưới và hồi quy tuyến tính:
$$y \approx c f(a x + b) + d$$
Sau khi biểu tượng hóa, mô hình có thể được huấn luyện tinh chỉnh các tham số affine còn lại, đưa sai số về cấp độ chính xác máy (machine precision) và xuất công thức biểu tượng hoàn chỉnh qua thư viện SymPy.

## 2. Quy trình Hồi quy Biểu tượng Tương tác 5 Bước

Minh họa trên bài toán mẫu $f(x,y) = \exp(\sin(\pi x) + y^2)$:
1.  **Bước 1 - Khởi tạo và Thưa hóa**: Bắt đầu từ mạng $[2, 5, 1]$, huấn luyện với hàm phạt $L_1 + \text{Entropy}$ để dập tắt 4/5 neuron ẩn không cần thiết.
2.  **Bước 2 - Tự động Cắt tỉa**: Cắt bỏ các node mờ, thu được mạng tối giản $[2, 1, 1]$.
3.  **Bước 3 - Khóa hàm giải tích (Symbolic Snapping)**: Dựa trên đồ thị, gán $\phi_{0,0,0} \to \sin$, $\phi_{0,1,0} \to x^2$, $\phi_{1,0,0} \to \exp$ (hoặc dùng hàm `suggest_symbolic`).
4.  **Bước 4 - Tinh chỉnh tham số Affine**: Huấn luyện các tham số affine đến khi loss giảm mạnh về zero.
5.  **Bước 5 - Xuất công thức giải tích**: SymPy tính toán biểu thức đầu ra chính xác $1.0 e^{1.0 y^2 + 1.0 \sin(3.14 x)}$.

## 3. Ưu thế vượt trội so với Symbolic Regression truyền thống

*   **Tính liên tục và Ổn định**: Các công cụ hồi quy biểu tượng truyền thống (như genetic programming, PySR) tìm kiếm trong không gian rời rạc, rất dễ gãy đổ (brittle) và chỉ trả về thành công hoặc thất bại mà không có trạng thái trung gian có thể gỡ lỗi. KAN tối ưu hóa gradient liên tục trong không gian hàm, đảm bảo kết quả bền vững.
*   **Học được hàm đặc biệt (Special Functions)**: Hồi quy biểu tượng không thể phát hiện các hàm đặc biệt phức tạp (như hàm Bessel $J_0(20x)$) nếu không cung cấp trước trong từ điển hàm, trong khi KAN dễ dàng xấp xỉ chính xác thông qua spline.

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn) — 1. Các hàm đặc biệt (Special Functions) và Kiểm định hình thái]]
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[B-spline]]
- [[Grid Extension]]
- [[Learnable Activation Networks]]