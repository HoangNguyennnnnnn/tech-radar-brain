---
type: note
source_count: 2
sources: ["2026-06-21_Artificial_Intelligence_Breaking_Away_fr"]
status: review
tags:
- type/note
updated: '2026-07-24'
summary: "Genetic and Evolutionary Algorithms là các kỹ thuật tối ưu hóa lấy cảm hứng từ tiến hóa sinh học để giải quyết các bài toán phức tạp."
aliases: ["EAs", "Thuật toán tiến hóa"]
---

# Genetic and Evolutionary Algorithms

**Evolutionary [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|Algorithms]] (EAs - Thuật toán Tiến hóa)** và **Genetic Algorithms (GAs - Thuật toán Di truyền)** là các kỹ thuật tối ưu hóa lấy cảm hứng từ tự nhiên, được sử dụng rộng rãi trong AI để giải quyết các bài toán phức tạp mà các phương pháp truyền thống dựa trên đạo hàm (gradient-based) không hiệu quả [1][2][3].

## Mối quan hệ giữa EA và GA
* **EAs** là một "họ" rộng lớn các thuật toán tối ưu hóa dựa trên quần thể, lấy cảm hứng từ các nguyên lý tiến hóa sinh học như chọn lọc tự nhiên, sinh sản và đột biến [2][4][5].
* **GAs** là thành viên nổi tiếng và phổ biến nhất của gia đình EA [4][6][7]. Tất cả Thuật toán Di truyền (GA) đều là Thuật toán Tiến hóa (EA), nhưng không phải EA nào cũng là GA.

## Cơ chế Hoạt động
Cả GA và EA hoạt động trên một **quần thể** các giải pháp dự tuyển (candidate solutions) và tiến hóa chúng qua các thế hệ để tìm ra kết quả tối ưu [1][2][10].
1. **Khởi tạo:** Một quần thể các giải pháp ngẫu nhiên được tạo ra [11][9].
2. **Đánh giá Thích nghi (Fitness Evaluation):** Một "hàm thích nghi" chấm điểm mỗi cá thể xem nó giải quyết vấn đề tốt đến đâu [2][11][10].
3. **Lựa chọn (Selection):** Những cá thể tốt nhất được chọn làm "cha mẹ" cho thế hệ tiếp theo (nguyên lý kẻ mạnh nhất sống sót) [2][12][10].
4. **Sinh sản:**
   - **Lai ghép (Crossover):** Kết hợp vật chất di truyền từ cha mẹ để tạo ra con cái [2][10].
   - **Đột biến (Mutation):** Thay đổi ngẫu nhiên một phần nhỏ để duy trì sự đa dạng và tránh hội tụ quá sớm vào cực tiểu địa phương [1][10][13].
5. **Thay thế:** Con cái thay thế các thành viên kém trong quần thể, và quá trình lặp lại [11][13].

## Sự khác biệt chính
* **Mã hóa (Encoding):** GA thường mã hóa giải pháp dưới dạng chuỗi bit (nhị phân) [14][9][15], trong khi các nhánh EA khác làm việc trực tiếp với biến số thực mà không cần mã hóa trung gian [14][16][15].
* **Trọng tâm:** GA phụ thuộc nhiều vào Lai ghép (Crossover) để kết hợp các khối tốt của giải pháp [8][17]. Các EA khác có thể ưu tiên đột biến hoặc các chiến lược toán học đặc thù [17][9].

## Ứng dụng trong AI
Được đánh giá cao nhờ khả năng điều hướng trong không gian tìm kiếm nhiều chiều, phi tuyến tính [1][2][3]:
* **Tối ưu hóa (Optimization):** Tinh chỉnh siêu tham số (Hyperparameter tuning) cho các mô hình học máy [18][10].
* **Tiến hóa Thần kinh (Neuroevolution):** Tiến hóa kiến trúc hoặc trọng số của mạng nơ-ron [2][11].
* **Robotics & Lập lịch trình:** Giải quyết các bài toán phức tạp về đường đi, thiết kế và phân bổ tài nguyên [18][10].

---
**Nguồn tham khảo:**
- [1] [GeeksforGeeks](https://www.geeksforgeeks.org/)
- [2] [Medium](https://medium.com/)
- [3] [Aimer Society](https://aimersociety.com/)
- [6] [Wikipedia](https://en.wikipedia.org/wiki/Genetic_algorithm)
- [11] [Alignment Forum](https://www.alignmentforum.org/)
- [14] [Solver.com](https://www.solver.com/)

## Cập nhật [2026-07-24]

Genetic and Evolutionary Algorithms (Thuật toán di truyền và tiến hóa) là các thuật toán tối ưu hóa lấy cảm hứng từ quá trình chọn lọc tự nhiên và tiến hóa sinh học trong [[Non-neural network AI]].

## Cơ chế hoạt động
* Sử dụng các kỹ thuật như đột biến (mutation), lai ghép (crossover), và lựa chọn (selection) để phát triển một tập hợp các giải pháp (population) qua nhiều thế hệ.
* Cải thiện nghiệm một cách lặp đi lặp lại thông qua các cơ chế di truyền thay vì dựa vào trọng số của Artificial Intelligence dạng mạng nơ-ron.

## Ứng dụng
Các thuật toán này được ứng dụng để giải quyết các bài toán phức tạp như tối ưu hóa lịch trình, thiết kế hệ thống hiệu quả, hoặc tìm kiếm quy luật trong các tập dữ liệu lớn mà không phụ thuộc vào [[Machine Learning]] truyền thống.

## Liên quan
- [[Enterprise AI]]
- [[Công nghệ Tạo sinh]]