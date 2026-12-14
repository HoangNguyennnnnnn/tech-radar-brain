---
type: concept
tags:
- type/concept
sources:
- 2026-12-14_PVRF_All-in-one_Adverse_Weather_Removal_
updated: '2026-12-14'
status: draft
source_count: 1
aliases:
- PVRF
- All-in-one Adverse Weather Removal
- Prior-modulated and Velocity-constrained Rectified Flow
- khử thời tiết xấu all-in-one
summary: "Một mô hình khôi phục ảnh mưa/tuyết/sương/thiếu sáng (kể cả trộn lẫn), dùng VLM chẩn đoán mềm + rectified flow residual (NeurIPS 2026 poster)"
---

# PVRF (khôi phục ảnh mọi loại thời tiết xấu bằng rectified flow)

> 📄 *All-in-one Adverse Weather Removal via Prior-modulated and Velocity-constrained Rectified Flow* · NeurIPS 2026 poster · Wei Dong, Han Zhou, Terry Ji, Guanhua Zhao, Shahab Asoodeh, Yulun Zhang, Guangtao Zhai, Jun Chen, Xiaohong Liu · [OpenReview](https://openreview.net/forum?id=t5syQ7vPjU) · [PDF](https://openreview.net/pdf/447b91e1d76165569698b04dc0342157af45a2b0.pdf)
> ⚠️ Viết từ bản tóm lược (Lacuna Research), **chưa đọc toàn văn PDF**.

## Vấn đề

Muốn **một mạng duy nhất** làm sạch ảnh bị mưa, tuyết, sương mù, thiếu sáng, mờ — kể cả khi **trộn lẫn** (tối + sương + mưa). Hai bức tường:

```
① Chẩn đoán cứng: phân loại one-hot "100% tuyết, 0% tối" → ảnh vừa tuyết vừa tối thì chỉ sửa tuyết, cảnh vẫn đen
② Perception–distortion: tối ưu sai số pixel → ảnh an toàn nhưng MỜ
                          dùng diffusion → ảnh SẮC nhưng BỊA chi tiết không có thật
```

## Phương pháp (2 giai đoạn)

```
Ảnh xấu ──► VLM đóng băng (hỏi Có/Không + định nghĩa) ──► xác suất mềm loại thời tiết
                                                       └─► điểm visibility / contrast / sharpness
   │
   ▼
[Giai đoạn 1] AdaIR + AMN + WWA ──► ảnh "anchor" trung thực (hơi mịn)
   │
   ▼
[Giai đoạn 2] rectified flow trong không gian residual ──► ảnh sắc nét mà không bịa
```

1. **AWR-QA (zero-shot)**: không train bộ phân loại thời tiết; hỏi VLM câu Có/Không kèm định nghĩa ngắn (tránh nhầm tuyết với mưa), lấy **logit token** thành vector xác suất mềm; hỏi thêm mức visibility, contrast, sharpness từ tốt → kém.
2. **Giai đoạn 1 — anchor**: cắm 2 khối vào backbone AdaIR:
   - **AMN** (Attribute-Modulated Normalization): scale/shift đặc trưng theo điểm thuộc tính liên tục.
   - **WWA** (Weather-Weighted Adapter): mỗi loại thời tiết một nhánh conv, trộn kết quả theo xác suất mềm.
3. **Giai đoạn 2 — rectified flow** (học đường thẳng từ ảnh nhiễu tới ảnh sạch), cải tiến PMRF:
   - **Nhiễu thích nghi**: độ khó ảnh (từ độ bất định + độ nặng do VLM đánh giá) quyết định lượng nhiễu Gaussian thêm vào anchor, $\delta \in [0.025, 0.1]$ — ảnh dễ ít nhiễu (giữ trung thực), ảnh khó nhiều nhiễu (đủ chỗ tái tạo).
   - **Residual + terminal-consistent**: dự đoán *phần chênh* so với anchor, nhân đầu ra mạng với $t(1-t)$ → tại $t=1$ bằng 0, bảo đảm **theo cấu trúc** dòng chảy rơi đúng đích.

## Kết quả

| Thí nghiệm | PVRF | So sánh |
|---|---|---|
| Setting I (sương, mưa, tuyết) — PSNR TB | **30,33 dB** | AdaIR 29,19 dB (+1,14) |
| Setting I — FID (thấp = thật hơn) | **10,18** | 14,37 |
| Setting III (5 tác vụ) | thắng cả 5 trên PSNR/SSIM/LPIPS | — |
| CDD-11 thiếu sáng + sương (zero-shot) — MUSIQ | **52,65** | Histoformer 44,51 |

Ablation: chỉ tăng tham số AdaIR 29,19 → 29,49 dB; thêm AMN + WWA → **30,52 dB**. Giai đoạn 2: PMRF thường 28,27 dB → đủ các cải tiến 30,33 dB.

Dữ liệu: Reside-6K, Rain100H, Snow100K-L, LOLv2-Real, GoPro, LOL; tổng quát hoá trên HIDE, MEF, NPE, DICM, RealRain-1k, CDD-11.

## Hạn chế

- Paper **không có mục hạn chế**; chưa nói **chi phí gọi VLM mỗi ảnh lúc suy luận** (quan trọng nếu chạy thời gian thực).
- Đầu ra là **ảnh đẹp cho người xem**; paper không đo lợi ích cho detector phía sau (kiến thức nền, không từ nguồn).
- Benchmark tuyết là Snow100K-L (tuyết tổng hợp); chưa thấy test tuyết dày thật vùng lạnh (kiến thức nền, không từ nguồn).

## Liên quan
- [[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)]] — cùng nhắm thời tiết xấu nhưng giải ở tầng **phát hiện vật thể** thay vì làm sạch ảnh.