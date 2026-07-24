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

# AI without networks

AI without networks là một framework AI hoàn toàn không sử dụng mạng nơ-ron ([[Non-neural network AI]]), do Partha P. Mitra và Clément Sire đề xuất nhằm giải quyết các bài toán về tính minh bạch, khả năng tái lập và vấn đề gán nhãn tín dụng trong [[Generative AI]].

## Bối cảnh và Động lực
Các mô hình AI đương đại phụ thuộc vào hai yếu tố: dữ liệu huấn luyện lớn và mạng nơ-ron nhân tạo nhiều tham số ([[Large Language Model]], [[Transformer (deep learning)]]). Tuy nhiên, cấu trúc này gặp phải các thách thức lớn:
- **Thiếu minh bạch (Black-box problem):** Quan hệ phi tuyến tính giữa dữ liệu và tham số mạng nơ-ron khiến việc giải thích kết quả đầu ra trở nên khó khăn, đặc biệt trong các ứng dụng khoa học và y sinh.
- **Vấn đề tái lập và chuyển đổi mã nguồn:** Sự hiện diện của các yếu tố ngẫu nhiên trong quá trình tối ưu hóa trọng số làm giảm tính ổn định khi chạy lại.
- **Thách thức pháp lý và đạo đức:** Khó xác định nguồn gốc dữ liệu (data provenance) và quy trách nhiệm bản quyền.

Thay vì dựa vào việc tối ưu hóa tham số mạng, khung làm việc này lập luận rằng đối với các tập dữ liệu đủ lớn, phương pháp nội suy dữ liệu thuần túy có thể thay thế hoàn toàn mạng nơ-ron thông qua [[Statistically Consistent Interpolation]] (SCI).

## Nguyên lý hoạt động
Framework tận dụng **[[Hilbert Kernel Interpolator]]** — một phương pháp hồi quy kiểu [[Nadaraya-Watson Estimator]] với hàm trọng số đặc biệt (power-law, không có tham số băng thông hay scale). Các đặc điểm chính bao gồm:
- **Không có tham số tự do (Parameter-free):** Không đòi hỏi quá trình huấn luyện tốn kém tài nguyên tính toán (compute-expensive training) hay tối ưu hóa ngẫu nhiên.
- **Tính nhất quán thống kê (Statistical Consistency):** Đạt giới hạn Bayes về sai số tổng quát hóa khi kích thước mẫu lớn, bất chấp dữ liệu có chứa nhiễu.
- **Tính deterministic:** Hoàn toàn xác định, dễ dàng tái lập và port mã nguồn mà không gặp hiện tượng [[Catastrophic Forgetting]] hay các hiện tượng ngẫu nhiên của [[Machine Learning]] truyền thống.

## Các ứng dụng thực tế
Framework này đã được thử nghiệm thành công trong ba lĩnh vực khác nhau:
1. **Khoa học hành vi (Ethology):** Áp dụng vào quỹ đạo bơi của các nhóm cá (rummy-nose tetra fish), vượt trội hơn cả các mô hình hành vi toán học truyền thống và các mô hình Neural Network hiện hành.
2. **Lý thuyết điều khiển (Control Theory):** Thay thế mô hình hệ thống thông thường trong khung **[[Model Predictive Control]] (MPC)** bằng [[Hilbert Kernel Interpolator]] để ổn định con lắc ngược (inverted pendulum) và bản đồ logistic hỗn loạn (logistic map).
3. **Toán học:** Dự đoán các điểm không (zeros) của hàm Riemann Zeta với hiệu suất tương đương với một mạng [[Transformer (deep learning)]] được huấn luyện cùng tác vụ.

## Ý nghĩa và Hướng đi
Mặc dù các mạng quá tham số hóa (Overparameterized networks) vẫn có khả năng nội suy tốt, cách tiếp cận không dùng mạng nơ-ron mang lại nền tảng lý thuyết vững chắc cho các ứng dụng đòi hỏi độ chính xác khoa học cao, giải quyết triệt để các vấn đề về [[Data Portability]] và quyền sở hữu dữ liệu trong kỷ nguyên Artificial Intelligence.

Xem thêm: [[Statistically Consistent Interpolator]], [[Hilbert Kernel Interpolator]], [[Nadaraya-Watson Estimator]].

## Liên quan
- [[Applications of Network-free AI]]
- [[Non-neural network artificial intelligence]]
- [[Network-free AI]]