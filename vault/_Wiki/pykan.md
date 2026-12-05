---
type: entity
tags:
- type/entity
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- pykan library
- Thư viện pykan
summary: Gói thư viện PyTorch mã nguồn mở chính thức hiện thực hóa kiến trúc Kolmogorov-Arnold
  Networks (KAN) của nhóm tác giả MIT/Caltech.
---

# pykan

**pykan** là gói thư viện mã nguồn mở chính thức hiện thực hóa kiến trúc [[Kolmogorov-Arnold Networks (KAN)]] bằng Python và PyTorch, do nhóm tác giả tại MIT và Caltech phát triển ([Liu et al., 2024](https://arxiv.org/abs/2404.19756)).

*   **Repository GitHub**: [https://github.com/KindXiaoming/pykan](https://github.com/KindXiaoming/pykan)
*   **Cài đặt**: `pip install pykan`

## 1. Các Tính năng Cốt lõi (Core Functionalities)

Thư viện cung cấp API hướng đối tượng trực quan, hỗ trợ đầy đủ quy trình huấn luyện, cắt tỉa và tương tác suy luận biểu tượng:

| Phương thức API | Ý nghĩa và Mô tả chức năng |
|---|---|
| `model.train(dataset)` | Huấn luyện mô hình KAN trên tập dữ liệu với các bộ tối ưu hóa (mặc định L-BFGS hoặc Adam). |
| `model.plot()` | Trực quan hóa kiến trúc mạng KAN, tự động gán độ trong suốt (transparency) tỷ lệ với độ lớn kích hoạt $\tanh(\beta A)$ để làm nổi bật luồng tính toán chính. |
| `model.prune()` | Tự động cắt tỉa các node không quan trọng dựa trên ngưỡng điểm vào/ra $I_{l,i}, O_{l,i} < \theta$ (mặc định $\theta = 10^{-2}$). |
| `model.fix_symbolic(l, i, j, fun)` | Khóa cứng hàm kích hoạt tại cạnh $(l, i, j)$ thành hàm giải tích `fun` (ví dụ: `'sin'`, `'cos'`, `'exp'`, `'x^2'`), tự động khớp các hệ số affine $y \approx cf(ax+b)+d$. |
| `model.suggest_symbolic(l, i, j)` | Phân tích giá trị số của hàm kích hoạt và đề xuất danh sách các hàm biểu tượng phù hợp nhất kèm sai số tương ứng. |
| `model.auto_symbolic()` | Tự động áp dụng hàm biểu tượng đứng đầu từ `suggest_symbolic` cho toàn bộ các cạnh trong mạng. |
| `model.symbolic_formula()` | Trích xuất và in ra biểu thức toán học giải tích đóng hoàn chỉnh của mạng nơ-ron thông qua thư viện SymPy. |

## 2. Kỹ thuật Triển khai Số học

*   **Tham số hóa hàm kích hoạt**: Mỗi hàm trên cạnh được biểu diễn bằng tổng của hàm kích hoạt cơ sở $\text{SiLU}(x)$ và tổ hợp đa thức [[B-spline]] bậc $k=3$ với các trọng số $w_b, w_s$ và vector hệ số $c_i$.
*   **Cập nhật lưới động (Dynamic Grid Update)**: Theo dõi giá trị kích hoạt đầu vào thực tế trong quá trình huấn luyện và tái phân bố lại các điểm lưới để thích ứng với miền giá trị trôi dạt.
*   **Tích hợp thuật toán [[Grid Extension]]**: Cung cấp hàm chuyển đổi biểu diễn từ lưới thô sang lưới mịn mà không cần huấn luyện lại từ đầu.

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn) — 1. Các hàm đặc biệt (Special Functions) và Kiểm định hình thái]]
- [[Kolmogorov-Arnold Networks (KAN)]]
- [[KAN Simplification and Interpretability]]
- [[B-spline]]
- [[Grid Extension]]