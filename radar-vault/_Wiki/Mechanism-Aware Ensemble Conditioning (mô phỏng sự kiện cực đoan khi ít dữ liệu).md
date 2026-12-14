---
type: concept
aliases:
- Mechanism-Aware Ensemble Conditioning
- FiLM-STORN
- ensemble conditioning extreme events
- mô phỏng cực đoan ít dữ liệu
summary: "Dùng ensemble nhỏ của simulator rẻ làm cảm biến bất ổn, đưa vào surrogate qua FiLM; học đuôi cực đoan với 1/20 dữ liệu (NeurIPS 2026 oral)"
tags:
- type/concept
sources:
- 2026-12-14_Mechanism-Aware_Ensemble_Conditioning_fo
updated: '2026-12-14'
status: draft
source_count: 1
---

# Mechanism-Aware Ensemble Conditioning (mô phỏng sự kiện cực đoan khi ít dữ liệu)

> 📄 *Mechanism-Aware Ensemble Conditioning for Data-Limited Emulation of Extreme Events* · **NeurIPS 2026 oral** · Isabella S Thiel, Juan M. Bello-Rivas, Yannis Kevrekidis, Themistoklis Sapsis · [OpenReview](https://openreview.net/forum?id=b0AOZbejEk) · [PDF](https://openreview.net/pdf/f41b0bda133b4cde218c9cfc62029220ec456c0e.pdf)
> ⚠️ Viết từ bản tóm lược (Lacuna Research), **chưa đọc toàn văn PDF**.

## Vấn đề

Muốn có **surrogate** (mô hình ML thay simulator đắt) dự báo đúng **thống kê sự kiện cực đoan** — sóng dữ, thời tiết cực đoan — nhưng chỉ có **một đoạn dữ liệu độ phân giải cao ngắn**. Sự kiện hiếm gần như không xuất hiện → surrogate học tốt phần "bình thường", **bỏ sót đuôi phân phối**.

Góc nhìn động lực học: trong hệ hỗn loạn, cực đoan không phải "rút thăm xui" từ một phân phối cố định, mà xảy ra khi hệ **đi vào vùng bất ổn cục bộ**, nơi nhiễu nhỏ bị khuếch đại nhanh theo vài hướng.

Cách lai trước đây: chạy mô hình vật lý **thô, rẻ**, "nudge" (kéo nhẹ) về dữ liệu thật để quỹ đạo khớp khi huấn luyện — nhưng chỉ dùng để căn quỹ đạo, **bỏ phí hình học cục bộ** quanh quỹ đạo.

## Ý tưởng: ensemble nhỏ = "cảm biến bất ổn"

```
Mô hình rẻ (nudged) ── quỹ đạo gốc ●────────────●
                     + M quỹ đạo nhiễu nhỏ   ↗ ↘  (trải ra mạnh theo hướng bất ổn)
                                         │
                       độ trải (hiệp phương sai) = hướng hệ đang khuếch đại
                                         │
                     nén → mean/std → MLP → FiLM (γ, β)
                                         │
              backbone surrogate có sẵn (STORN / transformer) được scale/shift
```

1. **Cảm biến**: khi huấn luyện, chạy thêm **M thành viên** (chỉ cần M=2) bơm nhiễu Brownian nhỏ vào mô hình rẻ. Tác giả **chứng minh**: ở chế độ nhiễu nhỏ, hiệp phương sai ensemble tiến hoá theo đúng toán tử tuyến tính hoá chi phối bất ổn thời gian hữu hạn → đầu dò **không cần Jacobian, không sửa code simulator**. Khác EnKF: mục đích không phải đo "bất định", mà đo **hình học**.
2. **Cắm vào mạng**: nén độ trải thành thống kê gọn → MLP nhỏ → tham số **FiLM** scale/shift trạng thái ẩn của backbone. Khi triển khai **không cần ground truth**, chỉ chạy mô hình rẻ.

## Kết quả

Hai benchmark tổng hợp: ODE hỗn loạn 3D ($T_{train}=150$, đánh giá trên $T_{test}=500$; đối chiếu mode OTD thật) và dòng **quasi-geostrophic (QG) baroclinic hai lớp** có địa hình đáy, backbone xác suất hồi quy **STORN**.

| Benchmark | Kết quả |
|---|---|
| ODE hỗn loạn 3D (transformer residual-attention) | Sai số tần suất vượt phân vị 99 ($E_{99}$) giảm **26,3%** (0,0056 → 0,0041) |
| Dòng QG hai lớp (thật 128×128, rẻ 24×24), $T_{train}=50$ | log-L1 đuôi 11,970 → **8,2959**; KL 0,07079 → **0,03646** |
| Như trên, so với STORN train **$T_{train}=1000$ (gấp 20 lần dữ liệu)** | sai số tần suất vượt ngưỡng TB 0,11726 → **0,07199** — thắng cả bản nhiều dữ liệu |

- Ở bài 3D, vector riêng dẫn đầu của ensemble "bật sáng" đúng các cửa sổ bùng phát mà mode OTD thật chỉ ra.
- **Vùng Goldilocks của nhiễu σ**: quá nhỏ → ensemble sụp về quỹ đạo gốc; quá lớn → nhiễu lấn át động lực → chứng tỏ mạng dùng **hình học thật**, không chỉ hưởng lợi điều chuẩn ngẫu nhiên.
- Bài học: **đưa đúng tín hiệu** cho backbone có sẵn hiệu quả hơn xây mạng to hơn.

## Hạn chế

- Giả định động lực **trơn, tuyến tính hoá được cục bộ**, nhiễu nhỏ, có spectral gap → **không bao** shock, chuyển chế độ đột ngột, hệ lai.
- Mô hình thô đã khớp tốt thì ít lợi; dữ liệu quá ít thì đuôi tốt lên nhưng trung bình có thể chưa sửa đủ.
- Tốn thêm tính toán khi huấn luyện (M thành viên) → chỉ đáng khi mô hình rẻ thật sự rẻ hơn nhiều.
- Chỉ thử trên **2 benchmark tổng hợp**, chưa có dữ liệu quan trắc thật.
- Không phải dự báo **khi nào** một sự kiện cụ thể xảy ra (như động đất ngày nào), mà học **thống kê** cực đoan (kiến thức nền, không từ nguồn).