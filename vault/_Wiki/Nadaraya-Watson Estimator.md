---
type: note
source_count: 1
sources:
- 2026-06-21_AI_without_networks
status: review
tags:
- type/note
updated: '2026-10-03'
summary: Nadaraya-Watson Estimator là phương pháp hồi quy phi tham số ước lượng giá
  trị tại một điểm bằng cách tính trung bình có trọng số của các quan sát.
aliases:
- Bộ ước lượng Nadaraya-Watson
---

# Nadaraya-Watson Estimator

**Nadaraya-Watson Estimator** (Bộ ước lượng Nadaraya-Watson) là một phương pháp hồi quy phi tham số (non-parametric regression) cổ điển, được Elizbar Nadaraya và Geoffrey Watson độc lập đề xuất vào năm 1964 [1][2]. Đây là nền tảng toán học mà [[Hilbert Kernel Interpolator]] được xây dựng dựa trên.

## Nguyên lý hoạt động
Thay vì giả định một dạng hàm cụ thể (như đường thẳng trong hồi quy tuyến tính), Nadaraya-Watson ước lượng giá trị dự đoán tại một điểm $x$ bằng cách tính **trung bình có trọng số** của toàn bộ các giá trị quan sát $y_i$ trong tập dữ liệu huấn luyện [1][3]:

$$\widehat{m}_h(x) = \frac{\sum_{i=1}^{n} K_h(x - x_i) \cdot y_i}{\sum_{i=1}^{n} K_h(x - x_i)}$$

Trong đó:
- $K_h$ là **hàm kernel** (ví dụ: Gaussian) với tham số bandwidth $h$ [1][4].
- Các điểm dữ liệu **gần** với $x$ được gán trọng số **cao**, các điểm **xa** được gán trọng số **thấp** [1][3].
- Mẫu số đóng vai trò chuẩn hóa để tổng trọng số bằng 1 [1][5].

## Vai trò của Bandwidth $h$
- **$h$ nhỏ:** Mô hình nhạy cảm với biến động cục bộ → linh hoạt nhưng nhiễu [1][4].
- **$h$ lớn:** Mô hình trơn tru hơn nhưng có thể bỏ qua chi tiết quan trọng [1][4].
- Hilbert Kernel đặc biệt ở chỗ nó **loại bỏ hoàn toàn** tham số $h$, sử dụng kernel dạng lũy thừa $\|x - x_i\|^{-d}$ thay vì Gaussian [6].

## Mối liên hệ với Deep Learning
Nadaraya-Watson được coi là tiền thân toán học của **cơ chế [[Attention Mechanism|Attention]] (Attention Mechanism)** trong các mô hình [[Transformer (deep learning)|Transformer]] hiện đại [7][8]. Cả hai đều hoạt động theo nguyên lý: tính trọng số dựa trên mức độ tương đồng giữa query và key, rồi tổng hợp các value theo trọng số đó.

---
**Nguồn tham khảo:**
- [1] [Medium](https://medium.com/)
- [2] [Wikipedia](https://en.wikipedia.org/wiki/Nadaraya%E2%80%93Watson_estimator)
- [3] [Medium - Kernel Regression](https://medium.com/)
- [4] [University of Washington](https://washington.edu/)
- [5] [Medium](https://medium.com/)
- [6] [arXiv:2106.03354](https://arxiv.org/html/2106.03354v3)
- [7] [d2l.ai](https://d2l.ai/)
- [8] [d2l.ai](https://d2l.ai/)