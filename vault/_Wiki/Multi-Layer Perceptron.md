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
- MLP
- Perceptron đa tầng
- Feedforward Neural Network
summary: Khối kiến trúc nơ-ron nền tảng xen kẽ biến đổi tuyến tính ma trận trọng số
  và hàm kích hoạt cố định ở node, bị so sánh trực tiếp với KAN.
---

# Multi-Layer Perceptron

**Multi-Layer Perceptron (MLP)** (Perceptron đa tầng), hay còn gọi là mạng nơ-ron truyền thẳng kết nối đầy đủ (fully-connected feedforward neural network), là một trong những khối kiến trúc nền tảng và lâu đời nhất của học sâu ([Rumelhart et al., 1986; Cybenko, 1989](https://arxiv.org/abs/2404.19756)).

Kiến trúc chuẩn của MLP bao gồm sự xen kẽ giữa các phép biến đổi afin tuyến tính (ma trận trọng số $\mathbf{W}$) và các hàm kích hoạt phi tuyến cố định đặt tại các nút ($\sigma$):

$$\text{MLP}(\mathbf{x}) = (\mathbf{W}_{L-1} \circ \sigma \circ \mathbf{W}_{L-2} \circ \sigma \circ \dots \circ \mathbf{W}_1 \circ \sigma \circ \mathbf{W}_0)\mathbf{x}$$

Cơ sở toán học cho sức mạnh của MLP dựa trên Định lý Xấp xỉ Phổ quát (Universal Approximation Theorem - UAT).

## 1. Những Hạn chế Nội tại của MLP

Dù là thành phần mặc định trong hầu hết các mô hình học máy hiện đại (ví dụ, trong kiến trúc [[Transformer (deep learning)|Transformer]], MLP tiêu tốn phần lớn tham số không nhúng - non-embedding parameters), MLP tồn tại nhiều nhược điểm lớn:

1.  **Lời nguyền số chiều (Curse of Dimensionality)**: Định lý UAT chỉ đảm bảo tồn tại một số lượng neuron đủ lớn để đạt độ sai số $\epsilon$, nhưng số lượng tham số cần thiết có thể tăng theo hàm mũ của số chiều không gian đầu vào $d$. Tốc độ suy giảm sai số (neural scaling law) của MLP bị chặn bởi $\alpha = (k+1)/d$ (với ReLU $k=1 \implies \alpha = 2/d$).
2.  **Khả năng diễn giải kém (Black-box)**: Các ma trận trọng số $\mathbf{W}$ phân tán tri thức ra toàn bộ không gian tham số dense. Việc giải thích cơ chế nội tại của MLP đòi hỏi các công cụ phân tích post-hoc (như gradient attribution, SHAP, integrated gradients) mà không thể trực quan hóa trực tiếp từ kiến trúc.
3.  **Hiện tượng Quên thảm khốc ([[Catastrophic Forgetting]])**: Do các hàm kích hoạt phổ biến (ReLU, GELU, Tanh) mang tính chất toàn cục (global support), việc huấn luyện trên một phân bố dữ liệu mới sẽ làm xáo trộn toàn bộ trọng số, xóa sạch tri thức đã học trước đó.
4.  **Kém hiệu quả khi xấp xỉ hàm giải tích 1 chiều**: Khi gặp các hàm hợp chứa hàm siêu việt (như $\exp, \sin$), MLP dùng ReLU cần rất nhiều tầng và neuron đa thức từng đoạn để xấp xỉ, dẫn đến sai số hội tụ chậm.

## 2. So sánh Kiến trúc với KAN

Nghiên cứu của [Liu et al., 2024](https://arxiv.org/abs/2404.19756) đã đặt [[Kolmogorov-Arnold Networks (KAN)]] làm đối trọng trực tiếp với MLP:

| Tiêu chí | Multi-Layer Perceptron (MLP) | Kolmogorov-Arnold Network (KAN) |
|---|---|---|
| **Cạnh kết nối** | Trọng số tuyến tính cố định ($w \cdot x$) | Hàm kích hoạt khả vi có thể học ($\phi(x)$ dạng [[B-spline]]) |
| **Nút neuron** | Áp dụng hàm phi tuyến cố định $\sigma(\sum z_i)$ | Chỉ thực hiện phép cộng tín hiệu $\sum \tilde{x}_i$ |
| **Cấu trúc tham số** | Tách rời biến đổi tuyến tính $\mathbf{W}$ và phi tuyến $\sigma$ | Tích hợp toàn bộ vào ma trận hàm $\mathbf{\Phi}$ trên cạnh |
| **Số tham số** | $\mathcal{O}(N^2 L)$ | $\mathcal{O}(N^2 L G)$ (với $G$ là số khoảng lưới spline) |
| **Quy mô mạng cần thiết** | Cần $N$ rất lớn để đạt độ chính xác cao | Chỉ cần $N$ rất nhỏ nhờ độ biểu đạt mạnh của spline |
| **Tốc độ huấn luyện** | Rất nhanh, tối ưu hóa ma trận GPU tuyệt đối | Chậm hơn ~10× do tính phân tán của các hàm spline |

Để tìm hiểu biến thể trung gian kết hợp ma trận tuyến tính của MLP với hàm kích hoạt có thể học, xem thêm [[Learnable Activation Networks]].

## Liên quan
- [[Multi-Layer Perceptrons (MLP)]]
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[Learnable Activation Networks]]
- [[Kolmogorov-Arnold Representation Theorem]]
- [[Catastrophic Forgetting]]
- [[Transformer (deep learning)]]