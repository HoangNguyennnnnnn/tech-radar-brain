---
aliases:
- SSF
- iSSF
- integrated step-selection function
- deepSSF
- step-selection function
source_count: 1
sources:
- 2026-12-14_arxiv_260915780_MoveBench_A_Benchmark_for_Glob
status: draft
summary: 'Họ mô hình thống kê kinh điển trong sinh thái di chuyển: động vật chọn bước
  đi tiếp theo theo môi trường; bản tích hợp iSSF và biến thể deep (deepSSF)'
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# Step-selection function (SSF, iSSF)

## Ý tưởng

Step-selection function là cách ngành sinh thái di chuyển mô hình hoá **"con vật chọn bước tiếp theo đi đâu"**. Quỹ đạo GPS được cắt thành các **bước** (step) giữa hai lần định vị liên tiếp. Ở mỗi bước:

```
vị trí hiện tại ●
                │  bước THẬT con vật đã đi  ──►  ✔
                ├─ bước giả 1 (rút ngẫu nhiên) ──► ✘
                ├─ bước giả 2                  ──► ✘
                └─ bước giả k                  ──► ✘
  So môi trường ở điểm đến của bước thật với các bước giả
  → học xem con vật "thích" điều kiện nào (rừng, nước, xa đường, độ dốc…)
```

Về thống kê, bài toán thường được fit bằng **hồi quy logistic có điều kiện** (conditional logistic regression): mỗi bước thật được so với tập bước "sẵn có" quanh nó. Hệ số học được cho biết mỗi yếu tố môi trường làm tăng hay giảm xác suất được chọn.

## iSSF — bản tích hợp

**Integrated SSF (iSSF)** mô hình hoá **đồng thời**:
- *Chọn môi trường* (habitat selection): con vật thích nơi nào;
- *Cơ chế di chuyển* (movement kernel): độ dài bước, góc rẽ — con vật thường đi bao xa, có giữ hướng không.

Nhờ vậy iSSF vừa giải thích được (hệ số có ý nghĩa sinh học), vừa **mô phỏng/dự báo** được quỹ đạo.

## Các biến thể trong MoveBench

| Biến thể | Đầu ra từ biến môi trường |
|---|---|
| iSSF tuyến tính | tổ hợp tuyến tính → dễ giải thích |
| iSSF + MLP | mạng nơ-ron nhỏ thay đầu tuyến tính → bắt quan hệ phi tuyến |
| deepSSF | CNN đọc thẳng các lớp raster môi trường quanh vị trí |

Kết quả trên [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)]]: deep learning **không** vượt iSSF tuyến tính một cách ổn định; deepSSF dự báo tốt cho cá thể đã thấy nhưng kém cả random walk với cá thể mới (overfit theo cá thể). iSSF-MLP là phương pháp duy nhất hưởng lợi khi gộp embedding AlphaEarth với biến môi trường truyền thống.

## So với baseline

- **Correlated random walk (CRW)**: đi ngẫu nhiên nhưng giữ quán tính hướng, không dùng môi trường — baseline khó bị đánh bại hơn người ta tưởng, nhất là với cá thể chưa từng thấy.
- **Transformer (MoveFormer)**: học chung nhiều loài/nghiên cứu, trung bình tốt nhất trên [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)|MoveBench]] nhưng khó giải thích hơn SSF.

## Liên quan
- [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)]] · [[Energy score (thước đo dự báo xác suất)]]