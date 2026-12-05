---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_161108860_Its_Written_All_Over_Your_Face
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Full-Face Gaze Estimation
- Zhang2017 Gaze
- 'It''s Written All Over Your Face: Full-Face Appearance-Based Gaze Estimation'
- Full-Face
- Spatial Weights CNN
summary: 'Ước lượng gaze từ ẢNH CẢ KHUÔN MẶT với cơ chế spatial weights (Zhang et
  al. 2017): MPIIGaze 4.8°, giảm lỗi 14.3%.'
---

# Full-Face Gaze Estimation (Spatial Weights CNN)

## Metadata

| Field | Value |
|---|---|
| **Authors** | Xucong Zhang, Yusuke Sugano, Mario Fritz, Andreas Bulling |
| **Venue** | IEEE CVPRW 2017 (Conference on Computer Vision and Pattern Recognition Workshops) |
| **ArXiv** | arXiv:1611.08860 (November 2016) |
| **Affiliations** | Max Planck Institute for Informatics, Osaka University |
| **Keywords** | Gaze Estimation, CNN, Full Face, Spatial Weights, Appearance-Based |

## 1. Tổng quan (Abstract)

Bài báo đề xuất phương pháp ước lượng hướng nhìn (gaze estimation) dựa trên diện mạo (appearance-based) sử dụng **toàn bộ ảnh khuôn mặt** làm đầu vào, thay vì chỉ sử dụng vùng mắt như các phương pháp truyền thống. Mô hình sử dụng mạng CNN với **spatial weights** (trọng số không gian) được áp dụng trên feature maps để linh hoạt tăng cường hoặc triệt tiêu thông tin từ các vùng khác nhau trên khuôn mặt.

**Kết quả chính:** Cải thiện lên đến **14.3%** trên [[MPIIGaze]] và **27.7%** trên [[EYEDIAP]] cho bài toán person-independent 3D gaze estimation so với state-of-the-art thời điểm đó.

## 2. Motivation & Vấn đề

### 2.1 Hạn chế của phương pháp truyền thống
- Các phương pháp trước đó chủ yếu sử dụng **ảnh cắt vùng mắt** (eye patches) làm input
- Việc chỉ dùng vùng mắt bỏ qua nhiều thông tin hữu ích từ các phần khác của khuôn mặt
- Nhạy cảm với **head pose** (tư thế đầu) cực đoan
- Khó xử lý trong điều kiện **in-the-wild** với ánh sáng và góc nhìn thay đổi

### 2.2 Insight chính
- **Hướng nhìn (gaze)** không chỉ được thể hiện qua mắt mà còn qua toàn bộ khuôn mặt
- Các đặc điểm như: góc nghiêng đầu, hướng quay mặt, vị trí lông mày, nếp nhăn... đều chứa thông tin bổ trợ cho việc ước lượng hướng nhìn
- Sử dụng full face cho phép mô hình tự học được vùng nào quan trọng nhất

## 3. Kiến trúc mô hình (Architecture)

### 3.1 Tổng quan Pipeline

```
Face Image (448x448) → CNN Backbone → Feature Tensor U → Spatial Weight Map W → Weighted Features V → FC Layers → Gaze Direction (yaw, pitch)
```

### 3.2 Các thành phần chính

#### a) CNN Backbone
- Sử dụng mạng CNN gồm nhiều lớp convolutional (5-6 layers) để trích xuất đặc trưng từ ảnh khuôn mặt
- Input: Ảnh khuôn mặt đã được normalize với kích thước **448×448 pixels**
- Output: Feature tensor $U \in \mathbb{R}^{H \times W \times C}$

#### b) Spatial Weights Mechanism (Cơ chế trọng số không gian)
Đây là **đóng góp kỹ thuật cốt lõi** của bài báo:

1. Feature tensor $U$ được đưa qua một nhánh phụ (sub-network) để sinh ra **weight map** $W$
2. Weight map $W$ có cùng kích thước spatial với $U$
3. Áp dụng **element-wise multiplication**: $V = U \odot W$
4. Kết quả $V$ là feature tensor đã được "chú ý" (attended)

**Ý nghĩa:**
- Vùng mắt thường có trọng số cao → thông tin được tăng cường
- Vùng nền (background) có trọng số thấp → thông tin bị triệt tiêu
- Mô hình **tự học** được vùng nào quan trọng mà không cần hard-code

> **So sánh:** Cơ chế này tương tự **attention mechanism** nhưng được thiết kế đặc biệt cho bài toán gaze estimation với spatial awareness

#### c) Fully Connected Layers
- Feature tensor $V$ được flatten và đưa qua các FC layers
- Output cuối cùng: **gaze direction** dưới dạng:
  - **2D gaze:** tọa độ (x, y) trên màn hình
  - **3D gaze:** unit vector hoặc (yaw, pitch) angles

### 3.3 Data Normalization (Chuẩn hóa dữ liệu)

Quy trình tiền xử lý quan trọng:
1. **3D Face Model Fitting:** Khớp mô hình 3D khuôn mặt để ước lượng head pose
2. **Perspective Transformation:** Thực hiện phép biến đổi phối cảnh (rotation + scaling)
3. **Normalized Space:** Warp ảnh khuôn mặt vào không gian chuẩn hóa
   - Đảm bảo head pose nhất quán bất kể góc camera gốc
   - Giảm biến thiên (variation) trong training data

## 4. Training Details

### 4.1 Loss Function
- **Loss:** khoảng cách $\ell_1$ giữa vector góc nhìn dự đoán và nhãn (2D: giữa vị trí điểm nhìn)
- Gaze direction được biểu diễn dưới dạng **3D unit vector**

### 4.2 Evaluation Protocol
- **Leave-one-person-out cross-validation**: Train trên tất cả người trừ 1, test trên người còn lại
- Đánh giá **person-independent** performance
- Metric chính: **Mean Angular Error** (độ)

### 4.3 So sánh với Baselines
| Method | Input | MPIIGaze Error | EYEDIAP Error |
|---|---|---|---|
| Eye-only methods | Eye patches | Baseline | Baseline |
| iTracker (AlexNet-based) | Face + Eyes | Competitive | Competitive |
| **Full-Face (đề xuất)** | **Full face** | **↓14.3%** | **↓27.7%** |

## 5. Kết quả thực nghiệm

### 5.1 Datasets
- **MPIIGaze:** 15 người (đánh giá leave-one-person-out trên cả 15), thu thập trong điều kiện tự nhiên (in-the-wild) khi sử dụng laptop
- **EYEDIAP:** Dataset trong phòng lab với nhiều điều kiện ánh sáng và head pose

### 5.2 Kết quả nổi bật
1. **Cải thiện đáng kể** so với SOTA trên cả 2D và 3D gaze estimation
2. **Robustness (Tính bền vững):**
   - Nhất quán qua các điều kiện chiếu sáng khác nhau
   - Nhất quán qua các hướng nhìn khác nhau
   - **Đặc biệt tốt** với extreme head poses (tư thế đầu cực đoan)
3. Spatial weights visualization cho thấy mô hình học được cách tập trung vào **vùng mắt và periocular** tự động

## 6. Đóng góp chính (Key Contributions)

1. **Full-face input paradigm:** Chứng minh rằng toàn bộ khuôn mặt chứa thông tin gaze, không chỉ vùng mắt
2. **Spatial weights mechanism:** Cơ chế [[Attention Mechanism|attention]] spatial cho phép mô hình tự động học vùng quan trọng
3. **State-of-the-art results:** Cải thiện đáng kể trên 2 benchmark datasets lớn
4. **Robustness analysis:** Phân tích chi tiết tính bền vững qua nhiều điều kiện

## 7. Hạn chế & Hướng phát triển

### Hạn chế
- Input resolution cao (448×448) → tốn tài nguyên tính toán
- Phụ thuộc vào data normalization step (cần face detection + 3D model fitting trước)
- Person-independent performance vẫn còn gap so với person-specific

### Ảnh hưởng & Legacy
- Bài báo được **highly cited** và trở thành baseline chuẩn cho nghiên cứu gaze estimation sau này
- Mở đường cho việc sử dụng **full-face** thay vì eye-only trong gaze estimation
- Spatial weights concept ảnh hưởng đến các kiến trúc attention-based sau này
- MPIIGaze dataset (do cùng nhóm tác giả phát triển) trở thành benchmark chuẩn

## 8. Connections

- **Related to:** [[Appearance-Based Gaze Estimation]], Attention Mechanism, [[CNN Architecture]]
- **Dataset:** MPIIGaze, EYEDIAP
- **Builds on:** [[iTracker]], [[AlexNet]]
- **Influenced:** Các nghiên cứu gaze estimation dùng full-face + attention sau 2017

## 9. Trích dẫn (Citation)

```bibtex
@inproceedings{zhang2017written,
  title={It's written all over your face: Full-face appearance-based gaze estimation},
  author={Zhang, Xucong and Sugano, Yusuke and Fritz, Mario and Bulling, Andreas},
  booktitle={Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition Workshops},
  pages={51--60},
  year={2017}
}
```

## Liên quan
- [[Gaze Estimation Datasets]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]