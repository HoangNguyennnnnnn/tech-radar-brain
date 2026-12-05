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
- Định lý Kolmogorov-Arnold
- Kolmogorov-Arnold Theorem
- KAT
summary: Định lý toán học chứng minh mọi hàm liên tục đa biến trên miền đóng đều biểu
  diễn được qua hợp hữu hạn các hàm liên tục 1 biến và phép cộng nhị phân.
---

# Kolmogorov-Arnold Representation Theorem

**Định lý biểu diễn Kolmogorov-Arnold** (Kolmogorov-Arnold Representation Theorem - KAT, còn gọi là *Kolmogorov-Arnold theorem*) là một kết quả toán học nền tảng được thiết lập bởi Andrey Kolmogorov và Vladimir Arnold vào cuối thập niên 1950 ([Kolmogorov, 1957; Arnold, 1957](https://arxiv.org/abs/2404.19756)).

Định lý khẳng định rằng: nếu $f$ là một hàm liên tục đa biến bất kỳ xác định trên một miền đóng và bị chặn $[0,1]^n$, thì $f$ có thể được biểu diễn chính xác dưới dạng hợp hữu hạn của các hàm liên tục một biến (univariate continuous functions) và phép toán cộng nhị phân:

$$f(\mathbf{x}) = f(x_1, \dots, x_n) = \sum_{q=1}^{2n+1} \Phi_q \left( \sum_{p=1}^n \phi_{q,p}(x_p) \right)$$

Trong đó:
*   $\phi_{q,p}: [0, 1] \to \mathbb{R}$ là các hàm 1 chiều bên trong (inner functions).
*   $\Phi_q: \mathbb{R} \to \mathbb{R}$ là các hàm 1 chiều bên ngoài (outer functions).
*   Số lượng thành phần ở lớp trung gian là $2n+1$.

Biểu thức này tương ứng trực tiếp với các [[Kolmogorov-Arnold Networks (KAN)]] có hình dạng mạng $[n, 2n+1, 1]$ (hoặc $[d, 2d+1, 1]$ trong một số ký hiệu biến số khác), cấu thành một phân lớp hạn chế của KANs.

Ý nghĩa triết học sâu sắc của định lý này là: **phép toán đa biến thực sự duy nhất trong toán học là phép cộng ($+$)**, bởi mọi hàm đa biến khác đều có thể phân rã thành các hàm một biến kết hợp với phép cộng.

## 1. Lịch sử và Định kiến trong Học máy

Ban đầu, định lý này từng được kỳ vọng sẽ giải quyết triệt để bài toán [[Machine Learning|học máy]]: thay vì phải xấp xỉ một hàm phi tuyến phức tạp trong không gian đa chiều (vốn chịu ảnh hưởng nặng nề bởi Lời nguyền số chiều - Curse of Dimensionality), mô hình chỉ cần học một số lượng đa thức các hàm 1 chiều.

Tuy nhiên, các nghiên cứu toán học sau đó (đặc biệt là Vitushkin, 1964; Girosi & Poggio, 1989) đã chỉ ra rằng:
*   Các hàm 1 chiều $\phi_{q,p}$ và $\Phi_q$ thu được từ phép chứng minh định lý thường có hành vi bệnh lý (pathological behavior): chúng có thể **không khả vi, không trơn, thậm chí có tính chất fractal**.
*   Các hàm dạng này cực kỳ khó hoặc không thể tối ưu hóa và học được bằng các phương pháp số trong thực tế.

Vì lý do đó, định lý Kolmogorov-Arnold từng gần như bị "tuyên án tử" trong ngành học máy, bị coi là đúng đắn về mặt lý thuyết thuần túy nhưng vô dụng trong thực hành ứng dụng.

## 2. Tái sinh qua kiến trúc Kolmogorov-Arnold Networks (KAN)

Nghiên cứu của [Liu et al., 2024](https://arxiv.org/abs/2404.19756) đã hồi sinh định lý này cho học sâu hiện đại bằng hai đột phá:

1.  **Mở rộng độ sâu tùy ý**: Không gò bó vào cấu trúc 2 tầng nông $[n, 2n+1, 1]$ của định lý gốc, mà định nghĩa một tầng tổng quát ([[Kolmogorov-Arnold Networks (KAN)|KAN Layer]]) $\mathbf{\Phi} = \{\phi_{q,p}\}$ cho phép xếp chồng nhiều tầng ($L$ tầng), tạo thành các mạng KAN sâu và rộng tùy ý.
2.  **Tính trơn của thế giới tự nhiên**: Trong khoa học và đời sống thực tế, các hàm mục tiêu thường có cấu trúc trơn (smooth) và thành phần thưa (sparse compositional structures). Do đó, chúng ta không cần xấp xỉ trường hợp xấu nhất (pathological cases), mà có thể tìm thấy các biểu diễn Kolmogorov-Arnold trơn đẹp mắt.

## 3. Lý thuyết xấp xỉ và Định lý KAT (Theorem 2.1)

Giả sử hàm $f(\mathbf{x})$ cho phép biểu diễn KAN $L$ tầng trơn:
$$f = (\mathbf{\Phi}_{L-1} \circ \mathbf{\Phi}_{L-2} \circ \dots \circ \mathbf{\Phi}_1 \circ \mathbf{\Phi}_0)\mathbf{x}$$

Trong đó mỗi hàm 1 chiều $\Phi_{l,i,j}$ khả vi liên tục đến cấp $k+1$. Khi đó, tồn tại một xấp xỉ bằng hàm [[B-spline]] bậc $k$ trên lưới hữu hạn kích thước $G$ ($\mathbf{\Phi}_l^G$) sao cho với mọi $0 \le m \le k$, sai số xấp xỉ theo chuẩn $C^m$ thỏa mãn:

$$\|f - (\mathbf{\Phi}_{L-1}^G \circ \dots \circ \mathbf{\Phi}_0^G)\mathbf{x}\|_{C^m} \le C G^{-k-1+m}$$

Trong đó $C$ là hằng số phụ thuộc vào $f$ và cấu trúc biểu diễn của nó, nhưng **hoàn toàn độc lập với kích thước lưới $G$**.

### So sánh với Định lý Xấp xỉ Phổ quát (UAT)

| Tiêu chí | Universal Approximation Theorem (UAT) | Kolmogorov-Arnold Theorem (KAT) trong KAN |
|---|---|---|
| **Mô hình tương ứng** | Multi-Layer Perceptrons (MLPs) | Kolmogorov-Arnold Networks (KANs) |
| **Bản chất xấp xỉ** | Dùng tổ hợp tuyến tính các hàm kích hoạt cố định ở node | Học trực tiếp các hàm 1 chiều dạng spline trên cạnh |
| **Đánh giá sai số theo tham số** | Không cung cấp chặn tốc độ suy giảm sai số; số neuron $N(\epsilon)$ có thể tăng theo hàm mũ của số chiều $d$ | Cung cấp tốc độ hội tụ tường minh: sai số $\text{RMSE} \propto G^{-(k+1)}$ |
| **Hiện tượng số chiều** | Bị giới hạn bởi Curse of Dimensionality | Đánh bại Curse of Dimensionality nếu tồn tại biểu diễn phân rã trơn |
| **Neural Scaling Law** | $\alpha = (k+1)/d$ (với ReLU $k=1 \implies 2/d$, suy giảm nhanh khi $d$ lớn) | $\alpha = k + 1$ (với cubic spline $k=3 \implies \alpha = 4$, độc lập với $d$) |

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[B-spline]]
- [[Grid Extension]]
- [[Multi-Layer Perceptron]]