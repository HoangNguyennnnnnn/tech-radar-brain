---
source_count: 1
sources: ["2026-06-21_AI_without_networks"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Model Predictive Control (MPC) là chiến lược điều khiển tiên tiến dự đoán hành vi tương lai của hệ thống để tìm chuỗi đầu vào tối ưu thỏa mãn ràng buộc."
aliases: ["MPC", "Điều khiển dự báo mô hình"]
---

# Model Predictive Control

**Model Predictive Control (MPC)** (Điều khiển Dự báo Mô hình) là một chiến lược điều khiển tiên tiến trong kỹ thuật tự động hóa, hoạt động bằng cách **dự đoán hành vi tương lai** của hệ thống rồi tìm ra chuỗi đầu vào tối ưu để đạt mục tiêu mong muốn [1][2][3].

## Cơ chế hoạt động
1. **Mô hình hệ thống:** MPC sử dụng một mô hình toán học (ví dụ: phương trình trạng thái) để dự đoán trạng thái tương lai [1][4].
2. **Tối ưu hóa cửa sổ trượt (Receding Horizon):** Tại mỗi bước thời gian, MPC giải một bài toán tối ưu hóa trên một cửa sổ thời gian $T$ bước phía trước, tìm chuỗi điều khiển tốt nhất thỏa mãn ràng buộc [1][5].
3. **Chỉ thực hiện bước đầu tiên:** Chỉ áp dụng hành động đầu tiên trong chuỗi tối ưu, sau đó đo lại trạng thái và lặp lại quá trình [1][5].

## MPC Dữ liệu Trực tiếp (Data-Driven MPC)
Trong nhiều hệ thống phức tạp, việc xây dựng mô hình toán học chính xác rất khó khăn hoặc bất khả thi [6][7]. **Data-Driven MPC** (hay DeePC) thay thế mô hình vật lý bằng dữ liệu thu thập được để dự đoán trực tiếp hành vi hệ thống [8][6].

### Hilbert MPC
Trong bài nghiên cứu [[Network-free AI]], nhóm tác giả đã đi xa hơn bằng cách thay thế hoàn toàn mô hình hệ thống trong MPC bằng [[Hilbert Kernel Interpolator]] [9]. Ưu điểm:
- **Không cần nhận dạng hệ thống (System Identification):** Hilbert Kernel nội suy trực tiếp từ dữ liệu vào-ra đã thu thập [9].
- **Không tham số:** Không cần tinh chỉnh bất kỳ siêu tham số nào của bộ dự báo [9].
- **Kết quả:** Ổn định thành công con lắc ngược (inverted pendulum) và bản đồ logistic hỗn loạn (driven chaotic logistic map) quanh các điểm cố định không ổn định [9].

---
**Nguồn tham khảo:**
- [1] [MathWorks](https://mathworks.com/)
- [2] [ETH Zürich](https://ethz.ch/)
- [3] [NTNU](https://ntnu.no/)
- [4] [Wikipedia](https://en.wikipedia.org/wiki/Model_predictive_control)
- [5] [MathWorks](https://mathworks.com/)
- [6] [ETH Zürich](https://ethz.ch/)
- [7] [NCCR Automation](https://nccr-automation.ch/)
- [8] [University of Waterloo](https://uwaterloo.ca/)
- [9] [arXiv:2106.03354](https://arxiv.org/html/2106.03354v3)

## Liên quan
- [[Probabilistic Models]]