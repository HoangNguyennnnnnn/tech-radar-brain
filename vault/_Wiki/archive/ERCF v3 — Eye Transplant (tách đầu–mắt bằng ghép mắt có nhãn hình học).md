---
type: concept
tags:
- type/note
- project/ercf
updated: '2026-12-05'
status: archived
aliases:
- ERCF v3
- Eye Transplant
- ERCF-Lite
summary: 'Plan ERCF v3: ý tưởng lõi Eye Transplant — ghép vùng mắt giữa hai ảnh cùng
  người, gán nhãn gaze mới bằng hình học g = R_A·R_Bᵀ·g_B, phá tương quan đầu–mắt.
  Model ERCF-Lite < 2M params, ngân sách Colab 100$.'
---

# ERCF v3 — Eye Transplant: tách đầu–mắt bằng ghép mắt có nhãn hình học

> **Ý tưởng lõi:** Lấy vùng mắt của ảnh B ghép vào khuôn mặt ảnh A (cùng người, cùng ngày, đầu lệch nhau ≤ τ), rồi tính nhãn gaze mới bằng hình học: **giữ hướng mắt-trong-đầu của B, đặt lên tư thế đầu của A**. Kết quả là dữ liệu mới có cặp (tư thế đầu, hướng mắt) mà dataset thật hiếm khi có, sinh ra **không cần mô hình sinh ảnh**. Kiến trúc ERCF-Lite (ROI mắt tách khỏi context) là nơi ý tưởng này phát huy rõ nhất.

Kế thừa [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]] và [[ERCF v2 — Planning Report]]. Bản v3 trước (dùng foundation backbone lớn) đã chuyển vào `archive/` vì không hợp ngân sách.

---

## 0. Thay đổi so với v2

| | v2 | v3 |
|---|---|---|
| Novelty | Kiến trúc: self-localized ROI + conditioning (gần CA-Net, MCGaze) | **Nguyên lý dữ liệu mới:** Eye Transplant + kiến trúc ERCF-Lite tận dụng nó |
| Backbone | MobileFaceNet tự cắt | MobileNetV3-Small (pretrain ImageNet, có sẵn trong torchvision) |
| Kích thước | < 3M | **< 2M params** (đo bằng `fvcore`/`thop`) |
| Global context | 2 Transformer block | GAP + MLP |
| Đánh giá | 3 dev fold | 3 dev fold để chọn cấu hình + **đủ 15 fold LOPO** cho cấu hình chính (đủ tiền) |
| Columbia | Cross-dataset tuỳ chọn | **Bắt buộc**: lưới 5 tư thế đầu × 21 hướng nhìn, đúng loại test cho xung đột đầu–mắt |
| Cắt bỏ | — | Adaptive eye gate, global Transformer, foundation backbone lớn |

---

## 1. Vấn đề mà ý tưởng nhắm vào

- Trong dữ liệu thật, **đầu và mắt quay cùng chiều** (phối hợp mắt–đầu), nên tư thế đầu là shortcut mạnh để đoán gaze.
- Hệ quả đã ghi nhận: MCGaze nêu nhóm failure case là khi hướng đầu và hướng mắt xung đột mạnh. Master plan ERCF §19 cũng lo context trở thành shortcut.
- Cách tăng dữ liệu hiện có không giải quyết điều này:
  - **Novel-view synthesis** (Qin et al. 2022): xoay cả mặt và gaze target cùng một phép rigid, nên **hướng mắt-trong-đầu giữ nguyên**. Chính paper nhận là yếu trên [[EYEDIAP]] FT vì "gaze–head offset lớn".
  - **Gaze redirection** (ST-ED 2020, GazeNeRF 2023, GHR-2D 2025): đổi được hướng mắt nhưng cần mô hình sinh ảnh nặng, có artifact, và tốn GPU.

---

## 2. Eye Transplant: định nghĩa

### Quan hệ hình học

Trong hệ toạ độ camera đã normalize, với $R$ là ma trận xoay đầu và $g$ là vector gaze đơn vị:

- Hướng mắt-trong-đầu của B: $e_B = R_B^\top g_B$
- Đặt lên đầu A: $\boxed{g' = R_A\,R_B^\top\,g_B}$
- Nếu $R_A = R_B$ thì $g' = g_B$ (kiểm tra sanity).

### Quy trình ghép (pixel-level, không cần học)

1. **Chọn cặp:** B cùng subject, **cùng ngày ghi** (cùng ánh sáng/kính), $\angle(R_A, R_B) \le \tau$, $B \ne A$.
2. **Căn hình:** với mỗi mắt, tính phép similarity đưa 2 khoé mắt của B về 2 khoé mắt của A, rồi warp ảnh B.
3. **Mask:** ellipse quanh khoé mắt, mở rộng để chứa cả mí (mí di chuyển theo gaze dọc), không lấy lông mày; làm mềm biên bằng Gaussian.
4. **Khớp màu:** chuyển mean/std mỗi kênh trong vành biên của mask từ A sang patch B.
5. **Trộn:** alpha-blend. **Hai mắt luôn lấy từ cùng một B** để giữ nhất quán hai mắt.
6. **Nhãn:** $g'$ như trên. Box mắt vẫn là của A.
7. Áp với xác suất $p$, **trước** photometric augmentation và flip.

### Vì sao hợp lý về vật lý

Trong patch mắt, vị trí mống mắt so với khoé mắt chủ yếu mã hoá hướng mắt-trong-đầu $e$, còn phối cảnh hốc mắt mã hoá tư thế đầu. Ghép giữ nguyên $e_B$, chỉ sai phần phối cảnh, và sai số này tăng theo độ lệch đầu. Vì vậy **τ là siêu tham số trung tâm**: nhỏ thì nhãn chuẩn nhưng ít phá tương quan, lớn thì phá nhiều nhưng nhãn lệch hơn.

### Điều nó tạo ra

Phân phối biên của $e$ không đổi. Thứ thay đổi là **phân phối kết hợp (đầu, mắt)**: tiến về tích hai phân phối biên, nên phủ được các tổ hợp hiếm như *đầu quay trái, mắt nhìn phải*.

---

## 3. Định vị novelty (tra ngày 08/10/2026, chưa phải tìm kiếm đầy đủ)

| Hướng gần nhất | Khác Eye Transplant ở đâu |
|---|---|
| CutMix (Yun 2019) | Trộn vùng ngẫu nhiên, nhãn trộn theo diện tích; không có hình học |
| Novel-view synthesis (Qin et al. 2022) | Giữ nguyên mắt-trong-đầu; cần tái dựng 3D |
| Gaze/head redirection (ST-ED, GazeNeRF, GHR-2D) | Mô hình sinh; tốn kém; artifact |
| Disentangle + đổi appearance embedding (2305.16140) | Chỉ đổi appearance, gaze và đầu giữ của mẫu gốc |
| Gaze swapping đa view (Bao & Lu) | Đổi feature giữa các view **cùng thời điểm**, không gán lại nhãn hình học |
| Zhu & Deng ICCV 2017 | Tách đầu/mắt **trong kiến trúc**, không sinh dữ liệu |
| Render MetaHuman lưới đầu × mắt (2311.14175) | Dữ liệu tổng hợp hoàn toàn; domain gap |

**Claim:** Eye Transplant là cách tăng dữ liệu đầu tiên mà chúng tôi tìm thấy vừa **không cần mô hình sinh**, vừa **có nhãn tính bằng hình học**, vừa **cố ý phá tương quan đầu–mắt**.

**Việc Ngày 0 (bắt buộc trước khi viết claim vào report):** tìm trên Google Scholar và Semantic Scholar với các từ khoá "eye region swap gaze", "eye transplant gaze augmentation", "head-eye decorrelation augmentation", "gaze label composition head pose"; đọc danh sách citing papers của Qin 2022 và Bao & Lu.

---

## 4. Model: ERCF-Lite (< 2M params)

| Khối | Spec |
|---|---|
| Trunk | MobileNetV3-Small ImageNet (torchvision), lấy F4 (stride 4), F8 (stride 8), F32 (stride 32, 576 kênh) |
| Context | GAP(F32) → MLP → $h \in \mathbb R^{128}$ → coarse head $g_0$ |
| Localizer | Conv nhỏ trên F8 → heatmap L/R + size; soft-argmax. Box **detach** trước khi sample |
| ROI | `grid_sample` 8×12 trên F4 và F8 → 1×1 conv → 64 kênh → 96 token/mắt + PE 2D + embedding L/R |
| Geometry | $(c_x,c_y)$ → Fourier PE; $(\log w,\log h)$ → MLP; gộp thành $g_e \in \mathbb R^{64}$ |
| Attention | Query $q_e = \mathrm{LN}(q^{\text{learn}} + W_h h + W_g g_e)$; 1 lớp cross-attention, 4 head |
| Refine | $(\delta_1,\delta_2)$ trong tangent space của $g_0$, rồi $g = \mathrm{normalize}(g_0 + \delta_1 e_\theta + \delta_2 e_\phi)$ |

**Vì sao ERCF hợp với Eye Transplant:** mắt đi qua nhánh ROI, đầu đi qua context. Khi tương quan đầu–mắt bị phá, model buộc phải đọc mắt từ ROI thay vì đoán từ context. Đây là giả thuyết H2 bên dưới.

**Quy ước cần giữ từ v2:** `grid_sample` dùng pixel-center, `align_corners=False`, chỉ chia stride một lần, có unit test bằng ảnh tổng hợp. Flip: lật box, đổi L↔R, đảo dấu yaw.

---

## 5. Dữ liệu và audit

- **MPIIFaceGaze**: normalize theo Zhang 2018, 224×224 (bản GazeHub). Mỗi ảnh cần: $g$, $R$ đầu đã normalize, ID ngày ghi, 4 khoé mắt trong ảnh đã normalize (chạy MediaPipe Face Mesh trên ảnh normalize, CPU khoảng 30 phút).
- **Columbia Gaze**: 56 người × 5 tư thế đầu (0, ±15°, ±30°) × 21 hướng nhìn. Phải tự normalize (MediaPipe + PnP + normalize như MPII). **Audit quy ước nhãn**: tư thế đầu tương ứng góc camera, các điểm nhìn cố định trên tường, nên phải xác định nhãn gaze là theo đầu hay theo camera trước khi chuyển về vector camera.
- **Audit Eye Transplant**:
  1. Kiểm tra $A = B$ cho ra ảnh gần như không đổi và nhãn không đổi.
  2. Vẽ khoảng 100 mẫu ghép với nhiều mức τ và kiểm tra bằng mắt (đường ghép, màu, kính).
  3. Kiểm tra $g' = R(\text{head}) \cdot$ forward đúng quy ước yaw/pitch của dataset.
- **Nhiễu nhãn:** head pose của MPII fit từ 6 điểm nên có nhiễu vài độ, và lỗi này đi thẳng vào $g'$. Có thể dùng trọng số loss $\lambda_t < 1$ cho mẫu ghép.

---

## 6. Loss và metric

$$\mathcal L = \mathcal L_{\text{ang}}(g) + \lambda_0\,\mathcal L_{\text{ang}}(g_0) + \lambda_b\,\mathcal L_{\text{box}}$$

**Metric:** angular error 3D, trung bình theo subject. Báo cáo thêm hai tập con:

- **Conflict-MPII:** 20% mẫu có $\angle(g, \text{hướng đầu})$ lớn nhất, chia theo từng subject.
- **Columbia theo ô lưới:** heatmap lỗi theo (đầu × mắt), tách riêng các ô "đầu và mắt ngược dấu".

---

## 7. Thí nghiệm

### Thiết kế lõi: 2 × 3 factorial (đủ 15 fold, 3 seed)

| | Không aug | Transplant τ = 0 | Transplant τ = τ* |
|---|---|---|---|
| Global (MobileNetV3-S) | G0 | G1 | G2 |
| ERCF-Lite | E0 | E1 | E2 |

- **τ = 0** là đối chứng quan trọng: có đường ghép và trộn patch nhưng **không** phá tương quan đầu–mắt. Nếu G1/E1 đã tốt bằng G2/E2 thì lợi ích đến từ regularization chứ không phải từ việc phá tương quan.
- **Giả thuyết:**
  - **H1:** τ* giảm lỗi trên Conflict-MPII và ô xung đột Columbia, còn lỗi trung bình MPII không tệ hơn quá 0.1°.
  - **H2:** lợi ích ở ERCF-Lite lớn hơn ở Global (tương tác).
  - **H3:** τ = 0 ≈ không aug.
- **Kill criterion:** nếu H1 thất bại với cả τ = 15° và τ = 25° trên Columbia thì ý tưởng không hiệu quả. Khi đó báo cáo như kết quả âm và lùi về câu chuyện kiến trúc của v2.

### Phụ (3 dev fold: p00, p05, p10; 1 seed)

- Quét τ ∈ {5, 10, 15, 25}° và p ∈ {0.3, 0.5}, chọn τ\*.
- ERCF nội bộ trên E2: Reference-ROI vs Predicted-ROI, query có điều kiện vs không điều kiện, A0_Aux (có loss box nhưng không dùng ROI).
- **Eye-reliance test** (không train thêm): ghép mắt ở test time trên subject held-out, đo hệ số góc giữa thay đổi dự đoán và thay đổi nhãn hình học. Gần 1 nghĩa là model đọc mắt; gần 0 nghĩa là model đoán từ đầu. Đây là diagnostic, không phải metric chính vì có rủi ro vòng lặp với aug.

---

## 8. Ngân sách Colab (100$ ≈ 1000 compute unit)

| GPU | CU/giờ (đo bởi cộng đồng, 3/2026) | Số giờ với 100$ |
|---|---|---|
| T4 | ~1.2 | ~840 |
| **L4 (khuyên dùng)** | ~1.7 | ~585 |
| A100 40GB | ~5.4 | ~185 |

**Ước lượng nhu cầu** (đo lại ở Ngày 1): model < 2M params ở 224px gần như bị nghẽn ở khâu đọc dữ liệu. Giả sử khoảng 20 phút/fold trên L4:

- Lõi: 6 cấu hình × 15 fold × 3 seed = 270 run ≈ 90 giờ ≈ 150 CU (khoảng 15$).
- Phụ: khoảng 40 run ≈ 15 giờ.
- **Tổng khoảng 20–30$**, còn dư nhiều cho chạy lại.

**Mẹo Colab:**
- Copy dataset (dạng `.npy` uint8 hoặc LMDB) vào `/content` thay vì đọc từ Drive.
- Lưu checkpoint lên Drive mỗi epoch vì Colab hay ngắt kết nối.
- Không dùng A100: model nhỏ không tận dụng được, đốt CU gấp khoảng 3 lần L4.

---

## 9. Lộ trình 7 ngày

| Ngày | Việc | Đầu ra |
|---|---|---|
| 0 (nửa ngày) | Kiểm tra novelty (§3) | Danh sách paper gần nhất |
| 1 | Pipeline MPII + landmark + head R; cài Eye Transplant + audit; đo thời gian/fold | Ảnh audit, bảng thời gian |
| 2 | Normalize Columbia + audit nhãn; G0/E0 trên 3 dev fold | Baseline |
| 3 | Quét τ/p; ablation nội bộ ERCF | Chọn τ\*, p\* |
| 4 | Chạy lõi 6 cấu hình × 15 fold × 3 seed (để chạy qua đêm) | Checkpoint |
| 5 | Đánh giá: MPII, Conflict-MPII, Columbia theo ô lưới, eye-reliance | Bảng + heatmap |
| 6–7 | Hình hoá, report, poster | Report + poster |

---

## 10. Để sau

- Feature-level transplant (đổi token mắt giữa hai mẫu trong batch, nhãn như trên): rẻ hơn nữa nhưng context vẫn chứa thông tin mắt qua receptive field.
- Distill từ teacher lớn (UniGaze/DINOv3) xuống ERCF-Lite, khi có thêm ngân sách.
- Foveated glimpse: mặt độ phân giải thấp + glimpse mắt độ phân giải cao từ ảnh gốc.
- Áp Eye Transplant lên ETH-XGaze (dải tư thế đầu rộng).

## 11. Cần sửa trong Planning Report (đã duyệt)

- **Problem & Motivation:** thêm xung đột đầu–mắt và Eye Transplant làm đóng góp chính.
- **Datasets:** Columbia chuyển từ "cross-dataset" thành "head–eye conflict evaluation".
- **Available Code:** ResNet-18 → MobileNetV3-Small; `roi_align` + template matching → `grid_sample` + landmark MediaPipe.
- **Evaluation:** thêm bảng factorial 2 × 3 và đủ 15 fold.

## Liên quan

- [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]] · [[ERCF v2 — Planning Report]]
- [[ERCF (Eye-ROI Context Fusion)]] · [[ERCF — Kiểm soát context conditioning]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]] · [[MPIIGaze]]