---
aliases:
- MoveBench
- MOVEBENCH
- MoveBench-Mini
- wildlife movement forecasting
source_count: 1
sources:
- 2026-12-14_arxiv_260915780_MoveBench_A_Benchmark_for_Glob
status: draft
summary: 'Benchmark đầu tiên quy mô toàn cầu cho dự báo xác suất quỹ đạo động vật:
  2,6M điểm GPS, 110 loài, 160 lớp môi trường (Best Paper E&D NeurIPS 2026)'
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# MoveBench (benchmark dự báo di chuyển động vật hoang dã)

> 🏆 **Best Paper — track Evaluations & Datasets, NeurIPS 2026** · *MoveBench: A Benchmark for Global-Scale Wildlife Movement Forecasting* · Justin Kay, Sara Beery (MIT) và ~30 đồng tác giả (Smithsonian, các nhóm sinh thái di chuyển…) · arXiv [2609.15780](https://arxiv.org/abs/2609.15780)

## Vấn đề

Dự báo quỹ đạo đã tiến bộ mạnh với **người và xe** — nhưng các benchmark đó dùng dữ liệu đi trên mạng lưới đường và chấm **một điểm dự đoán**. Động vật hoang dã khác hẳn:

- **Không bị ràng buộc không gian**: xe đi theo đường, nai/chim/rùa biển đi đâu cũng được.
- **Rất ngẫu nhiên**: cùng một con, cùng chỗ, cùng giờ vẫn có thể rẽ nhiều hướng.
- **Phụ thuộc môi trường**: thời tiết, thảm thực vật, địa hình, con người.

Ngành sinh thái di chuyển (movement ecology) có nhiều phương pháp nhưng **chưa có bộ dữ liệu và thước đo chung** để so sánh công bằng — mỗi paper tự chọn dữ liệu, tự chọn cách chấm.

## Bộ dữ liệu

| Thành phần | Con số |
|---|---|
| Điểm GPS đã làm sạch | **2,6 triệu**, từ **800+ cá thể**, **110 loài**, **127 quốc gia** |
| Nguồn | Movebank (phần giấy phép Creative Commons, có DOI), tổng quan tài liệu, khảo sát chuyên gia Movement Biodiversity Observation Network → 147 bộ thô → lọc + tuyển tay |
| Chia tập (theo từng nghiên cứu) | train 1.120.127 điểm · **temporal test** 965.233 (các điểm muộn hơn của chính những cá thể đã train) · **individual test** 537.781 (cá thể **chưa từng thấy**) |
| Tầm dự báo | 1 giờ, 12 giờ, 1 ngày, 7 ngày |
| Bản nhỏ | MoveBench-Mini: 10 nghiên cứu (chim, thú, một loài biển, một loài bò sát) |

### 160 lớp môi trường kèm theo

Mỗi điểm GPS có "ảnh" môi trường 101×101 pixel xung quanh, ở 4 độ phân giải → **10,4 triệu chồng raster, 1,6 tỷ lớp, hơn 2 nghìn tỷ giá trị đo**.

| Nhóm | Số lớp |
|---|---|
| Thời tiết & khí hậu | 51 |
| Thảm thực vật & lớp phủ đất | 34 |
| Biển | 6 |
| Độ cao địa hình (DEM) | 4 |
| Tác động con người | 1 |
| Embedding AlphaEarth (Google DeepMind) | 64 |

Thêm 3 biến chuyển động và 4 biến thời gian (suy ra, không phải môi trường).

## Cách chấm điểm — dự báo xác suất

```
Kiểu cũ (điểm):    "6h con nai ở X"            → chấm khoảng cách tới điểm thật (L2)
                                                 ⚠ thưởng cho việc đoán "trung bình" giữa 2 hướng
                                                   — chỗ mà con vật KHÔNG BAO GIỜ tới
Kiểu MoveBench:    "phân phối nơi nó có thể ở" → chấm bằng ENERGY SCORE
```

- Thước đo chính: **[[Energy score (thước đo dự báo xác suất)|energy score]]** — một *[[Energy score (thước đo dự báo xác suất)|proper scoring rule]]* chỉ cần **mẫu** rút từ phân phối dự báo (không cần mật độ tường minh như log-likelihood). Thấp hơn = tốt hơn.
- Chuẩn hoá theo quãng đường di chuyển trung bình của từng nghiên cứu, sao cho dự báo "đứng yên" luôn được 1 → dễ so giữa loài chim bay xa và loài bò sát đi chậm.

## Các họ phương pháp được so sánh

| Họ | Phương pháp |
|---|---|
| Baseline | "đứng yên"; correlated random walk (CRW — đi ngẫu nhiên có quán tính hướng) |
| Thống kê | [[Step-selection function (SSF, iSSF)|iSSF]] ([[Step-selection function (SSF, iSSF)|integrated step-selection function]]) đầu tuyến tính |
| Học máy | [[Step-selection function (SSF, iSSF)|iSSF]] đầu MLP |
| Deep learning | [[Step-selection function (SSF, iSSF)|deepSSF]] (CNN đọc raster); MoveFormer (transformer, train chung nhiều nghiên cứu) |

## Phát hiện chính

1. **Cá thể đã quen thì dễ, cá thể mới thì khó**: đa số phương pháp thắng CRW trên temporal test nhưng **không** thắng trên individual test.
2. **[[Step-selection function (SSF, iSSF)|deepSSF]] học thuộc từng con**: tốt nhất trên temporal test nhưng **kém hơn cả CRW** trên individual test → dấu hiệu overfit theo cá thể.
3. **MoveFormer cân bằng nhất**: trung bình tốt nhất trên cả hai tập, nhì sát nút ở temporal.
4. **Deep learning không chắc thắng mô hình tuyến tính**: không vượt [[Step-selection function (SSF, iSSF)|iSSF]] tuyến tính một cách ổn định.
5. **Embedding AlphaEarth > biến môi trường truyền thống** trung bình; gộp cả hai không giúp đa số phương pháp (trừ [[Step-selection function (SSF, iSSF)|iSSF]]-MLP).

## Giới hạn (tác giả nêu)

- Dùng để **đánh giá phương pháp**, không để rút kết luận sinh thái tổng quát.
- Kế thừa thiên lệch lấy mẫu theo loài và địa lý (loài/vùng được gắn GPS nhiều hơn).
- Lấy trung bình qua nhiều loài làm mất sắc thái sinh học.
- Dữ liệu, code, pipeline chuẩn bị raster (gói Python) công bố sau khi được nhận.

## Ứng dụng

Thiết kế khu bảo tồn và hành lang di cư, dự báo xung đột người–động vật (đường [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]], nông trại), đánh giá tác động biến đổi [[Radar — Tác động môi trường và năng lượng từ các trung tâm dữ liệu AI|khí hậu]] lên tuyến di chuyển.

## Liên quan
- [[Step-selection function (SSF, iSSF)]] · [[Energy score (thước đo dự báo xác suất)]]
- Cùng nhóm Sara Beery tại NeurIPS 2026: [[ACORN (Active Continuous-Score Occupancy Modeling)]]