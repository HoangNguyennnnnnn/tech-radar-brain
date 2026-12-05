---
type: entity
tags:
- type/note
sources:
- 2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone
- 2026-10-03_AlexNet_-_Wikipedia
- 2026-10-03_arxiv_161108860_Its_Written_All_Over_Your_Face
updated: '2026-12-06'
status: draft
source_count: 3
aliases:
- iTracker model
- GazeCapture iTracker
summary: Mô hình gaze nhiều luồng (2 mắt, mặt, face grid) trên dataset GazeCapture,
  dự đoán điểm nhìn trên màn hình di động.
---

# iTracker

## Tổng quan

iTracker là mô hình **appearance-based gaze estimation** sử dụng deep learning, nổi bật với việc kết hợp **nhiều nguồn input** (mắt trái, mắt phải, khuôn mặt, face grid) để ước lượng điểm nhìn trên màn hình. Đây là một mạng nơ-ron tích chập sâu (deep convolutional neural network) dùng để dự đoán vị trí điểm cố định ánh nhìn theo tọa độ $(x, y)$ tính bằng xentimét từ ảnh mắt, khuôn mặt và face grid, có thể nén bằng dark knowledge để chạy ở tốc độ $10$ – $15$ fps trên thiết bị di động.

## Thông tin

| Field | Value |
|---|---|
| **Tác giả** | Kyle Krafka, Aditya Khosla, et al. |
| **Năm** | 2016 |
| **Venue** | CVPR 2016 |
| **Dataset đi kèm** | GazeCapture (~2.5M frames từ 1,474 người) |
| **Backbone** | [[AlexNet]]-based |

## Kiến trúc

iTracker là một mạng nơ-ron tích chập sâu (deep convolutional neural network — xem thêm [[CNN Architecture]]) được thiết kế cho bài toán [[Appearance-Based Gaze Estimation|dự đoán ánh nhìn]].

```
┌─ Left Eye Image  → AlexNet-like CNN ──┐
├─ Right Eye Image → AlexNet-like CNN ──┤
├─ Face Image      → AlexNet-like CNN ──┼→ Concatenate → FC Layers → (x, y) gaze on screen
└─ Face Grid       → FC Layers ────────┘
```

### Multi-stream design
- **4 input streams:** 
    - Ảnh mắt trái kích thước $224\times 224$.
    - Ảnh mắt phải kích thước $224\times 224$.
    - Ảnh khuôn mặt kích thước $224\times 224$.
    - Lưới khuôn mặt (face grid) ở dạng mặt nạ nhị phân kích thước $25\times 25$ (chỉ vị trí mặt trong ảnh).
- Mỗi stream xử lý độc lập bởi CNN riêng.
- Features được concatenate rồi đưa qua FC layers.
- **Output:** Dự đoán vị trí điểm cố định ánh nhìn (gaze fixation point) theo hai tọa độ $x$ và $y$ tính bằng xentimét (cm), tương quan trực tiếp với vị trí camera đặt tại gốc tọa độ $(0,0)$.

## Huấn luyện và Tối ưu hóa cho Thiết bị Di động

Mô hình iTracker được huấn luyện từ đầu (from scratch) bằng framework Caffe với cấu hình siêu tham số tiêu chuẩn gồm $150,000$ iterations và batch size là $256$. Tốc độ học (learning rate) khởi điểm ở mức $0.001$ và được giảm xuống $0.0001$ sau $75,000$ iterations, kết hợp với momentum $0.9$ và weight decay $0.0005$.

Để triển khai trên thiết bị di động, kỹ thuật tri thức tối (dark knowledge) được áp dụng nhằm nén iTracker thành một phiên bản mạng rút gọn (`iTracker (reduced model)`). Phiên bản nén này sử dụng ảnh cắt vùng mắt kích thước $80\times 80$ thu được từ các điểm mốc khuôn mặt (facial landmarks) để tối ưu chi phí tính toán. Nhờ đó, `iTracker (reduced model)` chỉ mất khoảng $0.05$ giây để thực thi trên iPhone 6s và đạt tốc độ xử lý tổng thể từ $10$ đến $15$ fps trên các thiết bị di động thông thường.

## Đánh giá Hiệu suất và Nghiên cứu Cắt bỏ (Ablation Study)

Trong quá trình đánh giá hiệu suất, bên cạnh sai số thông thường, iTracker sử dụng chỉ số **dot error**, được tính bằng giá trị trung bình các dự đoán từ tất cả các khung hình tương ứng với một điểm nhìn (gaze point) cụ thể.

Trên bộ dữ liệu [[GazeCapture]], iTracker đạt sai số trung bình khoảng $\sim 2$ cm khi không cần hiệu chuẩn (calibration-free) và giảm xuống còn $1.8$ cm khi có [[Calibration (Gaze Estimation)|hiệu chuẩn]]. Mức sai số thấp nhất mà mô hình đạt được là $1.04$ cm trên điện thoại di động (mobile phones) và $1.69$ cm trên máy tính bảng (tablets). Ngoài ra, các đặc trưng trích xuất từ iTracker vượt trội hơn tất cả các phương pháp hiện có trên bộ dữ liệu [[TabletGaze]] với sai số $2.58$ cm. Kết quả thực nghiệm cũng chỉ ra rằng sai số giảm đáng kể khi tăng số lượng đối tượng huấn luyện (subjects), và việc tăng số lượng đối tượng quan trọng hơn so với việc tăng số lượng mẫu (samples) trên mỗi đối tượng để giảm sai số.

Bảng dưới đây tổng hợp kết quả đánh giá các biến thể của iTracker khi áp dụng tăng cường dữ liệu lúc huấn luyện và kiểm tra (`tr + te`), cắt bỏ từng nhánh đầu vào và sử dụng hiệu chuẩn:

| Biến thể iTracker | Thiết bị | Sai số (cm) | Dot error (cm) | Ghi chú |
| :--- | :--- | :---: | :---: | :--- |
| `iTracker (tr + te)` | Mobile phone | $1.77$ | $1.53$ | Tăng cường dữ liệu khi huấn luyện và kiểm tra (`tr + te`) |
| `iTracker (tr + te)` | Tablet | $2.83$ | $2.53$ | Tăng cường dữ liệu khi huấn luyện và kiểm tra (`tr + te`) |
| `iTracker (no eyes)` | Mobile phone | $2.11$ | $1.72$ | Bỏ qua đầu vào mắt (no eyes) |
| `iTracker (no face)` | Mobile phone | $2.15$ | $1.69$ | Bỏ qua đầu vào khuôn mặt (no face) |
| `iTracker (no fg.)` | Mobile phone | $2.23$ | $1.81$ | Bỏ qua lưới khuôn mặt (no face grid) |
| `iTracker (calibration)` | Mobile phone | $1.34$ | — | Sử dụng đầy đủ $13$ điểm hiệu chuẩn |
| `iTracker (calibration)` | Tablet | $2.12$ | — | Sử dụng đầy đủ $13$ điểm hiệu chuẩn |

Đáng chú ý trong phân tích cắt bỏ đầu vào, mặc dù cả ba thành phần eyes, face và face grid đều góp phần vào độ chính xác, mô hình chỉ sử dụng khuôn mặt (face) mà không có vùng mắt (no eyes) vẫn đạt hiệu suất tương đương với mô hình đầy đủ.

## Ảnh hưởng của Hiệu chuẩn (Calibration)

Khi khảo sát chi tiết ảnh hưởng của số lượng điểm hiệu chuẩn (từ $0$ đến $13$ điểm) trên cả điện thoại di động (Mobile phone) và máy tính bảng (Tablet), hiệu suất của iTracker ghi nhận sự cải thiện khi tăng số lượng điểm hiệu chuẩn từ $4$ điểm trở lên:

| Số điểm calibration | Mobile phone — Error (cm) | Mobile phone — Dot err. (cm) | Tablet — Error (cm) | Tablet — Dot err. (cm) |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $1.77$ | $1.53$ | $2.83$ | $2.53$ |
| $4$ | $1.92$ | $1.71$ | $4.41$ | $4.11$ |
| $5$ | $1.76$ | $1.50$ | $3.50$ | $3.13$ |
| $9$ | $1.64$ | $1.33$ | $3.04$ | $2.59$ |
| $13$ | $1.56$ | $1.26$ | $2.81$ | $2.38$ |

## Biến thể iTracker*

Mô hình **iTracker*** (iTracker-Star) là phiên bản tinh chỉnh (fine-tuning) của mạng iTracker chung theo từng loại và hướng thiết bị cụ thể, kết hợp tăng cường dữ liệu và [[Calibration (Gaze Estimation)]] để tối ưu sai số ước lượng ánh mắt trên điện thoại di động và máy tính bảng.

Khi áp dụng phương pháp tăng cường dữ liệu $tr + te$, phiên bản iTracker* đạt được mức hiệu năng cơ bản:
- **Điện thoại di động (Mobile phone)**: Đạt sai số (error) $1.71\text{ cm}$ và dot error $1.53\text{ cm}$.
- **Máy tính bảng (Tablet)**: Đạt sai số (error) $2.53\text{ cm}$ và dot error $2.38\text{ cm}$.

Hiệu năng của mô hình iTracker* biến đổi tùy thuộc vào số lượng điểm [[Calibration (Gaze Estimation)]] được áp dụng:

| Loại thiết bị | Số điểm Calibration | Sai số / Error (cm) | Sai số điểm / Dot Error (cm) |
| :--- | :--- | :--- | :--- |
| **Mobile phone** | 0 điểm | 1.71 | 1.53 |
| **Mobile phone** | 4 điểm | 1.65 | 1.42 |
| **Mobile phone** | 5 điểm | 1.52 | 1.22 |
| **Mobile phone** | 9 điểm | 1.41 | 1.10 |
| **Mobile phone** | 13 điểm | 1.34 | 1.04 |
| **Tablet** | 0 điểm | 2.53 | 2.38 |
| **Tablet** | 4 điểm | 3.12 | 2.96 |
| **Tablet** | 5 điểm | 2.56 | 2.30 |
| **Tablet** | 9 điểm | 2.29 | 1.87 |
| **Tablet** | 13 điểm | 2.12 | 1.69 |

Trên thiết bị di động, việc tăng số điểm calibration từ 0 lên 13 điểm giúp giảm sai số tổng thể từ $1.71\text{ cm}$ (dot err. $1.53\text{ cm}$) xuống còn $1.34\text{ cm}$ (dot err. $1.04\text{ cm}$). Trên máy tính bảng, cấu hình 13 điểm calibration giúp mô hình đạt mức sai số error $2.12\text{ cm}$ và dot err. $1.69\text{ cm}$.

## So sánh với Full-Face method

| Tiêu chí | iTracker | Full-Face (Zhang et al.) |
|---|---|---|
| **Input** | 4 streams (eyes + face + grid) | Single full face |
| **Backbone** | [[AlexNet]] | CNN + Spatial Weights |
| **Complexity** | Nhiều CNN branches | Đơn giản hơn |
| **Performance** | Competitive | Tốt hơn (↓14.3% lỗi trên MPIIGaze, ↓27.7% trên EYEDIAP) |

## Đóng góp

1. **GazeCapture dataset:** Large-scale crowdsourced dataset trên mobile devices
2. **Multi-stream CNN:** Kết hợp nhiều vùng facial cho gaze estimation
3. Chứng minh khả năng gaze estimation trên **thiết bị mobile** bằng front camera

## Liên kết

- **So sánh trong:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** [[AlexNet]], [[Appearance-Based Gaze Estimation]], [[MPIIGaze]]

## Citation

```bibtex
@inproceedings{krafka2016eye,
  title={Eye tracking for everyone},
  author={Krafka, Kyle and Khosla, Aditya and Kellnhofer, Petr and Kannan, Harini and Bhandarkar, Suchendra and Matusik, Wojciech and Torralba, Antonio},
  booktitle={Proceedings of the IEEE CVPR},
  pages={2176--2184},
  year={2016}
}
```

## Liên quan
- [[Gaze Estimation Datasets]]
- [[GazeTR Benchmarks]]
- [[GazeTR-Conv]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[iTracker — Bảng số liệu (nguồn)]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[EYEDIAP]]