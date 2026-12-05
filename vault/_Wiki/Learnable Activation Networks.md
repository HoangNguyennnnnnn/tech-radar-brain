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
- LAN
- Learnable Activation Network
- Mạng kích hoạt học được
summary: 'Kiến trúc trung gian giữa MLP và KAN: giữ ma trận trọng số trên cạnh nhưng
  dùng hàm kích hoạt spline học được tại các nút.'
---

# Learnable Activation Networks

**Learnable Activation Networks (LAN)** (hoặc *LANs*, *Mạng kích hoạt học được*) là một kiến trúc mạng nơ-ron trung gian nằm giữa [[Multi-Layer Perceptron|Multi-Layer Perceptrons (MLP)]] truyền thống và [[Kolmogorov-Arnold Networks (KAN)]], được đề xuất nhằm phân tích độc lập (ablation study) hai yếu tố cải tiến chính của KAN ([Liu et al., 2024](https://arxiv.org/abs/2404.19756)).

Kiến trúc KAN sở hữu hai điểm khác biệt cốt lõi so với MLP:
1.  Hàm kích hoạt có thể học (learnable) thay vì cố định (fixed).
2.  Hàm kích hoạt đặt trên các cạnh (edges) thay vì trên các nút (nodes).

Để bóc tách xem yếu tố nào mang lại ưu thế, nhóm tác giả thiết kế LAN: **mạng vẫn giữ ma trận trọng số tuyến tính trên các cạnh và đặt hàm kích hoạt trên các nút (như MLP), nhưng các hàm kích hoạt tại nút được tham số hóa bằng [[B-spline]] để có thể học được (như KAN)**.

## 1. Cấu trúc và Số lượng Tham số

Với một mạng LAN có độ rộng $N$, độ sâu $L$ và số điểm lưới spline $G$:
*   Các ma trận trọng số tuyến tính tiêu tốn: $N^2 L$ tham số.
*   Các hàm kích hoạt spline đặt tại $N$ node trên $L$ tầng tiêu tốn: $N L G$ tham số.
*   **Tổng số tham số**:
    $$\mathcal{O}(N^2 L + N L G)$$
    hoặc viết theo công thức chi tiết:
    $$N^{2}L + NLG$$

Vì trong thực tế số khoảng lưới $G \ll N$, đại lượng $N L G \ll N^2 L$, chi phí tham số bổ sung của LAN so với MLP chuẩn là không đáng kể (thường chỉ tăng thêm khoảng 3–5% tham số, ví dụ với $G=5$ và $N=128$ làm tăng số tham số thêm khoảng $\frac{G}{N} = \frac{5}{128} \approx 4\%$).

## 2. So sánh Toàn diện: KAN vs. LAN vs. MLP

| Đặc tính | MLP | LAN (Learnable Activation Network) | KAN (Kolmogorov-Arnold Network) |
|---|---|---|---|
| **Vị trí hàm kích hoạt** | Tại các nút (nodes) | Tại các nút (nodes) | Trên các cạnh (edges) |
| **Tính chất hàm kích hoạt** | Cố định (ReLU, SiLU, Tanh, Sine) | Có thể học (parametrized as B-spline) | Có thể học (parametrized as B-spline) |
| **Trọng số tuyến tính** | Có ma trận $\mathbf{W}$ ($N^2$ mỗi tầng) | Có ma trận $\mathbf{W}$ ($N^2$ mỗi tầng) | **Hoàn toàn không có ma trận $\mathbf{W}$** |
| **Scaling tham số kích hoạt** | Cố định (0 tham số) | Tỷ lệ tuyến tính theo độ rộng: $\mathcal{O}(N)$ | Tỷ lệ bậc hai theo độ rộng: $\mathcal{O}(N^2)$ |
| **Khả năng mở rộng (Scale)** | Rất dễ scale lớn nhờ ma trận dense | Scale tốt hơn KAN, đơn giản hơn về mặt khái niệm, tính toán theo lô nhanh | Chậm hơn ~10× do phân tán hàm trên cạnh |
| **Khả năng diễn giải** | Kém (hộp đen) | Kém (ma trận $\mathbf{W}$ phá hủy tính minh bạch, kém giải thích do sự tồn tại của các trọng số tạo ra nhiều bậc tự do, ít bị ràng buộc hơn) | **Rất cao** (trực quan, chuyển thành công thức) |
| **Độ chính xác** | Cơ bản | Cao hơn MLP, nhưng thấp hơn KAN | **Tối ưu nhất** trên các bài toán toán lý |

## 3. Khám phá về Khả năng Diễn giải (Interpretability Insight)

Một phát hiện thực nghiệm quan trọng trong bài báo là: **LAN kém khả năng diễn giải hơn KAN rất nhiều**, dù cả hai đều dùng spline có thể học:
*   Sự tồn tại của các ma trận trọng số tuyến tính $\mathbf{W}$ tạo ra quá nhiều bậc tự do dư thừa (too many unconstrained degrees of freedom), khiến các hàm kích hoạt tại node không thể hội tụ về các dạng hàm giải tích có ý nghĩa.
*   Kết quả này khẳng định rằng: **việc loại bỏ hoàn toàn ma trận trọng số tuyến tính và chuyển hàm kích hoạt sang các cạnh kết nối (như KAN) là điều kiện tiên quyết để đạt được khả năng diễn giải biểu tượng**.

## 4. Ứng dụng: Cải thiện Biểu diễn Ảnh (Implicit Neural Representation)

Mặc dù kém KAN về khả năng diễn giải, LAN lại có ưu thế lớn là **có thể khởi tạo trực tiếp từ một mô hình MLP đã được huấn luyện trước (pretrained MLP)** rồi tinh chỉnh tiếp bằng cách mở khóa các hàm kích hoạt spline:
*   Trong bài toán Implicit Neural Representation (biểu diễn ảnh 2D dưới dạng trường liên tục tọa độ $(x, y) \to \text{pixel}$), kiến trúc SIREN sử dụng hàm kích hoạt $\sin$ cố định.
*   Bằng cách chuyển đổi SIREN sang LAN với hàm cơ sở $\phi(x) = \sin(x) + \text{spline}(x)$ và $G=5$ (với cấu trúc mạng `[2,128,128,128,128,128,1]` và tăng thêm chỉ ~4% tham số), mô hình đạt chỉ số PSNR (Peak Signal-to-Noise Ratio) cao hơn rõ rệt so với MLP thuần túy nhờ khả năng tinh chỉnh các hàm kích hoạt.

## Liên quan
- [[Grid Extension]]
- [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn) — 1. Các hàm đặc biệt (Special Functions) và Kiểm định hình thái]]
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[Multi-Layer Perceptron]]
- [[B-spline]]
- [[KAN Simplification and Interpretability]]