---
type: concept
tags:
- type/concept
sources:
- 2026-12-14_arxiv_260915780_MoveBench_A_Benchmark_for_Glob
updated: '2026-12-14'
status: draft
source_count: 1
aliases:
- Energy score
- proper scoring rule
- probabilistic forecasting metric
summary: "Proper scoring rule chấm dự báo dạng phân phối nhiều chiều chỉ cần mẫu; vì sao tốt hơn L2 và log-likelihood cho dự báo quỹ đạo ngẫu nhiên"
---

# Energy score (thước đo dự báo xác suất)

## Vì sao cần thước đo xác suất

Khi hiện tượng **vốn ngẫu nhiên** (con vật có thể rẽ trái hoặc phải, thời tiết, giá cả, quỹ đạo người đi bộ), một dự báo tốt phải nói **"có thể ở đâu, với xác suất bao nhiêu"**, không chỉ một điểm. Cần thước đo chấm được cả *độ chính xác* lẫn *độ tự tin hợp lý*.

```
Thực tế: 50% con vật rẽ TRÁI, 50% rẽ PHẢI

Dự báo A (điểm, L2 tối ưu):   ● ở GIỮA          → L2 thấp nhất, nhưng con vật KHÔNG BAO GIỜ ở giữa
Dự báo B (phân phối):         ◐ trái   ◑ phải   → mô tả đúng thế giới
Thước đo L2 thưởng A. Energy score thưởng B.
```

## Proper scoring rule

Một quy tắc chấm điểm là **proper** nếu điểm kỳ vọng tốt nhất đạt được khi dự báo **đúng bằng** phân phối thật — tức không có cách "gian" (dự báo quá tự tin hoặc dàn đều) để được điểm cao hơn nói thật. Đây là yêu cầu cơ bản để benchmark không khuyến khích mô hình học mẹo.

## Energy score

Với phân phối dự báo P và quan sát thật y (có thể nhiều chiều, vd toạ độ 2D):

ES(P, y) = E‖X − y‖ − ½ · E‖X − X′‖, với X, X′ là hai mẫu độc lập rút từ P.

- **Số hạng 1**: mẫu dự báo cách điểm thật bao xa → phạt dự báo lệch.
- **Số hạng 2**: các mẫu dự báo cách nhau bao xa → *trừ đi* để không phạt oan dự báo trải rộng hợp lý; đồng thời dự báo co cụm quá mức sẽ không được lợi.
- Thấp hơn = tốt hơn. Là tổng quát hoá nhiều chiều của CRPS (thước đo xác suất một chiều phổ biến).

## Ưu và nhược

| | Energy score | Log-likelihood | L2 / khoảng cách điểm |
|---|---|---|---|
| Cần gì từ mô hình | chỉ cần **mẫu** | cần **mật độ tường minh** | một điểm |
| Đa mode (nhiều hướng) | xử lý tốt | tốt | thưởng sai cho "trung bình" |
| Phạm vi áp dụng | mọi mô hình sinh mẫu được (diffusion, simulator, random walk) | chỉ mô hình có mật độ | mọi mô hình |
| Nhược | kém nhạy với sai lệch tương quan giữa các chiều; ước lượng từ mẫu có nhiễu | rất nhạy với đuôi, khó so giữa họ mô hình | không phản ánh bất định |

## Trong MoveBench

[[MoveBench (benchmark dự báo di chuyển động vật hoang dã)]] dùng energy score làm thước đo chính, chuẩn hoá theo quãng đường di chuyển trung bình của từng nghiên cứu để dự báo "đứng yên" luôn bằng 1 — nhờ đó so được giữa loài di chuyển xa và loài di chuyển chậm, và giữa các họ mô hình khác nhau ([[Step-selection function (SSF, iSSF)]], random walk, deep learning).

## Liên quan
- [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)]] · [[Step-selection function (SSF, iSSF)]]