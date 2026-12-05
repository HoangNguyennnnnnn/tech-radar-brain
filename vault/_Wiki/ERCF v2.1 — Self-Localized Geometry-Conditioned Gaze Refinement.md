---
type: concept
tags:
- type/note
- project/ercf
updated: '2026-12-05'
status: draft
aliases:
- ERCF v2.1
summary: 'ERCF v2.1: bản cải tiến của v2 — giữ self-localized eye ROI, geometry/context-conditioned
  attention, residual trên mặt cầu; tách ablation để không gộp biến, thêm ROI jitter
  + stress test, ngân sách Colab 100$, model < 3M params.'
---

# ERCF v2.1 — Self-Localized Geometry-Conditioned Gaze Refinement

> **Một ảnh mặt → backbone nhẹ dùng chung → coarse gaze từ context → tự định vị hai mắt → lấy mẫu feature mắt khả vi → attention điều kiện hoá theo context + hình học → refine trên mặt cầu.**

Bản cải tiến của [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]]. Giữ nguyên ý tưởng và pipeline; chỉ sửa chỗ yếu, cắt phần thừa, bổ sung đối chứng còn thiếu.

---

## 0. Đã sửa gì so với v2

| Vấn đề ở v2 | Sửa trong v2.1 |
|---|---|
| A2 → A3 bật cùng lúc attention + context + geometry + refinement, nên không biết module nào có tác dụng | Tách thành A3a / A3b / A3c / A4, mỗi bước thêm đúng một module |
| Thiếu đối chứng query không điều kiện | A3a = attention với query học tự do |
| Box dự đoán trôi (ROI drift) mới chỉ nêu rủi ro | Mặc định **detach box**; thêm **ROI jitter khi train** và **stress test** dịch box 5/10/20% |
| Không kiểm tra shortcut theo tư thế đầu | Báo cáo riêng tập con có gaze lệch xa hướng đầu |
| Bảng SOTA có số chưa kiểm chứng (GazeCLIP 3.5°, 165M params…) | Chỉ giữ số đã kiểm chứng (§1) |
| Chỉ có 3 dev fold | 3 dev fold để chọn cấu hình + **đủ 15 fold LOPO, 3 seed** cho cấu hình cuối (ngân sách đủ) |
| Adaptive eye gate nằm trong pipeline lõi | Chuyển sang "để sau" |
| Lệch với Planning Report (ResNet-18, `roi_align`, template matching) | Danh sách cần sửa ở §9 |

---

## 1. Định vị novelty (giữ như v2)

Không claim coarse-to-fine (CA-Net đã làm) hay shared backbone + ROI mắt (MCGaze đã làm). Đóng góp của [[ERCF (Eye-ROI Context Fusion)|ERCF]] nằm ở ba điểm:

1. **ROI mắt tự định vị bên trong mạng.** Box sinh ra từ chính feature map dùng chung rồi lấy mẫu khả vi, không cần crop bằng detector ngoài.
2. **Attention có điều kiện theo context và hình học box.** Query của mỗi mắt mang thông tin khuôn mặt và vị trí/kích thước box.
3. **Phân tích độ bền khi định vị sai.** So Reference-ROI với Predicted-ROI và đo đường cong lỗi theo mức nhiễu box. Đây là phần đo được, cũng là phần thuyết phục nhất.

**Tham chiếu MPIIFaceGaze** (khác protocol và pretraining, không so trực tiếp):

| Model | Lỗi | Params |
|---|---|---|
| FGI-Net | 3.74° | 1.51M |
| GazeTR-Hybrid | 4.00° | 11.4M |
| UniGaze-H (within-dataset) | 4.07° | ViT-H |
| GMGaze (dùng CLIP) | 2.49° | lớn |

**Mục tiêu:** thắng A0 cùng backbone, cùng split, cùng ngân sách, với tổng < 3M params.

---

## 2. Pipeline

```mermaid
flowchart TD
    I["Ảnh mặt normalize 224×224"] --> B["MobileFaceNet trunk (bỏ GDConv)"]
    B --> F4["F4 · stride 4"]
    B --> F8["F8 · stride 8"]
    B --> F16["F16 · stride 16"]
    F16 --> C["Context encoder (1 Transformer block, tuỳ A1)"]
    C --> H["h (128D)"]
    H --> G0["Coarse gaze g0"]
    F8 --> L["Eye localizer: heatmap + size"]
    L --> BOX["Box L/R (detach)"]
    F4 & F8 & BOX --> ROI["grid_sample 8×12 → 96 token/mắt"]
    BOX --> GEO["Geo encoding g_e"]
    H & GEO --> Q["Query có điều kiện"]
    ROI & Q --> CA["Cross-attention từng mắt → z_L, z_R"]
    CA & H & G0 --> REF["Refine head → Δ trong tangent space"]
    REF --> OUT["Gaze cuối"]
```

---

## 3. Module (chỉ ghi phần cần cho implement)

**Backbone.** MobileFaceNet trunk, bỏ GDConv 7×7 ở cuối để giữ fully convolutional; ảnh 224 cho F16 kích thước 14×14.
- Weight khởi tạo là một biến phải khoá trước khi ablation: face-recognition pretrain hay train từ đầu.
- Nếu không có weight tốt, đổi sang MobileNetV3-Small ImageNet (torchvision, F4/F8/F16 tương đương) và ghi rõ.

**Context.** Pool F16 → $h \in \mathbb R^{128}$. Một Transformer block trên 196 token F16 là tuỳ chọn và có ablation riêng (A1). v2 đề xuất 2 block; v2.1 dùng 1 block d=128 để tiết kiệm params.

**Eye localizer** (trên F8):
- Heatmap 2 kênh (L, R) + soft-argmax cho tâm; sigmoid cho $(w,h)$.
- Supervision: pseudo-box từ khoé mắt. Chạy MediaPipe Face Mesh trên ảnh **đã normalize**, hoặc dùng 4 khoé mắt có sẵn trong annotation MPIIFaceGaze biến đổi qua đúng ma trận normalize. Chọn 1 nguồn ở Ngày 1.
- Box = tâm hai khoé, $w = k\cdot d_{\text{khoé}}$, $h = r\cdot w$; cố định $k, r$ sau audit.
- **Box được detach trước khi lấy mẫu**, nên gaze loss không kéo box trôi. Biến thể có gradient chảy qua chỉ là ablation (A4-grad).

**ROI sampling.**
- `grid_sample` 8×12 trên F4 và F8 → concat → 1×1 conv → 64 kênh → 96 token/mắt, cộng PE 2D cục bộ và embedding L/R.
- Quy ước: pixel-center, `align_corners=False` ở mọi nơi, chia stride **một lần**, clip box trong ảnh.
- Unit test bằng ảnh tổng hợp có ô vuông ở toạ độ biết trước.

**ROI jitter khi train** (mới):
- Dịch tâm theo $\delta \cdot w$, $\delta \cdot h$; scale theo $\exp(\delta_s)$; δ lấy mẫu quanh 0, biên độ vừa phải.
- Áp cho cả Reference-ROI và Predicted-ROI để model chịu được box lệch.

**Geometry.** $(c_x, c_y)$ → Fourier PE; $(\log w, \log h)$ → MLP; gộp thành $g_e \in \mathbb R^{64}$.

**Conditioned query.** $q_e = \mathrm{LN}(q^{\text{learn}} + W_h h + W_g g_e)$, rồi 1 lớp cross-attention, 4 head.

**Refine trên mặt cầu.**
- Từ $g_0$ lấy hai vector tiếp tuyến $e_\theta, e_\phi$; head dự đoán $(\delta_1, \delta_2)$; $g = \mathrm{normalize}(g_0 + \delta_1 e_\theta + \delta_2 e_\phi)$.
- Ghi chú trung thực: trong phạm vi góc của MPIIFaceGaze, cộng thẳng yaw/pitch gần như không gặp wrap-around. Tangent space được chọn vì đúng hình học và rẻ, **không phải nguồn cải thiện**, nên không cần ablate.

---

## 4. Dữ liệu và Data Audit (giữ nguyên v2, bổ sung)

- **Một pipeline duy nhất:** MPIIFaceGaze normalize (Zhang 2018), 224×224, dùng cho mọi baseline và ablation.
- **Audit bắt buộc:** vẽ box sau toàn bộ preprocessing **và** augmentation trên khoảng 50 ảnh thuộc nhiều subject. Kiểm tra cả box sau jitter.
- **Horizontal flip:** lật box, đổi L↔R, đảo dấu yaw theo đúng quy ước toạ độ đã normalize.
- **Lưu prediction từng mẫu** (subject, ảnh, $g$, $g_0$, box) để phân tích sau mà không phải chạy lại.

---

## 5. Loss và metric

$$\mathcal L = \mathcal L_{\text{ang}}(g) + \lambda_0\,\mathcal L_{\text{ang}}(g_0) + \lambda_b\,\mathcal L_{\text{box}} + \lambda_m\,\mathcal L_{\text{heatmap}}$$

- $\mathcal L_{\text{ang}}$: L1 trên (yaw, pitch) hoặc $1 - \cos$. Chọn một và giữ cố định.
- **Metric:** angular error 3D, mean ± std theo subject.
- **Báo cáo thêm:**
  - **Conflict subset:** 20% mẫu có góc giữa gaze và hướng đầu lớn nhất (theo từng subject), để kiểm tra shortcut theo tư thế đầu.
  - **Đường cong độ bền:** lỗi khi dịch box 0/5/10/20% (eval-only, không train thêm).

---

## 6. Ablation (mỗi bước thêm đúng một thứ)

| ID | Cấu hình | Câu hỏi |
|---|---|---|
| A0 | Global-only | Mốc |
| A0_Aux | A0 + localizer loss, ROI không vào gaze | Lợi ích có chỉ đến từ multitask không? |
| A1 | A0_Aux + context Transformer block | Có cần quan hệ toàn cục không? |
| A2 | + ROI mắt, mean pooling | Crop mắt thuần có giúp không? |
| A3a | + cross-attention, query **không** điều kiện | Attention pooling có hơn mean pooling không? |
| A3b | + context $h$ vào query | Context có đóng góp riêng không? |
| A3c | + geometry $g_e$ vào query | Hình học box có đóng góp riêng không? |
| A4 | + coarse-to-fine refine (đầy đủ) | Refinement có hơn regress thẳng không? |
| A4+J | A4 + ROI jitter khi train | Có bền hơn với box lệch không? |
| A4-grad | A4, box **không** detach | Cho gradient qua box có lợi hay gây drift? |

- **Reference vs Predicted:** từ A2 trở đi chạy với **Predicted-ROI** (mặc định). Thêm **Reference-ROI** cho A2, A4 và A4+J để đo khoảng cách do lỗi định vị. Tên "Reference-ROI" giữ như v2, vì box tham chiếu rộng hơn chưa chắc tệ hơn box ôm sát.
- **Dev folds:** 3 subject (p00, p05, p10), 1 seed, dùng để chọn cấu hình. Không gọi là LOPO.
- **Báo cáo cuối:** A0, A2 và cấu hình tốt nhất chạy **đủ 15 fold × 3 seed**.

---

## 7. Ngân sách Colab (100$ ≈ 1000 compute unit)

| GPU | CU/giờ (cộng đồng đo, 3/2026) | Ghi chú |
|---|---|---|
| T4 | ~1.2 | Đủ dùng nhưng chậm |
| **L4** | ~1.7 | **Khuyên dùng** cho model < 3M params |
| A100 40GB | ~5.4 | Lãng phí với model nhỏ |

**Ước lượng** (đo lại thời gian/fold ở Ngày 1), giả sử khoảng 20 phút/fold trên L4:

| Phần | Số run | Giờ L4 | CU |
|---|---|---|---|
| Dev | 13 cấu hình × 3 fold ≈ 39 | ~13 | ~22 |
| Cuối | 3 cấu hình × 15 fold × 3 seed = 135 | ~45 | ~77 |
| **Tổng** | | | **~100 CU ≈ 10$** |

Còn dư nhiều để chạy lại và chạy Columbia.

**Mẹo Colab:**
- Đóng dataset thành `.npy` uint8 hoặc LMDB, copy vào `/content` (không đọc từ Drive).
- Lưu checkpoint lên Drive mỗi epoch vì Colab hay ngắt.
- Dùng AMP, nhưng tính loss và chuẩn hoá vector ở FP32.

---

## 8. Lộ trình 7 ngày

| Ngày | Việc | Đầu ra |
|---|---|---|
| 1 | Data pipeline + pseudo-box + Data Audit + unit test `grid_sample`; đo thời gian/fold | Ảnh audit, bảng thời gian |
| 2 | A0, A0_Aux, A1, A2 (dev folds) | Mốc + kiểm tra multitask confounder |
| 3 | A3a, A3b, A3c, A4, A4+J, A4-grad + các bản Reference-ROI | Bảng ablation |
| 4 | Chạy cuối 15 fold × 3 seed (để chạy qua đêm) | Kết quả chính |
| 5 | Stress test box, conflict subset; (tuỳ chọn) Columbia cross-dataset | Bảng robustness |
| 6–7 | Hình hoá (attention map, box dự đoán), report, poster | Report + poster |

---

## 9. Cần sửa trong Planning Report (đã duyệt)

- **Available Code:** ResNet-18 → MobileFaceNet trunk (hoặc MobileNetV3-Small); `torchvision.ops.roi_align` → `grid_sample` khả vi; OpenCV template matching → box từ khoé mắt (MediaPipe hoặc landmark của MPIIFaceGaze).
- **Evaluation:** thay chuỗi 5 bước cũ bằng bảng ablation §6; thêm đường cong độ bền theo nhiễu box.
- **Feasibility:** cập nhật ngân sách theo §7.

## 10. Để sau

- Adaptive / reliability eye gate.
- Tương tác hai mắt, multi-query.
- Head-pose auxiliary loss.
- Video.

## Liên quan

- [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]] · [[ERCF v2 — Planning Report]]
- [[ERCF — ROI jitter và huấn luyện bền vững]] · [[ERCF — Kiểm soát context conditioning]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]] · [[GazeTR]] · [[MPIIGaze]]