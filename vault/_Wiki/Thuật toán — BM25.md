---
type: concept
aliases:
- BM25
- Okapi BM25
source_count: 0
status: evergreen
summary: 'Hàm xếp hạng lexical kinh điển: đếm từ khoá có bù (idf từ hiếm + bão hoà
  tf + phạt độ dài); nửa ''từ khoá'' của Hybrid Search.'
tags:
- type/concept
- project/algorithms
updated: '2026-10-03'
---

# Thuật toán — BM25

**BM25** (Okapi BM25) là hàm xếp hạng **lexical** (khớp mặt chữ) kinh điển của [[Information retrieval]].
Trong dự án nó là nửa "từ khoá" của [[Thuật toán — Hybrid Search]] (`wiki.py` → `search()`), trộn 50/50
với [[Cosine similarity|cosine]]. Trang này giải thích **từng thành phần vì sao có mặt** — không chỉ chép công thức.

## 1. Trực giác trước khi vào công thức

Một thủ thư chấm "bài này hợp câu hỏi tới đâu" theo **3 quy tắc**, và BM25 chính là 3 quy tắc đó viết thành số:

1. **Từ hiếm quý hơn từ nhan nhản.** "[[Transformer (deep learning)|Transformer]]" xuất hiện ở 5/100 trang thì đáng giá; "của" xuất hiện
   ở 98/100 trang thì gần như vô nghĩa để phân biệt. → thành phần **idf**.
2. **Lặp nhiều thì bão hoà.** Bài nhắc "[[Attention Mechanism|attention]]" 10 lần không đáng gấp 10 lần bài nhắc 1 lần — sau vài lần
   thì thêm cũng chẳng thêm bao nhiêu tin. → tham số **k1**.
3. **Bài dài dễ trúng từ một cách tình cờ** → phải phạt. → tham số **b**.

## 2. Công thức đầy đủ (đúng `search()`, k1=1.5, b=0.75)

```
điểm(D, query) = Σ over t in query:  idf(t) · [ tf · (k1+1) ] / [ tf + k1·(1 − b + b·|D|/avgdl) ]

idf(t) = log( (N − df(t) + 0.5) / (df(t) + 0.5) + 1 )
```

| Ký hiệu | Nghĩa |
|---|---|
| `tf` | số lần từ `t` xuất hiện trong tài liệu `D` |
| `df(t)` | số tài liệu chứa `t` (document frequency) |
| `N` | tổng số tài liệu (trang wiki) |
| `\|D\|` | độ dài tài liệu `D` (số token) |
| `avgdl` | độ dài trung bình toàn corpus |
| `k1 = 1.5` | điều khiển **độ bão hoà** của tf |
| `b = 0.75` | mức **phạt độ dài** (0 = không phạt, 1 = phạt tối đa) |

## 3. Mổ xẻ từng mảnh

### 3.1. idf — vì sao là log, vì sao +0.5
`idf` lớn khi `df` nhỏ (từ hiếm). Dùng **log** để "hiếm gấp đôi" không thành "điểm gấp đôi" mà chỉ tăng dịu
(độ hiếm có lợi ích giảm dần). Các số **+0.5** là *smoothing*: tránh chia cho 0 và tránh idf âm bùng nổ khi
một từ xuất hiện ở gần hết corpus. Cộng thêm `+1` bên trong log giữ idf **luôn ≥ 0** (không có từ nào bị điểm âm).

### 3.2. tf bão hoà — vai trò của k1
Xét phần `tf·(k1+1) / (tf + k1·…)`. Khi `tf` tăng, tử và mẫu cùng tăng → tỉ số **tiến tới một trần** thay vì
tăng tuyến tính. `k1` quyết định *bão hoà nhanh hay chậm*: `k1` nhỏ → bão hoà sớm (lần 2, 3 đã gần trần);
`k1` lớn → gần tuyến tính lâu hơn. `k1 = 1.5` là mức chuẩn: lần nhắc thứ 2–3 còn có giá, sau đó thoải dần.

### 3.3. Chuẩn hoá độ dài — vai trò của b
Phần `(1 − b + b·|D|/avgdl)` trong mẫu là **pivoted length normalization**: nếu `|D| = avgdl` (dài trung bình)
thì hệ số = 1 (không đổi); nếu dài hơn trung bình → mẫu lớn hơn → điểm nhỏ đi (phạt); ngắn hơn → được nâng.
`b = 0.75` = phạt 75% mức tối đa — đủ để một bài dài lê thê không "ăn gian" bằng cách chứa nhiều từ ngẫu nhiên.

## 4. Ví dụ tính bằng số

Query một từ **"transformer"**, corpus N=100 trang, `df=5` (5 trang chứa nó):

```
idf = log( (100 − 5 + 0.5)/(5 + 0.5) + 1 ) = log( 95.5/5.5 + 1 ) = log(18.36) ≈ 2.91
```
Trang A: `tf=3`, `|D|=200`, `avgdl=250`:
```
mẫu = 3 + 1.5·(1 − 0.75 + 0.75·200/250) = 3 + 1.5·(0.25 + 0.6) = 3 + 1.275 = 4.275
điểm = 2.91 · (3·2.5)/4.275 = 2.91 · 1.754 ≈ 5.10
```
Nếu cùng bài đó dài gấp đôi (`|D|=500`): mẫu tăng → điểm tụt (phạt độ dài). Nếu `tf` từ 3 lên 6: điểm chỉ nhích
nhẹ (bão hoà). Đó là hai quy tắc §1 đang hoạt động.

## 5. Trong dự án — chi tiết riêng

- **Tokenizer đa ngữ:** lọc **stopword tiếng Việt + Anh** (bỏ "của/là/the/of"…) để chúng không làm loãng idf;
  với tiếng Nhật (viết dính, không dấu cách) tách **bigram CJK** (cặp 2 ký tự) làm "token" → BM25 vẫn khớp được.
- **Vai trò kép:** vừa là nửa lexical của hybrid, vừa là **baseline công bằng** của nhánh A1 trong eval
  (chunk thô + BM25) — để tách "lợi ích do đổi *paradigm* (wiki)" khỏi "lợi ích do *retrieval* tốt".
- **Không sập:** nếu embedding lỗi/offline, hybrid **rơi về BM25-only** vẫn chạy.

## 6. Giới hạn (vì sao KHÔNG dùng BM25 một mình)

BM25 **mù nghĩa**: câu hỏi "mô hình chú ý" sẽ không khớp trang viết "attention mechanism" nếu không trùng
mặt chữ. Nó cũng không hiểu đồng nghĩa/đa ngữ. Vì vậy phải trộn với [[Cosine similarity|cosine]] (giỏi nghĩa
nhưng mù tên riêng/mã) — hai cái bù đúng điểm yếu của nhau. Xem [[Thuật toán — Hybrid Search]].

## 7. Nguồn (THẬT)

- **Okapi BM25** — Stephen Robertson & Karen Spärck Jones, phát triển tại City University London (hệ Okapi),
  chuẩn hoá qua các kỳ **TREC** thập niên 1990.
- Tổng quan chuẩn: Robertson & Zaragoza, *"The Probabilistic Relevance Framework: BM25 and Beyond"* (2009).
- Nền lý thuyết: [[Probabilistic Models (Non-neural)|mô hình xác suất]] truy hồi (Probabilistic Relevance Model) + ý tưởng **idf** của Spärck Jones (1972).

## Liên quan
- [[Information retrieval]]
- [[Vector Database]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Thuật toán — Hybrid Search]] · [[Cosine similarity]] · [[Semantic Search]] · [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]