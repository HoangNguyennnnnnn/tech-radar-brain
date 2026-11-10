---
type: concept
tags:
- type/note
- project/ercf
updated: "2026-11-10"
status: "archived"
aliases:
- ERCF Foundation
summary: 'Plan ERCF v3: thay backbone tự train bằng vision foundation model (DINOv3 ConvNeXt-T, đối chứng UniGaze-B) + giữ lõi self-localized eye ROI, geometry/context-conditioned attention, residual trên mặt cầu. Kế thừa và thay thế plan v2.'
---

# ERCF v3 — Foundation-backed Self-Localized Gaze Refinement

> **Ảnh mặt đã normalize → foundation backbone có feature đa tầng → coarse gaze từ global context → tự định vị 2 mắt → lấy mẫu feature mắt độ phân giải cao → attention có điều kiện (context + geometry) → refine trên mặt cầu.**

Kế thừa [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]] và [[ERCF v2 — Planning Report]]. Giữ nguyên lõi khoa học của v2; thay đổi lớn nhất là **foundation**: bỏ backbone train từ đầu (MobileFaceNet / ResNet-18) và dùng một vision foundation model có feature đa tầng.

---

## 0. Thay đổi so với v2 (tóm tắt)

| | v2 | v3 |
|---|---|---|
| Backbone | MobileFaceNet trunk (tự cắt GDConv), ngân sách < 3M params | **DINOv3 ConvNeXt-Tiny** (29M, distill từ ViT-7B), đối chứng **UniGaze-B** và ResNet-18 ImageNet |
| Global context | 2 Transformer block trên F16 | Pool trực tiếp stage cuối của backbone, bỏ Transformer riêng |
| Nguồn box mắt | MediaPipe / template matching | Eye corners từ landmark (MPIIFaceGaze có sẵn hoặc MediaPipe trên ảnh đã normalize), chọn 1 nguồn trong Data Audit |
| Câu hỏi khoa học | ROI + conditioning có giúp không? | ROI + conditioning **có còn giúp trên nền foundation mạnh** không? |
| Cắt bỏ | — | Adaptive eye gate, global Transformer, Columbia (chuyển sang tuỳ chọn), số liệu SOTA chưa kiểm chứng |

---

## 1. Định vị novelty

Không claim novelty ở coarse-to-fine, eye ROI hay việc dùng foundation model. Tất cả đã có tiền lệ:

| Công trình | Đã làm | ERCF v3 khác ở đâu |
|---|---|---|
| CA-Net (Cheng et al., AAAI 2020) | Coarse gaze từ mặt + residual từ mắt | Mắt lấy từ feature map dùng chung, không phải ảnh crop riêng |
| MCGaze (2023) | Shared backbone + ROI đầu/mặt/mắt | ROI **tự định vị** + query được điều kiện hoá bởi hình học box |
| [UniGaze](https://arxiv.org/abs/2502.02307) (WACV 2026) | MAE trên ~1.66M ảnh mặt, ViT-B/L/H; mạnh nhất ở cross-dataset | Dùng làm baseline foundation chuyên gaze; ERCF là head gắn lên foundation |
| [Gaze-LLE](https://arxiv.org/abs/2412.09586) (CVPR 2025) | Frozen DINOv2 + decoder nhẹ cho **gaze target** | Cùng triết lý "foundation đóng băng + head nhẹ", nhưng bài toán gaze **direction** |
| [DistillGaze](https://arxiv.org/abs/2604.02509) (2026) | DINOv3 ViT-B làm teacher, distill xuống student 256K params (ảnh mắt IR) | Gợi ý hướng mở rộng: distill ERCF xuống model nhẹ |

**Claim đề xuất:** Foundation feature mang tín hiệu gaze nhưng ở stride thô (16–32) chi tiết đồng tử bị nén. ERCF lấy mẫu feature mắt ở stride 4/8, điều kiện hoá theo context và hình học box, và kiểm tra **phần lợi còn lại sau khi đã có foundation global baseline mạnh**. Nếu phần lợi bằng 0, đó cũng là một kết quả có thể báo cáo.

Tham chiếu (cùng dataset, khác protocol, không so trực tiếp): FGI-Net 3.74° (1.51M params), GazeTR-Hybrid 4.00°, UniGaze-H within-dataset 4.07° và leave-one-dataset-out 4.51° trên MPIIFaceGaze, GMGaze báo cáo 2.49° (dùng CLIP). Mục tiêu thực tế: **thắng A0 cùng backbone**, không phải đuổi số SOTA.

---

## 2. Nghiên cứu foundation: chọn backbone nào

### Ứng viên

| Backbone | Params | Feature đa tầng | Ưu | Nhược |
|---|---|---|---|---|
| **DINOv3 ConvNeXt-T** | 29M | Có: stride 4/8/16/32 (96/192/384/768 kênh) | Khớp sẵn thiết kế F4/F8/F16 của v2, `grid_sample` lên stride 4 không cần hack | Pretrain trên ảnh tổng quát, không chuyên mặt; license DINOv3 |
| DINOv3 ViT-S/16 | 21M | Không: 1 lưới 14×14 ở 224px | Dense feature mạnh | Mắt chỉ chiếm ~1–2 patch ở 224px; phải tăng lên 448px (4× token) |
| UniGaze-B (MAE mặt) | ViT-B (~86M) | Không | Chuyên mặt, cross-dataset rất tốt, có `pip install unigaze` | Patch 16 thô; license **phi thương mại**; stack cũ (`torch 2.0.1`, `timm 0.3.2`) |
| ResNet-18 ImageNet | 11M | Có | Baseline đã duyệt ở Planning Report, rẻ | Yếu nhất |

**Chốt:** ERCF chạy trên **DINOv3 ConvNeXt-T**. UniGaze-B và ResNet-18 chỉ dùng cho A0 (global-only) để định vị mức foundation.

### Hai bằng chứng trái chiều cần tự kiểm chứng

- [Probe frozen feature](https://arxiv.org/abs/2603.06459) (2026): DINOv3 dẫn đầu khi probe gaze trên MPIIFaceGaze (R² 0.787, MAE 3.14°). Protocol khác LOPO và không phải angular error 3D, nên **không dùng con số này làm baseline**.
- DistillGaze (2026): linear probe DINOv3 thua model nhỏ train trên synthetic (5.47° so với 3.48°), vì **embedding gom cụm theo người chứ không theo gaze**. Sau khi adapt in-domain thì gaze tách ra được.

→ **Không giả định frozen là đủ.** Bước F0 phải so: frozen / chỉ fine-tune stage 3–4 / full fine-tune (hoặc LoRA nếu dùng ViT).

---

## 3. Pipeline

```mermaid
flowchart TD
    I["Ảnh mặt normalize 224×224"] --> B["DINOv3 ConvNeXt-T"]
    B --> F4["F4 · stride 4 · 96ch"]
    B --> F8["F8 · stride 8 · 192ch"]
    B --> F32["F32 · stride 32 · 768ch"]
    F32 --> H["Context h (pool + MLP, 256D)"]
    H --> G0["Coarse gaze g0 (vector 3D)"]
    F8 --> L["Eye localizer: heatmap + size"]
    L --> BOX["Box L/R"]
    F4 & F8 & BOX --> ROI["grid_sample → token mắt"]
    BOX --> GEO["Geo encoding g_e"]
    H & GEO --> Q["Query có điều kiện"]
    ROI & Q --> CA["Cross-attention từng mắt → z_L, z_R"]
    CA & H & G0 --> REF["Refine head → Δ trong tangent space"]
    G0 & REF --> OUT["Gaze cuối"]
```

### Các module (chỉ giữ chi tiết cần cho implement)

1. **Context:** GAP của F32 → MLP → $h\in\mathbb R^{256}$ → coarse head ra $g_0$.
2. **Localizer:** trên F8 (28×28), heatmap 2 kênh (L, R) + soft-argmax cho tâm, sigmoid cho $(w,h)$. **Mặc định detach box trước `grid_sample`** để chặn ROI drift; ablation riêng cho trường hợp cho gradient chảy qua.
3. **ROI sampling:** `grid_sample` 8×12 trên F4 và F8 (upsample F8 lên cùng grid), concat → 1×1 conv → 128 kênh → 96 token/mắt + positional encoding 2D cục bộ + embedding mắt L/R. Quy ước toạ độ: pixel-center, `align_corners=False` ở mọi nơi, chỉ chia stride **một lần**. Unit test bằng ảnh tổng hợp có ô vuông ở toạ độ biết trước.
4. **Geometry:** $(c_x,c_y)$ → Fourier PE; $(\log w,\log h)$ → MLP; gộp thành $g_e\in\mathbb R^{128}$.
5. **Conditioned query:** $q_e=\mathrm{LN}(q^{\text{learn}}+W_h h+W_g g_e)$ → cross-attention trên 96 token → $z_e$.
6. **Refine trên mặt cầu:** từ $g_0$ lấy 2 vector tiếp tuyến $e_\theta,e_\phi$; head dự đoán $(\delta_1,\delta_2)$; $g=\mathrm{normalize}(g_0+\delta_1e_\theta+\delta_2e_\phi)$.
   Ghi chú trung thực: với phạm vi góc của MPIIFaceGaze, cộng thẳng yaw/pitch gần như không gặp wrap-around. Tangent-space chọn vì rẻ và đúng hình học, **không phải nguồn cải thiện**, nên không cần ablate.

---

## 4. Dữ liệu và Data Audit (làm đầu tiên)

- **Một pipeline duy nhất:** MPIIFaceGaze normalize theo Zhang et al. 2018, 224×224. UniGaze cũng xác nhận bỏ normalize làm tệ hẳn kết quả.
- **Nguồn box mắt (chọn 1):** (a) 4 eye corners có sẵn trong annotation MPIIFaceGaze, biến đổi qua **cùng ma trận normalize** của ảnh; (b) chạy MediaPipe Face Mesh trên ảnh đã normalize. Box: tâm = trung điểm 2 khoé, $w=k\cdot$ khoảng cách khoé, $h=r\cdot w$; cố định $k,r$ sau khi vẽ kiểm tra.
- **Audit bắt buộc:** vẽ box sau toàn bộ preprocessing **và** augmentation trên ~50 ảnh thuộc nhiều subject.
- **Horizontal flip:** lật box, đổi L↔R, đảo dấu yaw (hoặc $g_x$) theo quy ước của hệ toạ độ đã normalize.
- **Normalize ảnh đầu vào** theo mean/std của backbone đang dùng (DINOv3 ≠ UniGaze).

---

## 5. Loss và metric

$$\mathcal L=\mathcal L_{\text{ang}}(g)+\lambda_0\,\mathcal L_{\text{ang}}(g_0)+\lambda_b\,\mathcal L_{\text{box}}+\lambda_m\,\mathcal L_{\text{heatmap}}$$

- $\mathcal L_{\text{ang}}$: L1 trên (yaw, pitch) hoặc $1-\cos$; chọn 1 và giữ cố định.
- **Metric báo cáo:** angular error 3D (độ), mean ± std theo subject.
- **Multitask confounder:** A0_Aux (có loss box nhưng không dùng ROI) là đối chứng bắt buộc.

---

## 6. Ablation (gọn, theo ngân sách 7 ngày)

**F0: chọn foundation** (global-only, 3 dev fold)

| ID | Backbone | Chế độ |
|---|---|---|
| F0-R18 | ResNet-18 ImageNet | full fine-tune (baseline đã duyệt) |
| F0-D3f | DINOv3 ConvNeXt-T | frozen + head |
| F0-D3p | DINOv3 ConvNeXt-T | fine-tune stage 3–4 |
| F0-UG | UniGaze-B | fine-tune (theo recipe gốc) |

Chọn chế độ DINOv3 tốt hơn (f hoặc p) và cố định cho mọi config A.

**A: đóng góp của ERCF** (cùng backbone, cùng split, cùng epoch)

| ID | Cấu hình | Câu hỏi |
|---|---|---|
| A0 | = F0 đã chọn | Mốc |
| A0_Aux | A0 + localizer loss, ROI không vào gaze | Multitask có tự giúp không? |
| A2_Pred | + ROI mean pooling (box dự đoán) | Crop mắt thuần có giúp không? |
| A3_Ref | Full ERCF, box từ landmark | Trần khi box "chuẩn" |
| A3_Pred | Full ERCF, box tự định vị | Kết quả triển khai thật |

**Robustness (không cần train thêm):** eval A3_Ref dưới nhiễu box dịch tâm 5/10/20%; phân tích riêng tập con có |gaze − head pose| lớn (shortcut context).

**Dev folds:** 3 subject (p00, p05, p10) chỉ để chọn cấu hình, không gọi là LOPO. Nếu còn GPU: chạy A0 và A3_Pred đủ 15 fold để báo cáo cuối.

**Ngân sách:** (4 + 4) config × 3 fold = 24 run (A0 dùng lại F0). Đo thời gian/run ở Ngày 1; nếu vượt ngân sách thì rút F0 về 1 fold trước, không cắt A.

---

## 7. Lộ trình 7 ngày

| Ngày | Việc | Đầu ra |
|---|---|---|
| 1 | Data pipeline + Data Audit + unit test `grid_sample`; đo thời gian/epoch của từng backbone | Ảnh audit, bảng thời gian |
| 2 | F0 (4 backbone × 3 fold) | Chọn foundation và chế độ fine-tune |
| 3–4 | Implement ERCF head; chạy A0_Aux, A2_Pred, A3_Ref, A3_Pred | Bảng ablation |
| 5 | Stress test box, phân tích head–gaze conflict; (tuỳ chọn) 15 fold cho A0/A3_Pred, cross-dataset Columbia | Bảng robustness |
| 6–7 | Hình hoá (attention map, box), báo cáo, poster | Report + poster |

**Điểm dừng:** nếu sau ngày 2 F0-UG thắng DINOv3 rõ rệt (>0.3°) thì vẫn giữ DINOv3 cho ERCF (cần stride 4/8), nhưng báo cáo UniGaze như trần global-only.

---

## 8. Để sau (không làm trong 7 ngày)

- Adaptive eye gate / reliability fusion.
- Distill ERCF (teacher DINOv3) xuống student < 3M params, theo hướng DistillGaze. Đây là cách lấy lại claim "lightweight" của v2 một cách hợp lệ.
- Tương tác 2 mắt, multi-query, video.

---

## 9. Cần cập nhật trong Planning Report (đã duyệt)

- "ResNet-18" → "ResNet-18 baseline + DINOv3 ConvNeXt-T foundation backbone".
- "torchvision.ops.roi_align + OpenCV template matching" → "`grid_sample` khả vi + box từ eye-corner landmarks".
- Thêm UniGaze, DINOv3 vào Relevant Papers.

## Liên quan

- [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]]
- [[ERCF v2 — Planning Report]]
- [[ERCF (Eye-ROI Context Fusion)]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]] · [[GazeTR]] · [[MPIIGaze]]
