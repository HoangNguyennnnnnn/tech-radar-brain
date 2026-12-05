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
- Mở rộng lưới
- Fine-graining spline grids
summary: Kỹ thuật làm mịn lưới spline từng bước qua bình phương tối thiểu trong KAN,
  giúp tăng độ chính xác mà không cần huấn luyện lại từ đầu.
---

# Grid Extension

**Grid Extension** (Mở rộng lưới) là một kỹ thuật tối ưu hóa độc đáo dành riêng cho [[Kolmogorov-Arnold Networks (KAN)]], cho phép tăng độ chính xác của mô hình bằng cách làm mịn dần (fine-graining) các lưới điểm của hàm [[B-spline]] mà không cần phải huấn luyện lại mô hình từ đầu ([Liu et al., 2024](https://arxiv.org/abs/2404.19756)).

Trong khi các mạng [[Multi-Layer Perceptron|MLP]] truyền thống hoàn toàn không có khái niệm "làm mịn lưới" — muốn mở rộng quy mô (scaling up) chỉ có cách tăng độ rộng hoặc độ sâu rồi huấn luyện lại độc lập từ đầu với chi phí khổng lồ — KAN cho phép kế thừa trực tiếp tri thức từ một mạng nhỏ cấu hình thô sang một mạng lớn cấu hình mịn.

## 1. Cơ chế Toán học và Thuật toán

Giả sử một hàm 1 chiều đang được biểu diễn trên lưới thô gồm $G_1$ khoảng với các hệ số B-spline $c_i$:

$$f_{\text{coarse}}(x) = \sum_{i=0}^{G_1+k-1} c_i B_i(x)$$

Khi chuyển sang lưới mịn hơn gồm $G_2$ khoảng ($G_2 > G_1$) với các hàm cơ sở B-spline tương ứng $B'_j(x)$, hàm mục tiêu mịn là:

$$f_{\text{fine}}(x) = \sum_{j=0}^{G_2+k-1} c'_j B'_j(x)$$

Các hệ số mới $\{c'_j\}$ được khởi tạo tối ưu bằng cách cực tiểu hóa khoảng cách bình phương giữa hàm mịn mới và hàm thô cũ trên phân bố dữ liệu $p(x)$:

$$\{c'_j\} = \arg\min_{\{c'_j\}} \mathbb{E}_{x \sim p(x)} \left( \sum_{j=0}^{G_2+k-1} c'_j B'_j(x) - \sum_{i=0}^{G_1+k-1} c_i B_i(x) \right)^2$$

Bài toán này được giải bằng thuật toán bình phương tối thiểu (least squares algorithm) một cách độc lập cho tất cả các hàm spline trên các cạnh của KAN. Quá trình này diễn ra rất nhanh và không đòi hỏi tính toán gradient lan truyền ngược phức tạp.

## 2. Hiện tượng Động học Huấn luyện: Staircase Loss Curves

Khi áp dụng Grid Extension theo từng giai đoạn (ví dụ tăng dần $G \in \{3, 5, 10, 20, 50, 100, 200, \dots\}$ sau mỗi số bước huấn luyện nhất định), đường cong hàm mất mát (loss curve) thể hiện đặc tính **hình bậc thang (staircase)** rõ rệt:

1.  **Bước nhảy tụt giảm sai số**: Ngay khi lưới được làm mịn, sai số huấn luyện giảm mạnh đột ngột, sau đó dần ổn định ở mức plateau mới tốt hơn.
2.  **Đánh đổi Bias-Variance (Đường cong chữ U)**: Trên tập kiểm tra (test set), sai số RMSE ban đầu giảm dần theo quy luật scaling law, nhưng khi lưới quá mịn so với lượng dữ liệu mẫu (vượt qua ngưỡng nội suy - interpolation threshold), sai số test có thể tăng ngược trở lại do hiện tượng overfitting.
3.  **Ngưỡng nội suy lý thuyết**: Với $P$ mẫu huấn luyện và mô hình KAN có số tham số $M = C \cdot G$, điểm cực tiểu của test loss thường xảy ra quanh ngưỡng $G \approx P / C$. Ví dụ trong bài báo, với $P = 1000$ mẫu trên mạng $[2, 5, 1]$ ($15G$ tham số), ngưỡng xảy ra tại $G \approx 1000 / 15 \approx 67$, khớp sát với thực nghiệm ($G \sim 50$).

## 3. Lợi ích vượt trội so với Scaling của MLP

*   **Tốc độ và Chi phí điện toán**: Huấn luyện chuỗi KAN thông qua Grid Extension có thời gian tỷ lệ rất thuận lợi với số điểm lưới $G$, tiết kiệm tài nguyên tính toán hơn nhiều so với việc huấn luyện độc lập hàng chục mô hình MLP ở các kích cỡ khác nhau.
*   **Mô hình nhỏ tổng quát hóa tốt hơn**: Kỹ thuật này cho phép các kiến trúc KAN nhỏ (như $[2, 1, 1]$) đạt độ chính xác tương đương hoặc cao hơn các mạng lớn, đồng thời đẩy ngưỡng nội suy sang kích thước lưới lớn hơn.

## Liên quan
- [[Learnable Activation Networks]]
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[B-spline]]
- [[Kolmogorov-Arnold Representation Theorem]]
- [[KAN Simplification and Interpretability]]