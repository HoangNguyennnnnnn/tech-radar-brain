---
aliases:
- Cosine
- Độ tương đồng cosine
- cosine similarity
source_count: 2
sources:
- '[[Cosine_similarity|Wikipedia: Cosine similarity]]'
- 00_Inbox\Cosine_similarity.md
status: evergreen
summary: Đo độ giống nhau giữa hai vector bằng cosin của góc (tích vô hướng / tích
  độ dài), chỉ phụ thuộc hướng, giá trị [−1, 1]; lõi mọi so-nghĩa trong dự án.
tags:
- type/concept
- domain/ml
type: concept
updated: '2026-07-24'
---

# Cosine similarity

**Cosine similarity** đo độ giống nhau giữa hai vector bằng **cosin của góc** giữa chúng. Đây là **lõi của mọi
việc "so nghĩa"** trong dự án (0 LLM): tìm kiếm, nối link, tìm trang giống nhau. Trang này giải thích đến bản chất
+ ví dụ số + vì sao nó là thước đo ĐÚNG cho embedding.

## 1. Trực giác: hướng, không phải độ lớn

Coi mỗi [[Vector Database|vector]] ([[Thuật toán — Embeddings (EmbeddingGemma)|toạ độ ý nghĩa]] của một câu) là một **mũi tên** từ gốc. Cosine hỏi:
**"hai mũi tên chỉ cùng một hướng tới đâu?"** — bỏ qua độ DÀI, chỉ quan tâm HƯỚNG.
- Cùng hướng → **+1** (cùng ý).
- Vuông góc → **0** (không liên quan).
- Ngược hướng → **−1** (với embedding thường không âm, khoảng thực tế là **[0, 1]**).

Vì sao "hướng chứ không độ lớn": một đoạn văn dài và một câu ngắn cùng chủ đề sẽ có mũi tên **dài ngắn khác nhau**
nhưng **cùng hướng** → cosine vẫn thấy chúng giống. Nếu đo bằng khoảng cách thường thì độ dài sẽ làm nhiễu.

## 2. Công thức

```
cos(a, b) = (a · b) / (‖a‖ · ‖b‖)
          = ( Σᵢ aᵢ·bᵢ ) / ( √(Σ aᵢ²) · √(Σ bᵢ²) )
```
- **Tử số `a · b`** (tích vô hướng): nhân từng cặp toạ độ rồi cộng — lớn khi hai vector "đồng pha".
- **Mẫu số** (tích hai độ dài): chuẩn hoá để kết quả không phụ thuộc độ lớn → về khoảng [−1, 1].

## 3. Ví dụ 2 chiều (cho dễ hình dung — thật thì 768 chiều)

```
a = (0.6, 0.8), b = (0.8, 0.6):  a·b = 0.48+0.48 = 0.96 ;  ‖a‖=‖b‖=1  → cos = 0.96  (rất giống)
a = (0.6, 0.8), c = (−0.8, 0.6): a·c = −0.48+0.48 = 0                → cos = 0     (vuông góc, vô can)
```

## 4. Mẹo tốc độ: vector chuẩn hoá → chỉ còn phép nhân

Nếu mọi vector đã **chuẩn hoá** (‖v‖ = 1), mẫu số = 1 → `cos(a,b) = a · b` (chỉ còn tích vô hướng). Dự án chuẩn
hoá sẵn vector trang rồi xếp thành **một ma trận**, so với vector query bằng **một phép nhân ma trận numpy** →
nhanh ~35× so với vòng lặp Python. Xem [[Thuật toán — Hybrid Search]] §6.

## 5. Quan hệ với khoảng cách Euclid

Với vector đã chuẩn hoá: `‖a − b‖² = 2 − 2·cos(a,b)`. Nghĩa là cosine cao ⇔ khoảng cách Euclid nhỏ → xếp hạng
theo cosine hay theo khoảng cách là **tương đương** (chỉ khác thang). Cosine tiện hơn vì đã chuẩn hoá sẵn về [−1,1].

## 6. Vai trò trong dự án

- [[Thuật toán — Hybrid Search|Hybrid Search]] trộn cosine (nghĩa) với [[Thuật toán — BM25|BM25]] (từ khoá).
- [[Thuật toán — Cascade Auto-Wikilink & df-filter|Auto-wikilink T1]] dùng cosine ngữ-cảnh↔profile để chọn trang khi tên nhập nhằng.
- `evolve_neighbors` và [[Tool — Dream (Nightly Dreaming)]] dùng cosine giữa các trang để tìm trang **giống nhau mà
  chưa nối** (weak-tie). Vector lấy từ embedding (xem [[Vector Database]]).

## 7. Giới hạn

- Cosine chỉ **tốt ngang chất lượng vector**: nếu embedding kém (mù tên riêng/mã), cosine cũng mù theo → cần trộn [[Thuật toán — BM25|BM25]].
- Đo **hướng tổng thể**, có thể bỏ qua khác biệt tinh vi mà [[Thuật toán — Reranker (Cross-Encoder)|cross-encoder]] bắt được → xem [[Thuật toán — Reranker (Cross-Encoder)]].

## Nguồn
- Wikipedia: Cosine similarity

## Liên quan
- [[Embedding Cache]]
- [[Approximate Nearest Neighbor]]
- [[Vector Database]] · [[Semantic Search]] · [[Thuật toán — Hybrid Search]] · [[Transformer (deep learning)]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Cosine similarity đo độ giống nhau giữa hai vector bằng cosin góc giữa chúng: cos(θ) = (A·B)/(||A|| × ||B||). Giá trị [-1, 1], thường [0, 1] cho TF-IDF. Không phụ thuộc độ dài vector (chỉ hướng). Ứng dụng: text similarity, document clustering, recommendation systems, embedding similarity trong RAG.