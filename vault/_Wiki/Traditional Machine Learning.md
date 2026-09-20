---
source_count: 1
sources: ["2026-06-21_Artificial_Intelligence_Breaking_Away_fr"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Traditional Machine Learning là các thuật toán học từ dữ liệu đòi hỏi con người can thiệp vào bước trích xuất đặc trưng (Feature Engineering)."
aliases: ["Học máy truyền thống", "Học máy cổ điển"]
---

# Traditional Machine Learning

**Traditional Machine Learning** (Học máy truyền thống hay học máy cổ điển) bao gồm các [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] và mô hình học các mẫu từ dữ liệu để đưa ra dự đoán hoặc quyết định mà không cần lập trình rõ ràng cho từng tác vụ [1][2]. Khác với Deep Learning (sử dụng mạng nơ-ron nhiều lớp để tự động trích xuất đặc trưng), Traditional [[Machine Learning]] đòi hỏi sự can thiệp của con người (chuyên gia) trong bước **trích xuất đặc trưng (Feature Engineering)** [3][4][5].

## Đặc điểm chính
* **Feature Engineering:** Sự thành công của mô hình phụ thuộc lớn vào việc con người tiền xử lý và biến đổi dữ liệu thô thành các đặc trưng có ý nghĩa [3][1].
* **Yêu cầu dữ liệu:** Hoạt động rất hiệu quả trên các tập dữ liệu có cấu trúc với quy mô vừa và nhỏ [6][1].
* **Khả năng diễn giải (Interpretability):** Thường minh bạch hơn các mô hình Deep Learning phức tạp. Quá trình ra quyết định của chúng dễ giải thích và kiểm tra hơn [7][1].
* **Hiệu suất tính toán:** Tính toán nhanh hơn và tiết kiệm chi phí hơn rất nhiều so với mạng nơ-ron đối với các vấn đề dữ liệu phổ biến [7].

## Các thuật toán phổ biến
Các thuật toán thường được chia thành 3 nhóm chính [8][9]:

### 1. Học có giám sát (Supervised Learning)
Học ánh xạ từ đầu vào đến đầu ra dựa trên dữ liệu đã gán nhãn [10][8].
* **Linear Regression:** Dự đoán các giá trị liên tục (vd: giá nhà) dựa trên mối quan hệ tuyến tính [11][1].
* **Logistic Regression:** Phân loại nhị phân (vd: email spam hay không spam) [11][8].
* **Cây quyết định (Decision Trees):** Phân chia dữ liệu thành các nhánh để ra quyết định, cực kỳ trực quan và dễ diễn giải [1][12].
* **Máy học Vector hỗ trợ (Support Vector Machines - SVM):** Tìm một ranh giới (siêu mặt phẳng) tối ưu nhất để phân chia các lớp dữ liệu [3][1].
* **k-Nearest Neighbors (k-NN):** Phân loại dữ liệu dựa trên đa số lớp của các điểm lân cận [1].

### 2. Học không giám sát (Unsupervised Learning)
Phân tích dữ liệu không gán nhãn để tìm ra các cấu trúc hoặc mẫu ẩn [8][9].
* **Phân cụm k-Means:** Nhóm các điểm dữ liệu thành $k$ cụm khác nhau dựa trên sự tương đồng [1][8].
* **Phân tích thành phần chính (PCA):** Kỹ thuật giảm chiều dữ liệu trong khi vẫn giữ nguyên các đặc điểm cấu trúc thiết yếu [13][1].
* **Phân cụm phân cấp (Hierarchical Clustering):** Xây dựng một cấu trúc phân cấp hình cây cho các cụm dữ liệu [1][8].

### 3. Phương pháp Tập hợp (Ensemble Algorithms)
Kết hợp nhiều mô hình "yếu" lại với nhau để tạo ra một mô hình "mạnh" hơn [13][5].
* **Random Forest / Bagging:** Huấn luyện nhiều mô hình trên các tập dữ liệu con khác nhau để giảm thiểu sai số do phương sai (variance) [11][5].
* **Gradient Boosting (vd: XGBoost):** Xây dựng mô hình tuần tự, nơi mô hình sau cố gắng sửa chữa sai sót của mô hình trước [13][14].

---
**Nguồn tham khảo:**
- [1] [AskFilo](https://askfilo.com/)
- [2] [Scribd](https://www.scribd.com/)
- [3] [Edge Impulse](https://edgeimpulse.com/)
- [4] [Medium](https://medium.com/)
- [5] [IBM](https://www.ibm.com/)
- [6] [Cow-shed](https://cow-shed.com/)
- [7] [Machine Learning Mastery](https://machinelearningmastery.com/)
- [12] [Analytics Vidhya](https://www.analyticsvidhya.com/)

## Liên quan
- [[Transformer (deep learning)]]
- [[Traditional Database]]