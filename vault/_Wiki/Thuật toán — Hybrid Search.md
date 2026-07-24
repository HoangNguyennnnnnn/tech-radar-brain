---
aliases:
- Hybrid Search
- Tìm kiếm lai
source_count: 0
status: evergreen
summary: 'Hàm xếp hạng trang wiki: trộn BM25 (từ khoá) + cosine (nghĩa) rồi cộng prior
  title/recency/PPR; có van precision loại trang 0-khớp-chữ.'
tags:
- type/concept
- project/algorithms
type: concept
updated: 2026-07-23
---

# Thuật toán — Hybrid Search

**Hybrid Search** là hàm xếp hạng trang wiki của dự án — lõi của `sb wiki search` và của bước truy hồi
**trước mọi câu trả lời**. File: `wiki.py` → `search()`. Trang này giải thích **vì sao trộn, trộn thế nào cho
đúng, và các van an toàn** đến bản chất.

## 1. Vì sao phải TRỘN nhiều tín hiệu (không dùng một cái)

Mỗi cách chấm "trang này hợp câu hỏi tới đâu" đều có điểm mù:

| Tín hiệu | Giỏi | Mù |
|---|---|---|
| [[Thuật toán — BM25\|BM25]] (từ khoá) | tên riêng, mã, thuật ngữ lạ | từ đồng nghĩa, diễn giải khác chữ |
| [[Cosine similarity\|Cosine]] (nghĩa) | câu hỏi diễn giải, đa ngữ | kéo trang "chung chung gần nghĩa"; mù tên riêng chưa từng thấy |

Trộn hai cái → **bù đúng điểm mù của nhau**. Đây là nguyên lý *hybrid / dense+sparse fusion* của IR hiện đại:
tín hiệu **thưa** (lexical) và **đặc** (semantic) độc lập về loại lỗi, cộng lại thì lỗi ít tương quan → tổng vững hơn.

## 2. Công thức điểm (đúng `search()`)

```
điểm = relevance
     + 0.20 · title_bonus     ← tỉ lệ từ query có mặt trong TIÊU ĐỀ trang
     + 0.10 · recency         ← độ mới, decay nửa đời 180 ngày = 0.5^(tuổi/180)
     + 0.15 · graph_ppr        ← liên tưởng trên đồ thị wikilink (xem Graph Boost)

relevance = 0.5 · cosine′ + 0.5 · bm25′     (mỗi tín hiệu chuẩn hoá min-max về [0,1])
```

- **relevance là trục chính** (tổng trọng số 1.0: 0.5+0.5). Ba prior còn lại (0.20 / 0.10 / 0.15) là **gia vị**:
  nhỏ hơn hẳn để KHÔNG lật ngược một trang thực sự liên quan.
- **title_bonus** giải bài "tìm đúng trang MANG TÊN khái niệm" — tín hiệu mà [[Cosine similarity|cosine]] thuần hay bỏ lỡ.
- **recency** ưu tiên trang mới **nhẹ** (0.10) → chỉ phá thế hoà giữa hai trang ngang nhau, không đè nghĩa.
- **graph_ppr** kéo trang mà các kết quả đầu **trỏ tới** (trí nhớ liên tưởng) — xem [[Thuật toán — Graph Boost (PPR)]].

## 3. Chuẩn hoá min-max — vì sao cần, và cái bẫy của nó

[[Thuật toán — BM25|BM25]] cho điểm không chặn trên (0 → +∞); [[Cosine similarity|cosine]] nằm trong [−1, 1].
Cộng thẳng hai thang khác nhau là vô nghĩa. Nên mỗi tín hiệu được kéo về **[0,1]** bằng min-max trên tập kết quả:

```
x′ = (x − min) / (max − min)
```
> **Cái bẫy (đã tính đến):** min-max làm điểm *tương đối trong tập hiện tại*, không tuyệt đối. Nếu mọi trang đều
> kém, trang "đỡ kém nhất" vẫn được kéo lên 1.0. Đây là lý do phải có **van precision** ở §4 — nếu không, một
> câu hỏi lạc đề vẫn "tìm ra" trang gần nhất một cách giả tạo.

## 4. Ba van an toàn (chỗ quyết định precision)

1. **Van 0-khớp-chữ:** trang có `bm25 = cosine = 0` (không trùng một chữ nào theo cả hai cách) bị **loại thẳng**.
   → title/recency/[[Thuật toán — Graph Boost (PPR)|PPR]] **không được phép** tự kéo một trang lạc đề lên. Đây là chốt precision quan trọng nhất.
2. **Loại trang chết:** bỏ trang `archived` / `superseded` (temporal hygiene) khỏi kết quả.
3. **Không sập:** embedding lỗi/offline → [[Cosine similarity|cosine]]=0 hết → hybrid **rơi về [[Thuật toán — BM25|BM25]]-only**, vẫn trả kết quả.

## 5. Ví dụ ghép điểm (trang "Kiến trúc Transformer", query "kiến trúc transformer là gì")

| Tín hiệu | Thô → chuẩn hoá | ×trọng số | Góp |
|---|---|---|---|
| [[Cosine similarity|cosine]] | cao → 0.94 | ×0.5 | 0.47 |
| [[Thuật toán — BM25|bm25]] | cao → 1.00 | ×0.5 | 0.50 |
| title_bonus | 2/2 từ khớp tiêu đề → 1.00 | ×0.20 | 0.20 |
| recency | trang cũ 1 năm → 0.63 | ×0.10 | 0.06 |
| PPR | được 1 trang "Bản đồ" trỏ tới → 0.8 | ×0.15 | 0.12 |
| | | **Σ** | **≈ 1.35** |

Một trang chỉ "hơi liên quan" ([[Cosine similarity|cosine]] 0.3, [[Thuật toán — BM25|bm25]] 0.1, không trùng tên) sẽ ra ~0.2 → xếp dưới hẳn. Recency/PPR
của nó (dù có) không cứu nổi vì trọng số nhỏ.

## 6. Tính nhanh (35×)

- Điểm [[Cosine similarity|cosine]] tính bằng **numpy matmul** một lần cho toàn corpus (thay vòng Python từng trang).
- [[Thuật toán — BM25|BM25]] chuẩn bị thống kê (idf, avgdl) **một lần/corpus** (`_bm25_prep`) thay vì đếm lại mỗi query.
- `_page_vectors` cache vector mọi trang trên đĩa → mỗi câu hỏi **chỉ embed đúng query**.
→ đo được: phần tính điểm nhanh ~**35×**, kết quả **y hệt** bản cũ (parity).

## 7. Giới hạn & lựa chọn đã kiểm chứng

- Trọng số (0.5/0.5/0.2/0.1/0.15) là **hằng số hiệu chỉnh tay** theo eval, không học tự động → có thể chưa tối
  ưu cho corpus rất khác.
- **Đã cân nhắc RRF** (Reciprocal Rank Fusion — trộn theo *thứ hạng* thay vì *điểm*): đo trên HotpotQA + XQuAD-vi
  thì **công thức cộng-điểm này THẮNG RRF** (Hotpot 77% vs 74% recall@5) → giữ nguyên. Quyết định bằng số, không theo mốt.
- Điểm yếu còn lại nằm ở **dense/[[Cosine similarity|cosine]]** ([[Thuật toán — BM25|bm25]] thường mạnh hơn) → đã thử nâng bằng model embedding tốt hơn
  ([[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]]), xem [[Cosine similarity]].

## 8. Nguồn (THẬT)

- Ý tưởng **dense + sparse fusion**: dòng nghiên cứu hybrid retrieval (vd *"Complementing Lexical Retrieval with
  Semantic Residual Embedding"*, và các hệ [[Thuật toán — BM25|BM25]]+dense của ColBERT/DPR-era).
- **RRF** (baseline so sánh): Cormack, Clarke & Büttcher, *"Reciprocal Rank Fusion outperforms Condorcet…"* (2009).

## Liên quan
- [[Thuật toán — BM25]] · [[Cosine similarity]] · [[Thuật toán — Graph Boost (PPR)]] · [[Tool — Truy hồi (Search, Query, Ask)]]
- [[Retrieval Augmented Generation]] · [[Semantic Search]] · [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]