---
type: concept
tags:
- type/concept
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-10-14'
status: draft
source_count: 1
aliases:
- Basis Spline
- Đường cong B-spline
summary: "Họ hàm cơ sở đa thức từng đoạn có tính cục bộ, dùng làm hàm kích hoạt trên cạnh trong KAN giúp kháng quên và cho phép mở rộng lưới."
---

# B-spline

**B-spline** (Basis Spline) là họ các hàm cơ sở đa thức từng đoạn (piecewise polynomial basis functions) được sử dụng rộng rãi trong giải tích số, đồ họa máy tính và xử lý hình học để xấp xỉ các đường cong và bề mặt trơn ([De Boor, 1978](https://arxiv.org/abs/2404.19756)).

Trong kiến trúc [[Kolmogorov-Arnold Networks (KAN)]], B-spline đóng vai trò là "trái tim" tham số hóa cho các hàm kích hoạt một biến (univariate activation functions) trên các cạnh kết nối, thay thế hoàn toàn các ma trận trọng số tuyến tính cố định của [[Multi-Layer Perceptron|MLP]].

## 1. Định nghĩa và Tính chất cốt lõi

Cho một chuỗi không giảm các điểm nút (knots) trên đoạn $[a, b]$:
$$t_{-k} \le \dots \le t_{-1} \le t_0 = a < t_1 < \dots < t_G = b \le t_{G+1} \le \dots \le t_{G+k}$$

Một hàm spline bậc $k$ trên $G$ khoảng lưới ($G+1$ điểm lưới) được biểu diễn dưới dạng tổ hợp tuyến tính của $G + k$ hàm cơ sở B-spline $B_i(x)$:

$$\text{spline}(x) = \sum_{i=0}^{G+k-1} c_i B_i(x)$$

Trong đó $c_i$ là các hệ số có thể huấn luyện (learnable coefficients).

### Các tính chất hình học và giải tích quan trọng:
1.  **Tính giá trị cục bộ (Local Compact Support)**: Mỗi hàm cơ sở $B_i(x)$ chỉ có giá trị khác không trong phạm vi $k+1$ khoảng nút liên tiếp: $[t_{-k+i}, t_{i+1}]$, và triệt tiêu hoàn toàn bên ngoài miền này.
2.  **Tính phân hoạch đơn vị (Partition of Unity)**: $\sum_i B_i(x) = 1$ và $B_i(x) \ge 0$ với mọi $x \in [a, b]$.
3.  **Độ trơn (Smoothness)**: B-spline bậc $k$ có đạo hàm liên tục đến cấp $k-1$ tại các điểm nút trong trường hợp các nút không trùng lặp. Trong KAN, bậc mặc định thường là **cubic B-spline ($k=3$)**, đảm bảo độ trơn cấp $C^2$.

## 2. Vai trò trong KAN

KAN khai thác B-spline để tạo nên sự cân bằng hoàn hảo giữa bậc tự do ngoài (external DOFs) và bậc tự do trong (internal DOFs):

*   **Hàm kích hoạt kết hợp dạng phần dư**:
    $$\phi(x) = w_b \, \text{silu}(x) + w_s \sum_{i} c_i B_i(x)$$
    Việc cộng thêm hàm cơ sở $\text{silu}(x)$ giúp đảm bảo tín hiệu lan truyền ổn định khi khởi tạo (residual connection), trong khi spline tinh chỉnh hình dạng phi tuyến chi tiết.
*   **Cơ chế cập nhật lưới động (Dynamic Grid Update)**: Vì B-spline được định nghĩa trên miền bị chặn $[a, b]$, trong quá trình lan truyền ngược, các giá trị kích hoạt có thể trôi ra ngoài phạm vi ban đầu. KAN tự động cập nhật phân bố điểm lưới theo dải phân bố thực tế của dữ liệu kích hoạt đầu vào.

## 3. Kháng quên thảm khốc nhờ tính cục bộ

Trong mạng MLP thông thường, các hàm kích hoạt toàn cục như ReLU, GELU hay SiLU khiến cho mỗi mẫu dữ liệu huấn luyện mới đều có thể làm thay đổi trọng số và lan truyền sự xáo trộn ra toàn bộ không gian biểu diễn, dẫn đến hiện tượng [[Catastrophic Forgetting]].

Ngược lại, do tính cục bộ của B-spline:
*   Một mẫu dữ liệu tại vị trí $x$ chỉ kích hoạt tối đa $k+1$ hàm cơ sở lân cận ($B_i(x) \ne 0$).
*   Gradient chỉ cập nhật trực tiếp tập nhỏ các hệ số $c_i$ tương ứng với vùng lân cận đó.
*   Các vùng không gian dữ liệu xa xôi hoàn toàn không bị ảnh hưởng, cho phép KAN duy trì tri thức cũ một cách tự nhiên trong học liên tục (continual learning).

## 4. Chuyển đổi độ phân giải qua Grid Extension

B-spline cho phép chuyển đổi mượt mà biểu diễn giữa các độ mịn lưới khác nhau:
$$\{c'_j\} = \arg\min_{\{c'_j\}} \mathbb{E}_{x} \left( \sum_j c'_j B'_j(x) - \sum_i c_i B_i(x) \right)^2$$
Nhờ đó, KAN có thể thực hiện kỹ thuật [[Grid Extension]], gia tăng tham số và độ chính xác từng bước mà không phải huấn luyện lại từ đầu.

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[Kolmogorov-Arnold Representation Theorem]]
- [[Grid Extension]]
- [[Catastrophic Forgetting]]
