---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_150402863_Appearance-Based_Gaze_Estimati
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
updated: '2026-12-06'
status: draft
source_count: 3
aliases:
- Appearance-based gaze
- Gaze estimation from appearance
summary: Ước lượng hướng nhìn trực tiếp từ ảnh mắt/mặt bằng học máy, thay cho mô hình
  hình học đồng tử–giác mạc; chạy được với webcam thường.
---

# Appearance-Based Gaze Estimation

## Tổng quan

Appearance-Based Gaze Estimation (hay **Phương pháp dựa trên diện mạo**) là hướng tiếp cận thực hiện hồi quy **ước lượng hướng nhìn** (gaze) trực tiếp từ **ảnh gốc** (raw images) thu được từ các camera thông thường, thay vì dựa vào các đặc trưng hình học (geometric features) như vị trí đồng tử, phản xạ giác mạc. Trong lĩnh vực [[Thị giác Máy tính]], ước lượng ánh nhìn dựa trên ngoại quan (appearance-based) là kỹ thuật sử dụng hình ảnh mắt để dự đoán hướng nhìn. Ánh nhìn trong ngữ cảnh này được biểu diễn dưới dạng một **vector 2D** bao gồm hai thành phần chính mô tả hướng quay của mắt: **Yaw** (góc quay ngang) và **Pitch** (góc quay dọc). 

Khác với các phương pháp dựa trên mô hình (model-based), phương pháp này có khả năng hoạt động hiệu quả ngay cả với hình ảnh mắt độ phân giải thấp, tuy nhiên lại yêu cầu lượng dữ liệu huấn luyện cho từng người dùng lớn hơn. Để giải quyết vấn đề này, các phương pháp thuần túy dựa trên dữ liệu (purely data-driven) tận dụng tập dữ liệu khổng lồ để học các bộ ước lượng có khả năng tổng quát hóa cho bất kỳ người dùng nào mà không cần hiệu chuẩn cụ thể (calibration-free).

## So sánh hai hướng tiếp cận

| Tiêu chí | Model-Based | Appearance-Based |
|---|---|---|
| **Input** | Geometric features (pupil, glint) | Raw image pixels |
| **Thiết bị** | Thường cần IR camera, đèn hồng ngoại | Webcam thông thường |
| **Độ chính xác** | Cao (trong lab) | Cải thiện liên tục, tốt in-the-wild |
| **Flexibility** | Hạn chế | Cao, hoạt động in-the-wild |
| **Phụ thuộc calibration** | Nhiều | Ít hơn (person-independent possible) |

## Phương pháp phổ biến

### Input types
1. **Eye-only:** Chỉ dùng ảnh cắt vùng mắt
2. **Face + Eyes:** Kết hợp ảnh mặt và ảnh mắt (e.g., [[iTracker]])
3. **Full-face:** Dùng toàn bộ ảnh khuôn mặt (e.g., [[Full-Face Gaze Estimation (Spatial Weights CNN)]])

### Tiền xử lý và Chuẩn hóa dữ liệu
Để đạt được khả năng ước lượng độc lập với tư thế (pose-independent), hệ thống thực hiện quy trình chuẩn hóa nghiêm ngặt:
- **Mô hình hình học**: Sử dụng mô hình khuôn mặt 3D bao gồm vị trí 3D của 6 điểm mốc (các góc mắt và góc miệng). Tư thế đầu được ước lượng thông qua thuật toán EPnP để tìm lời giải ban đầu, sau đó tinh chỉnh bằng tối ưu hóa phi tuyến.
- **Biểu diễn toán học**: Ma trận xoay đầu 3D $\bm{r}$ được định nghĩa là phép xoay từ hệ tọa độ đầu sang hệ tọa độ camera.
- **Chuẩn hóa không gian**: Kỹ thuật chuẩn hóa chuyển đổi không gian hình ảnh và tư thế đầu sang không gian góc tọa độ cực (polar-coordinate angle space). Bằng cách xoay và thay đổi tỷ lệ camera ảo, biến động ngoại quan được giảm xuống chỉ còn hai bậc tự do.
- **Trích xuất ảnh mắt**: Hình ảnh mắt được cắt ở độ phân giải cố định $W \times H$ với tiêu cự $f$ cố định trong không gian camera đã chuẩn hóa. Để sử dụng một hàm hồi quy duy nhất cho cả hai mắt, hình ảnh mắt được lật ngang và các vector tư thế $\bm{h}$, vector góc nhìn $\bm{g}$ được lấy đối xứng qua trục $y$.
- **Chuẩn hóa ảnh khuôn mặt**: Đối với các mô hình hiện đại, ảnh khuôn mặt thường được xử lý với kích thước chuẩn $224 \times 224 \times 3$ (RGB) để tối ưu hóa quá trình trích xuất đặc điểm (feature extraction) trước khi đưa vào các lớp dự đoán.

### Kiến trúc
- **Traditional:** HOG, LBP features + SVR/Random Forest
- **Deep Learning:** [[CNN Architecture]], ResNet, VGG với regression head
- **[[Attention Mechanism|Attention]]-based:** Attention Mechanism để focus vào vùng quan trọng
- **Transformer-based:** Các mô hình như [[GazeTR]] và các biến thể ([[GazeTR-Pure]], [[GazeTR-Hybrid]], [[GazeTR-Conv]]) sử dụng [[Transformer (deep learning)|kiến trúc transformer]] hoặc kết hợp CNN để xử lý ảnh khuôn mặt $224 \times 224 \times 3$, nhằm cải thiện độ chính xác trong việc ước lượng vector 2D (yaw, pitch).
- **Multimodal CNN:** Mô hình dựa trên LeNet với các đặc điểm sau:
    - **Cấu trúc mạng**: Gồm 2 lớp tích chập (convolutional layer) với bộ lọc $5 \times 5$, 2 lớp max-pooling và 1 lớp kết nối đầy đủ (fully connected layer) chứa 500 đơn vị ẩn.
    - **Đầu vào**: Ảnh mắt xám kích thước $60 \times 36$ pixel.
    - **Tích hợp đa phương thức**: Thông tin tư thế đầu $\bm{h}$ được nối (concatenate) trực tiếp vào đầu ra của lớp kết nối đầy đủ trước khi đưa ra dự đoán cuối cùng.
    - **Hàm mất mát**: Sử dụng tổng các tổn thất $L_2$ riêng lẻ để đo khoảng cách giữa vector góc nhìn dự đoán $\bm{\hat{g}}$ và vector thực tế $\bm{g}$:
    \[ \text{Loss} = \sum \|\bm{\hat{g}} - \bm{g}\|_2^2 \]
- **GEDDNet [18]**: Sử dụng kỹ thuật phân rã hướng nhìn (gaze decomposition) kết hợp với dilated convolutions.
- **FAR-Net [19]**: Sử dụng phương pháp bất đối xứng (asymmetric approach) để ước lượng góc nhìn 3D cho cả hai mắt.
- **CA-Net [6]**: Mạng thích nghi từ thô đến tinh (coarse-to-fine adaptive network), sử dụng hình ảnh khuôn mặt để dự đoán góc nhìn sơ cấp, sau đó điều chỉnh kết quả bằng phần dư (residuals) từ các vùng cắt mắt (eye crops).

#### Bảng so sánh các biến thể kiến trúc hiện đại
| Model | Kỹ thuật chính | Phương pháp tiếp cận |
| :--- | :--- | :--- |
| GEDDNet [18] | Dilated convolutions | Gaze decomposition |
| FAR-Net [19] | Asymmetric approach | Ước lượng góc nhìn 3D cho cả hai mắt |
| CA-Net [6] | Coarse-to-fine adaptive network | Dự đoán góc nhìn sơ cấp từ khuôn mặt và điều chỉnh bằng phần dư từ vùng cắt mắt |

## Benchmark Datasets

- [[MPIIGaze]] — In-the-wild, laptop users
- [[EYEDIAP]] — Lab-controlled, multi-condition
- [[GazeCapture]] — Mobile devices
- ETH-XGaze — Large-scale, extreme gaze ranges
- [[Gaze Estimation Datasets]]
- [[GazeTR Benchmarks]]

## Kết quả thực nghiệm và Đánh giá

### So sánh hiệu suất
Trong các thử nghiệm, tập dữ liệu được lấy ngẫu nhiên 1.500 mẫu cho mỗi mắt từ mỗi người tham gia để tránh thiên lệch. Kết quả cho thấy mô hình CNN vượt trội so với các phương pháp truyền thống:

| Phương pháp | Sai số MPIIGaze (độ) | Sai số Eyediap (độ) | Ghi chú |
| :--- | :---: | :---: | :--- |
| Naive Predictor | 34.2 | 42.4 | Luôn xuất hướng nhìn trung bình |
| EyeTab | 47.1 | - | Tỷ lệ phát hiện sai 7% |
| Random Forests (RF) | - | - | Sử dụng pose-clustering, ảnh $16 \times 9$ |
| **Proposed CNN** | **13.9** | **10.5** | Đánh giá cross-dataset |
| **Proposed CNN** | **6.3** | - | Đánh giá within-dataset (leave-one-person-out) |

Mô hình CNN cải thiện hiệu suất 10% trên [[MPIIGaze]] và 12% trên [[Eyediap]] so với phương pháp RF tiên tiến nhất ($p < 0.05$ theo kiểm định Wilcoxon ghép cặp). Ngoài ra, trên tập UT Multiview, mô hình đạt sai số trung bình $5.9$ độ.

### Phân tích đặc tính
- **Tính linh hoạt**: Hiệu suất của CNN giảm khi áp dụng cấu trúc pose-clustered (vốn hiệu quả với RF), chứng tỏ CNN có tính linh hoạt trong học tập (learning flexibility) cao hơn.
- **Tầm quan trọng của tư thế**: Thông tin head pose là yếu tố cơ bản trong tác vụ pose-independent gaze estimation.
- **Biến động ngoại quan**: Sự biến đổi về diện mạo trong dữ liệu huấn luyện quyết định khả năng hoạt động của mô hình dưới các điều kiện ánh sáng khác nhau.
- **Giới hạn**: Vẫn tồn tại khoảng cách lớn giữa kết quả huấn luyện person-specific (được coi là giới hạn trên của hiệu suất) và các phương pháp appearance-based trong điều kiện đời sống hàng ngày (unconstrained daily-life setting). Sai số trong thiết lập in-the-wild chủ yếu đến từ biến động ngoại quan và lỗi căn chỉnh mắt (eye alignment errors).

## Liên kết

- **Papers:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]], [Gaze Estimation using Transformers (arXiv:2105.14424)](https://arxiv.org/abs/2105.14424)
- **Related:** CNN Architecture, Attention Mechanism

## Liên quan
- [[Gaze Estimation Metrics and Loss Functions]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[Thị giác Máy tính]]
- [[Gaze Estimation Datasets]]
- [[GazeTR Benchmarks]]