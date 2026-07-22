---
source_count: 1
sources:
- 00_Inbox/2026-06-21_AI_without_networks.md
status: review
tags:
- type/note
type: note
updated: '2026-06-21'
---

# Collective Animal Behavior Modeling

**Collective Animal Behavior Modeling** (Mô hình hóa Hành vi Tập thể Động vật) là lĩnh vực liên ngành kết hợp sinh học, vật lý và khoa học máy tính để hiểu cách mà các tương tác cục bộ đơn giản giữa các cá thể tạo ra các hành vi phức tạp tầm vĩ mô (emergent behavior) [1][2][3].

## Các phương pháp mô hình hóa

### 1. Mô hình Dựa trên Tác tử (Agent-Based Models - ABMs)
Mỗi cá thể được mô hình hóa như một tác tử tự chủ, tuân theo các quy tắc cơ bản [1][4]:
- **Hấp dẫn (Attraction):** Bơi về phía đồng loại.
- **Đẩy lùi (Repulsion):** Tránh va chạm khi quá gần.
- **Căn chỉnh (Alignment):** Đồng bộ hướng bơi với các lân cận.
Mô hình Vicsek là mô hình nền tảng trong lĩnh vực này [5][3].

### 2. Mô hình Toán học Dữ liệu (Data-Driven Mathematical Models)
Các mô hình như Calovi et al. (2018) sử dụng dữ liệu theo dõi để suy ra các tương tác xã hội giữa cá thể và đưa vào mô hình phân tích [6].

### 3. Phương pháp Học Máy (Deep Learning)
Sử dụng mạng nơ-ron nhân tạo (ANN) để học trực tiếp hành vi từ dữ liệu quỹ đạo thực nghiệm [7][8]. Các mô hình này có thể tái tạo lại các mẫu hành vi tinh vi nhưng thiếu khả năng diễn giải.

### 4. Phương pháp Hilbert (Network-free)
Trong bài nghiên cứu [[Network-free AI]], [[Hilbert Kernel Interpolator]] đã được áp dụng để dự đoán quỹ đạo bơi lội của đàn cá tetra rummy-nose (nhóm 2 và 5 con). Kết quả vượt trội cả mô hình toán học của Calovi (2018) lẫn các mô hình ANN hiện tại [9]. Đặc biệt:
- Không cần huấn luyện.
- Có thể chuyển giao trực tiếp sang loài khác mà không cần huấn luyện lại.
- Minh bạch: biết chính xác quỹ đạo nào trong tập huấn luyện đã đóng góp vào dự đoán.

## Các hiện tượng nổi bật
- **Schooling (Bơi theo đàn có trật tự):** Các cá thể bơi theo cùng hướng [1][8].
- **Milling (Bơi xoay tròn):** Đàn cá hình thành vòng tròn tự quay [1][6].
- **Swarming (Bầy đàn hỗn loạn):** Các cá thể tụ hợp nhưng không có hướng thống nhất [1][6].

---
**Nguồn tham khảo:**
- [1] [CSS Lab Japan](https://csslab.jp/)
- [2] [NIH](https://nih.gov/)
- [3] [UPC Spain](https://upc.edu/)
- [5] [arXiv — Vicsek model](https://arxiv.org/)
- [6] [PLoS Computational Biology](https://plos.org/) — Calovi et al., 2018
- [7] [Royal Society](https://royalsocietypublishing.org/)
- [8] [Royal Society](https://royalsocietypublishing.org/)
- [9] [arXiv:2106.03354](https://arxiv.org/html/2106.03354v3)