---
type: concept
tags:
- type/note
- project/ercf
updated: '2026-10-05'
status: draft
aliases:
- ERCF v2
summary: 'ERCF v2: một backbone dùng chung tự định vị hai mắt, lấy mẫu feature mắt khả vi (grid_sample), attention điều kiện hoá theo context + hình học rồi refine gaze trên mặt cầu; định vị novelty so với CA-Net/MCGaze, ablation Reference-ROI vs Predicted-ROI.'
---

# ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement

> **Một ảnh khuôn mặt → một backbone dùng chung → định vị hai mắt nội bộ → lấy mẫu feature mắt khả vi → context–geometry-conditioned attention → gaze refinement.**

Đây là **thiết kế nghiên cứu đề xuất**, tập trung vào kiến trúc dự đoán Coarse-to-fine có kiểm chứng. Đóng góp cốt lõi (Novelty) không nằm ở việc nghĩ ra Coarse-to-fine hay ROI (vì đã có tiền lệ), mà nằm ở **cơ chế Self-localized ROI, Geometry/Context-conditioned Refinement và độ bền bỉ trước lỗi định vị (ROI drift/error)**.

---

# 1. Những gì nên học từ SOTA — và định vị Novelty

Có một vấn đề quan trọng khi đọc literature: cùng ghi “MPIIFaceGaze”, nhưng không phải mọi kết quả đều cùng cách chia dữ liệu, pretraining hoặc đầu ra.

| Công trình | Tiền lệ / Bằng chứng đáng sử dụng | Định vị của ERCF v2 |
|---|---|---|
| [CA-Net](https://www.alphaxiv.org/abs/2001.00187) | Đã làm **Coarse-face gaze + Eye residual**. | Không claim novelty ở Coarse-to-fine. Kế thừa ý tưởng nhưng dùng cho kiến trúc nhẹ hơn. |
| [MCGaze](https://www.alphaxiv.org/abs/2310.18131) | Đã dùng **Shared CNN backbone + ROI vùng mắt**. | Không claim novelty ở Shared CNN/ROI. Tập trung vào cách trích xuất (Self-localized) và đọc đặc trưng mắt (Conditioned). |
| [GazeCLIP / FGI-Net / GMGaze] | Đạt SOTA (3.5° - 2.49°) nhưng dùng pretraining khổng lồ (ETH-XGaze) hoặc tham số siêu lớn (165M). | Sẽ đánh giá công bằng: cùng backbone, cùng split, cùng ngân sách <3M params. |

---

# 2. Pipeline tổng thể tôi chốt

```mermaid
flowchart TD
    I["Ảnh khuôn mặt\n(224x224x3)"] --> B["Shared CNN\n(MobileFaceNet Trunk)"]
    B -->|Stride 4| F4["Early feature F4\n(64 x 56 x 56)"]
    B -->|Stride 8| F8["Middle feature F8\n(128 x 28 x 28)"]
    B -->|Stride 16| F16["Deep feature F16\n(512 x 14 x 14)"]

    F16 --> C["Global Context Encoder\n(2x Transformer Blocks)"]
    C --> H["Context Vector (h)\n(256D)"]
    H --> G0["Coarse Gaze\n[Yaw_0, Pitch_0]"]

    F8 --> L["Eye Localizer\n(Heatmap + Size)"]
    L --> BOX["Predicted Eye Boxes\n(L, R)"]

    F4 & F8 & BOX -->|Differentiable\ngrid_sample| ROI["ROI Eye Features\n(128 x 8 x 12)"]
    ROI --> T["Eye Tokens\n(96 tokens/mắt)"]
    BOX --> GEO["Dual-stream Geo Encoding\n(128D)"]

    H & GEO --> Q["Conditioned Queries\n(Q_L, Q_R)"]
    T & Q --> CA["Per-eye Cross-Attention"]
    CA --> Z["Eye Summaries\n(Z_L, Z_R - 128D)"]

    Z & H & GEO --> GATE["Adaptive Eye Weighting\n(Gate MLP - Tùy chọn)"]
    GATE --> WEIGHTS["[alpha_L, alpha_R]"]
    WEIGHTS & Z --> WZ["Weighted Eye Features"]
    WZ & H & G0 --> REF["Gaze Refinement Head\n(Coarse-to-fine MLP)"]
    
    REF --> DELTA["Delta Gaze\n[ΔYaw, ΔPitch]"]
    G0 & DELTA -->|Cộng Residual 3D| OUT["Final Gaze\n[Yaw, Pitch]"]
    
    classDef output fill:#f96,stroke:#333,stroke-width:2px;
    class OUT,G0,BOX output;
```

---

# 3. Kiến trúc chi tiết và Rào chắn kỹ thuật

## Stage 1 & 2 — Backbone và Global Context
Chọn convolutional trunk của **MobileFaceNet** (Bắt buộc chặt bỏ lớp GDConv 7x7 ở đuôi mạng gốc để giữ tính chất Fully Convolutional, cho phép đầu vào 224x224 nhả ra F16 kích thước chuẩn 14x14). Context $h$ là vector 256D.

## Stage 3 — Tự định vị mắt (Nguy cơ ROI Drift)
- Dùng soft-argmax cho tâm, Sigmoid cho kích thước.
- **Rủi ro ROI Drift:** Nếu gradient từ Gaze Loss dội ngược về quá mạnh, mạng có thể cố tình cắt vùng ảnh sai (ví dụ gọng kính) vì nó tương quan với Gaze. Cần đối chiếu với mô hình huấn luyện Localizer độc lập (Chặn gradient).

## Stage 4 — Đặc tả Differentiable ROI (`grid_sample`)
- **Toán học tọa độ:** Cần thống nhất tọa độ *pixel-center*, sử dụng `align_corners` nhất quán. **Đặc biệt tránh áp stride 2 lần** khi map bbox từ ảnh gốc sang feature map. Có clipping/padding chặn giới hạn. Kiểm tra kỹ bằng ảnh có tọa độ giả lập.

## Stage 5 & 6 — Tách luồng vật lý cho Tọa độ toàn cục
**Stage 5:** Băm ROI thành 96 tokens + Local 2D Positional Encoding.
**Stage 6:** Tọa độ hộp mắt $(c_x, c_y, w, h)$ xử lý qua 2 luồng:
- **Luồng Vị trí:** $(c_x, c_y)$ qua **Fourier Positional Encoding** (Sóng Sin/Cos).
- **Luồng Kích thước:** $(w, h)$ qua **Không gian Logarit** $[\log(w), \log(h)] \rightarrow MLP$.
- **Hợp lưu:** Trộn thành Vector Hình học $g_e$ (128D).

## Stage 7, 8 & 9 — Conditioned Attention và Residual Hình học
- Query nạp Context $h$ và Geo $g_e$.
- **Rào chắn Residual:** Cộng trực tiếp $\Delta$ lên Yaw/Pitch phẳng dễ gây sai số hình học do tính chất wrap-around của góc. **Quy tắc bắt buộc:** Delta phải được tính/cộng trong không gian **Vector 3D** hoặc **Tangent space**, sau đó mới biến đổi ngược lại thành góc Yaw/Pitch để đảm bảo hình học mặt cầu hợp lệ.

---

# 4. Pipeline Dữ liệu, Preprocessing và Data Audit

- Chốt 1 pipeline **cố định và duy nhất** cho toàn bộ baseline/ablation. (Ghi rõ Raw hay Normalized).
- **DATA AUDIT (Bắt buộc):** Chuyển đổi nhãn (từ MediaPipe/Landmark) thành pseudo-box rất dễ sai do crop/resize. Phải vẽ Bbox sau **toàn bộ preprocessing và augmentation** lên ảnh test thủ công.
- **Horizontal Flip:** Phải lật Bbox, hoán đổi L/R, và đảo dấu Yaw theo đúng quy ước tọa độ hệ thống.

---

# 5. Loss và Khảo sát Lỗi chồng chéo (Confounding)

$$ \mathcal L_{\text{total}} = \mathcal L_{\text{final}} + \lambda_0\mathcal L_{\text{coarse}} + \lambda_b\mathcal L_{\text{box}} + \lambda_m\mathcal L_{\text{map}} $$

- Metric đánh giá SOTA cuối cùng bắt buộc dùng **Angular Error 3D** (Đổi Yaw/Pitch ra vector 3D đơn vị để tính góc lệch), không dùng L1 góc.
- **Cảnh giác Lợi ích Multitask:** Phải test xem việc thêm $\mathcal{L}_{box}, \mathcal{L}_{map}$ có đơn thuần chỉ hoạt động như một Multitask Regularizer làm mạng khôn lên không. Phải chạy Baseline có Localizer Loss nhưng KHÔNG dùng ROI vào mạng đoán Gaze.

---

# 6. Kế hoạch Ablation (Kiểm soát biến nghiêm ngặt)

Khóa preprocessing, split, backbone, và ngân sách trước khi test. Đổi tên Oracle thành **Reference-ROI condition** vì Reference Box rộng hơn chưa chắc đã tệ hơn Box ôm sát mắt.

| ID | Cấu hình | Mô tả & Mục đích (Cách ly biến số) |
|---|---|---|
| A0 | Baseline Global | Baseline nền tảng. |
| A0_Aux| A0 + Localizer Loss | **Kiểm tra Multitask Confounder:** Sinh box và tính loss, nhưng KHÔNG đưa box vào Gaze. Xem việc học tìm mắt có tự làm Global Gaze khôn lên không. |
| A1 | A0_Aux + Global context attention | Global relations có ích không? |
| A2_Ref| A1 + Eye ROI + Mean pooling | Dùng **Reference-ROI**. Tác động thuần túy của việc crop mắt. |
| A2_Pred| A1 + Eye ROI + Mean pooling | Dùng **Predicted-ROI**. Khảo sát ROI Drift (lỗi định vị ảnh hưởng Gaze ra sao). |
| A3_Ref| A2_Ref + Geometry/Context Conditioned + Refinement | Dùng **Reference-ROI**. Đánh giá đóng góp của Attention có định hướng. |
| A3_Pred| Kiến trúc lõi hoàn chỉnh | Dùng **Predicted-ROI**. Đánh giá thực tế khi Inference. |

## Đánh giá (Development Folds)
- Ba fold (0, 5, 10) chỉ là **Development Folds** dùng để chọn kiến trúc. Tuyệt đối không gọi là Benchmark LOPO đầy đủ. Báo cáo độc lập validation theo subject.

---

# 7. Thứ tự thực thi (Roadmap)
1. Thực hiện Data Audit (Bbox, tọa độ grid_sample).
2. Chốt toán học Hình học Residual (Cộng không gian Vector 3D / Tangent space).
3. Chạy `A0` và `A0_Aux` (Kiểm tra Multitask Confounder).
4. Chạy đối chứng `Reference-ROI` vs `Predicted-ROI` để Stress-test sự trôi lệch Bbox.
5. Cuối cùng mới chạy `A3` để kết luận đóng góp của Geometry/Context Conditioning.

## Liên quan

- [[ERCF v2.1 — Self-Localized Geometry-Conditioned Gaze Refinement]] — bản cải tiến của trang này
- [[ERCF v2 — Planning Report]]
- [[ERCF (Eye-ROI Context Fusion)]]
