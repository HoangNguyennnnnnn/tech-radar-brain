---
source_count: 1
sources:
- '[[2026-06-21_AI_without_networks|2026-06-21 AI without networks]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Động lực học Hành vi Tập thể và Mô hình Cá nhân Hilbert
*(Type: Mô hình sinh học & Hệ thống đa tác nhân; Aliases: Collective behavior application, robot fish model, rummy-nose tetra model)*

Động lực học Hành vi Tập thể và Mô hình Cá nhân Hilbert ứng dụng [[Hilbert Kernel Estimator và Khung sinh khối Không mạng]] để mô hình hóa và dự đoán quỹ đạo bơi lội của các nhóm cá nhỏ mà không cần huấn luyện mạng nơ-ron tốn kém tài nguyên.

## Cấu hình Thực nghiệm và Thông số Đấu trường
Trong các thí nghiệm về hành vi tập thể, cá hồng nhăn (rummy-nose tetra) trưởng thành có chiều thân điển hình từ $3 - 3.5$ cm. Các thí nghiệm được thực hiện trong một **đấu trường hình tròn có bán kính $R = 25$ cm** (tương ứng với **đường kính 50 cm**). 
- Dữ liệu cho $N = 2$ cá gồm 2.6 giờ qua 18 thí nghiệm.
- Dữ liệu cho $N = 5$ cá gồm 9.4 giờ qua 20 thí nghiệm.
- Tất cả quỹ đạo được lấy mẫu lại từ 30 FPS với bước thời gian $\Delta t = 0.1$ s, kết hợp làm mượt Gaussian với cửa sổ 0.15 s.
- Chiều của véc-tơ đầu vào và dữ liệu được tính theo công thức:
\[ d = 2N(M + 2) \]

## So sánh Quan sát Giữa Cá Thật và Tác nhân Hilbert ($N = 2$ và $N = 5$)
| Đại lượng quan sát | Thật ($N = 2$) | Tác nhân Hilbert ($N = 2$) | Thật ($N = 5$) | Tác nhân Hilbert ($N = 5$) |
| :--- | :--- | :--- | :--- | :--- |
| Tốc độ trung bình | $11.5$ cm/s | $11.5$ cm/s | $15.3$ cm/s | $15.3$ cm/s |
| Khoảng cách trung bình tới tường ($r_w$) | $4$ cm | $4$ cm | $7$ cm | $7$ cm |
| Giới hạn tiệm cận bình phương trung bình dịch chuyển $C_x(\infty)$ | $\approx 900\text{ cm}^2$ | $\approx 900\text{ cm}^2$ | $\approx 680\text{ cm}^2$ | $\approx 680\text{ cm}^2$ |
| Độ phân cực nhóm ($P$) | $0.95$ | $0.94$ | $0.96$ | $0.94$ |
| Bán kính hồi chuyển nhóm | - | - | $7.6$ cm | $10.4$ cm |

Chế độ bơi "bùng nổ và lướt" (burst-and-coast) bao gồm giai đoạn tăng tốc ngắn kéo dài $0.1$ s và giai đoạn lướt dài hơn kéo dài $0.5$ s theo đường thẳng gần tuyệt đối.

## Liên quan
- [[Ứng dụng Kiểm soát Tối ưu và Dự đoán Riemann Zeta]]
- [[Applications of Network-free AI]]
- [[Hilbert Kernel Interpolator]]
- [[AI without networks]]